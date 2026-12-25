"""Writes the made-up test tickets to tickets.jsonl.

Usage: python -m tests.eval.generate_tickets [--check]

Every ticket is invented. No customer data is involved. The same seed always
gives the same file, so a change in a score comes from the search and not from
the tickets. `--check` fails if the saved file is out of date.

`status` and the other ticket fields follow ticket_service. The `thread` shape
is provisional until that service publishes its own. `label` holds the answer
key and must never be shown to a search.
"""

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Any

from .scenarios import (
    PRACTICE,
    PRACTICE_NO_MATCH,
    PRACTICE_REQUEST_THINGS,
    PRACTICE_REQUESTS,
    PROBLEMS,
    TEST_NO_MATCH,
    TEST_REQUEST_THINGS,
    TEST_REQUESTS,
    Problem,
)

OUTPUT = Path(__file__).with_name("tickets.jsonl")
SEED = 20261224
FIRST_TICKET_ID = 900000001
# Requests fill whatever the other kinds leave of this total.
TOTAL = 1000
REJECTED_FIXES = 20
NO_DESCRIPTION = 15

CUSTOMERS = ("Example Bakery", "Sample Dental", "Demo Freight", "Placeholder Books", "Testville Library")
GREETINGS = ("", "Hi, ", "Hello team, ", "Good morning, ", "Hey, ")
# Said about every kind of problem except billing, so these words must not decide a match.
GENERIC = (
    "It does not work.",
    "It has stopped working.",
    "It is out of order.",
    "It went offline.",
    "It's broken.",
    "It keeps failing.",
    "It is down again.",
)
# Neutral details about when it started. Also said about every kind of problem except billing.
STARTED = ("", "", "It started this morning.", "This has been going on since Monday.", "It was fine last week.")
CLOSINGS = ("", "Please help.", "This is urgent.", "Thanks!", "Can someone take a look today?")
WRONG_FIXES = (
    "Restarted the device and asked the customer to try again.",
    "Sent the customer the standard help article.",
    "Reinstalled the software.",
    "Could not reproduce it, so marked it as resolved.",
)
# Common real misspellings. Random slips below cover the rest.
MISSPELLINGS = {
    "offline": "ofline",
    "password": "pasword",
    "receive": "recieve",
    "connect": "conect",
    "computer": "compter",
    "printer": "priner",
    "account": "acount",
    "working": "workng",
    "laptop": "labtop",
    "monitor": "moniter",
    "email": "emial",
    "invoice": "invoce",
    "message": "mesage",
    "address": "adress",
    "screen": "sreen",
    "nothing": "nothign",
    "document": "documnet",
    "payment": "paymnet",
}

Ticket = dict[str, Any]


def slip(word: str, rng: random.Random) -> str:
    """One typing slip: a dropped, doubled or swapped letter inside the word."""
    i = rng.randrange(1, len(word) - 2)
    kind = rng.choice(("drop", "double", "swap"))
    if kind == "swap" and word[i] != word[i + 1]:
        return word[:i] + word[i + 1] + word[i] + word[i + 2 :]
    if kind == "double":
        return word[:i] + word[i] + word[i:]
    return word[:i] + word[i + 1 :]


def misspell(text: str, rng: random.Random) -> str:
    """Misspells about half of the longer words, and always at least one."""
    words = text.split(" ")
    long_words = [i for i, w in enumerate(words) if len(w.strip(".,!?'")) >= 5]
    for i in rng.sample(long_words, k=max(1, (len(long_words) + 1) // 2)):
        core = words[i].strip(".,!?'")
        wrong = MISSPELLINGS.get(core.lower()) or slip(core.lower(), rng)
        words[i] = words[i].replace(core, wrong)
    return " ".join(words)


def fill(text: str, problem: Problem, rng: random.Random) -> str:
    """Swaps in one of the problem's names and fixes the capital letter."""
    if "{thing}" not in text:
        return text
    text = text.replace("{thing}", rng.choice(problem.names))
    return text[0].upper() + text[1:]


def dress(text: str, rng: random.Random, broken: bool = True) -> str:
    """Adds small talk and, when something is broken, vague remarks about it."""
    parts = [rng.choice(GREETINGS) + text]
    if broken and rng.random() < 0.5:
        parts.append(rng.choice(GENERIC))
    if broken:
        parts.append(rng.choice(STARTED))
    parts.append(rng.choice(CLOSINGS))
    return " ".join(p for p in parts if p)


def can_break(problem: Problem) -> bool:
    """ "It went offline" makes no sense about an invoice."""
    return problem.group != "billing"


def bury(text: str, problem: Problem, rng: random.Random) -> str:
    """Hides the problem in a long message that names an unrelated subject."""
    other = rng.choice([p for p in PROBLEMS if p.group != problem.group])
    return (
        f"Hi, hope you had a good weekend. Thanks for sorting out the {other.subject} last time, "
        f"the {other.subject} is fine now. This is about something else. {text} "
        "I have a busy day and three meetings, so call me after lunch if you can. Best regards"
    )


def build(seed: int = SEED) -> list[Ticket]:
    # Seeded on purpose, for a repeatable file. Nothing here is a secret.
    rng = random.Random(seed)  # noqa: S311
    # Settings such as the "nothing similar" cutoff are chosen on `tune`, and
    # scores are reported on `test`.
    split_of = {p.key: ("tune" if p in PRACTICE else "test") for p in PROBLEMS}
    tickets: list[Ticket] = []

    def add(text: str | None, notes: list[str], status: str, label: dict[str, Any]) -> None:
        thread = [{"kind": "comment", "body": text}] if text is not None else []
        thread += [{"kind": "work_note", "body": n} for n in notes]
        tickets.append(
            {
                "made_up": True,
                "customer": rng.choice(CUSTOMERS),
                "priority": rng.choice(("low", "medium", "high")),
                "status": status,
                "hours": rng.randrange(1, 17) / 2,
                "thread": thread,
                "label": label,
            }
        )

    for p in PROBLEMS:
        for text in p.solved:
            add(dress(text, rng, can_break(p)), [p.fix], "closed", {"role": "solved", "problem": p.key})

    # The customer turned these fixes down, so they must never be suggested.
    for p in rng.sample(PROBLEMS, k=REJECTED_FIXES):
        label = {"role": "rejected", "problem": p.key}
        add(dress(rng.choice(p.solved), rng, can_break(p)), [rng.choice(WRONG_FIXES)], "in_progress", label)

    for p in PROBLEMS:
        fits = can_break(p)
        new = [("same_words", dress(rng.choice(p.solved), rng, fits))]
        new += [("other_words", dress(fill(text, p, rng), rng, fits)) for text in p.fresh]
        new += [("misspelled", misspell(dress(p.solved[i], rng, fits), rng)) for i in (0, 1)]
        new += [("misspelled_other_words", misspell(dress(fill(rng.choice(p.fresh), p, rng), rng, fits), rng))]
        new += [("buried", bury(fill(rng.choice(p.fresh), p, rng), p, rng))]
        for style, text in new:
            label = {"role": "new", "problem": p.key, "style": style, "split": split_of[p.key]}
            add(text, [], "open", label)

    for text in PRACTICE_NO_MATCH + TEST_NO_MATCH:
        split = "tune" if text in PRACTICE_NO_MATCH else "test"
        add(
            dress(text, rng, broken=False),
            [],
            "open",
            {"role": "new", "problem": None, "style": "no_match", "split": split},
        )

    for i in range(NO_DESCRIPTION):
        split = "tune" if i % 2 == 0 else "test"
        add(None, [], "open", {"role": "new", "problem": None, "style": "no_description", "split": split})

    missing = TOTAL - len(tickets)
    for split, sentences, things, count in (
        ("tune", PRACTICE_REQUESTS, PRACTICE_REQUEST_THINGS, missing - missing // 2),
        ("test", TEST_REQUESTS, TEST_REQUEST_THINGS, missing // 2),
    ):
        # Fails loudly if there are too few combinations to reach the total.
        for text in rng.sample([s.replace("{thing}", t) for s in sentences for t in things], k=count):
            request: dict[str, Any] = {"role": "new", "problem": None, "style": "no_match_request", "split": split}
            add(dress(text, rng, broken=False), [], "open", request)

    rng.shuffle(tickets)
    return [{"ticket_id": str(FIRST_TICKET_ID + i), **t} for i, t in enumerate(tickets)]


def render(tickets: list[Ticket]) -> str:
    return "".join(json.dumps(t, ensure_ascii=False) + "\n" for t in tickets)


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the made-up test tickets.")
    parser.add_argument("--check", action="store_true", help="fail if the saved file is out of date")
    args = parser.parse_args()
    text = render(build())
    if args.check:
        current = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
        if current != text:
            print(f"{OUTPUT.name} is out of date. Run python -m tests.eval.generate_tickets")
            return 1
        print(f"{OUTPUT.name} is up to date")
        return 0
    OUTPUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {len(text.splitlines())} made-up tickets to {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
