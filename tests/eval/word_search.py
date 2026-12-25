"""Scores plain word search on the made-up tickets. Any model has to beat this.

Usage: python -m tests.eval.word_search

Two methods, because beating only a weak one would prove little. `words` ranks
by shared words (BM25). `letters` ranks by shared three-letter pieces, which
survives misspellings.
"""

import json
import math
import re
from collections import Counter, defaultdict
from collections.abc import Callable
from typing import Any, NamedTuple

from .generate_tickets import OUTPUT

TOP = 3
STOP_WORDS = frozenset(
    "a an and are as at be but by can do does for from get have i in is it my no not of on or our "
    "so that the they this to was we when will with you".split()
)
Ranked = list[tuple[float, str]]


def words(text: str) -> list[str]:
    found = re.findall(r"[a-z0-9]+", text.lower())
    # Crude ending removal, so "prints" and "printing" both match "print".
    return [re.sub(r"(ing|ed|es|s)$", "", w) if len(w) > 4 else w for w in found if w not in STOP_WORDS]


def letters(text: str) -> list[str]:
    padded = [f"  {w} " for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP_WORDS]
    return [w[i : i + 3] for w in padded for i in range(len(w) - 2)]


class Bm25:
    def __init__(self, texts: dict[str, str], split: Callable[[str], list[str]]) -> None:
        self.split = split
        self.counts = {key: Counter(split(text)) for key, text in texts.items()}
        self.mean_length = sum(c.total() for c in self.counts.values()) / len(self.counts)
        seen = Counter(term for c in self.counts.values() for term in c)
        n = len(self.counts)
        self.weight = {t: math.log(1 + (n - k + 0.5) / (k + 0.5)) for t, k in seen.items()}

    def rank(self, text: str) -> Ranked:
        terms = set(self.split(text))
        scored = []
        for key, count in self.counts.items():
            norm = 1.2 * (0.25 + 0.75 * count.total() / self.mean_length)
            score = sum(self.weight[t] * count[t] * 2.2 / (count[t] + norm) for t in terms if t in count)
            scored.append((score, key))
        return sorted(scored, reverse=True)[:TOP]


def first_comment(ticket: dict[str, Any]) -> str:
    return next((e["body"] for e in ticket["thread"] if e["kind"] == "comment"), "")


def is_right(shown: list[str], problem: str | None, problem_of: dict[str, str]) -> bool:
    """A known problem needs one correct suggestion. Anything else needs none."""
    if problem is None:
        return not shown
    return any(problem_of[key] == problem for key in shown)


def accepted_fixes(tickets: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The only tickets a search may suggest: solved, with the fix accepted."""
    return [t for t in tickets if t["label"]["role"] == "solved"]


class Score(NamedTuple):
    # A correct fix was in the top three, however unsure the search was.
    found: int
    # The agent saw the right thing once unsure suggestions were hidden.
    shown_right: int
    total: int


def evaluate(tickets: list[dict[str, Any]], rank: Callable[[str], Ranked]) -> dict[str, Score]:
    """Scores per style, on the test half."""
    problem_of = {t["ticket_id"]: t["label"]["problem"] for t in accepted_fixes(tickets)}
    new = [(t["label"], rank(first_comment(t))) for t in tickets if t["label"]["role"] == "new"]
    tune = [(label, ranked) for label, ranked in new if label["split"] == "tune"]

    def balanced(cutoff: float) -> float:
        # Known problems and "nothing similar" count equally, or the larger
        # group would push the cutoff down to always suggesting something.
        # Tickets with no text are left out, because they are always right.
        groups: dict[bool, list[bool]] = defaultdict(list)
        for label, ranked in tune:
            if label["style"] != "no_description":
                shown = [k for s, k in ranked if s > cutoff]
                groups[label["problem"] is None].append(is_right(shown, label["problem"], problem_of))
        return sum(sum(g) / len(g) for g in groups.values())

    cutoff = max(sorted({0.0} | {ranked[0][0] for _, ranked in tune if ranked}), key=balanced)
    tally: dict[str, list[tuple[bool, bool]]] = defaultdict(list)
    for label, ranked in new:
        if label["split"] == "test":
            everything = [k for s, k in ranked if s > 0]
            shown = [k for s, k in ranked if s > cutoff]
            problem = label["problem"]
            tally[label["style"]].append(
                (is_right(everything, problem, problem_of), is_right(shown, problem, problem_of))
            )
    return {style: Score(sum(a for a, _ in r), sum(b for _, b in r), len(r)) for style, r in sorted(tally.items())}


def print_table(results: dict[str, dict[str, Score]]) -> None:
    for column in ("found", "shown_right"):
        print(f"{column:<24}" + "".join(f"{name:>16}" for name in results))
        for style in next(iter(results.values())):
            if column == "found" and style.startswith("no_"):
                continue
            scores = [(getattr(r[style], column), r[style].total) for r in results.values()]
            print(f"  {style:<22}" + "".join(f"{f'{a}/{n} ({a / n:.0%})':>16}" for a, n in scores))
        print()


def main() -> None:
    tickets = [json.loads(line) for line in OUTPUT.read_text(encoding="utf-8").splitlines()]
    solved = {t["ticket_id"]: first_comment(t) for t in accepted_fixes(tickets)}
    print_table({f.__name__: evaluate(tickets, Bm25(solved, f).rank) for f in (words, letters)})


if __name__ == "__main__":
    main()
