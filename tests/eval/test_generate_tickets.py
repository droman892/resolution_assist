import json
import re
from collections import Counter

from .generate_tickets import OUTPUT, build, render
from .scenarios import PROBLEMS

TICKETS = build()


def by_role(role: str) -> list[dict]:
    return [t for t in TICKETS if t["label"]["role"] == role]


def body(ticket: dict) -> str:
    return ticket["thread"][0]["body"] if ticket["thread"] else ""


def test_saved_file_matches_the_generator() -> None:
    assert OUTPUT.read_text(encoding="utf-8") == render(TICKETS)


def test_there_are_500_tickets_all_labelled_made_up() -> None:
    assert len(TICKETS) == 500
    assert all(json.loads(line)["made_up"] is True for line in render(TICKETS).splitlines())


def test_the_mix_of_tickets_is_as_intended() -> None:
    assert Counter(t["label"]["role"] for t in TICKETS) == {"solved": 120, "rejected": 20, "new": 360}
    assert Counter(t["label"]["style"] for t in by_role("new")) == {
        "same_words": 40,
        "other_words": 120,
        "misspelled": 80,
        "misspelled_other_words": 40,
        "buried": 40,
        "no_match": 25,
        "no_description": 15,
    }


def test_only_no_description_tickets_are_empty() -> None:
    assert all((not t["thread"]) == (t["label"].get("style") == "no_description") for t in TICKETS)


def test_fields_follow_ticket_service_rules() -> None:
    assert len({t["ticket_id"] for t in TICKETS}) == len(TICKETS)
    for t in TICKETS:
        assert re.fullmatch(r"[0-9]{9}", t["ticket_id"])
        assert 0 < len(t["customer"]) <= 30
        assert 0.5 <= t["hours"] <= 40 and t["hours"] * 2 == int(t["hours"] * 2)


def test_every_known_problem_has_three_accepted_fixes() -> None:
    assert Counter(t["label"]["problem"] for t in by_role("solved")) == {p.key: 3 for p in PROBLEMS}
    assert {t["status"] for t in by_role("solved")} == {"closed"}


def test_fresh_wordings_never_appear_in_past_tickets() -> None:
    past = " ".join(body(t) for t in by_role("solved") + by_role("rejected"))
    assert not [text for p in PROBLEMS for text in p.fresh if text in past]


def test_wordings_are_not_repeated_between_problems() -> None:
    wordings = [text for p in PROBLEMS for text in p.solved + p.fresh]
    assert len(set(wordings)) == len(wordings)


def test_misspelled_tickets_contain_a_misspelling() -> None:
    clean = {w for p in PROBLEMS for text in p.solved + p.fresh for w in text.split()}
    for t in by_role("new"):
        if t["label"]["style"].startswith("misspelled"):
            assert set(body(t).split()) - clean


def test_tune_and_test_halves_share_no_problem() -> None:
    halves: dict[str, set[str]] = {"tune": set(), "test": set()}
    for t in by_role("new"):
        if t["label"]["problem"]:
            halves[t["label"]["split"]].add(t["label"]["problem"])
    assert halves["tune"] and halves["test"] and not halves["tune"] & halves["test"]


def test_new_tickets_carry_no_fix() -> None:
    assert all(e["kind"] == "comment" for t in by_role("new") for e in t["thread"])
