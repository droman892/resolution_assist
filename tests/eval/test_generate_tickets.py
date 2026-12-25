import json
import random
import re
from collections import Counter

from .generate_tickets import OUTPUT, build, fill, render
from .scenarios import (
    PRACTICE,
    PRACTICE_NO_MATCH,
    PRACTICE_REQUEST_THINGS,
    PRACTICE_REQUESTS,
    PROBLEMS,
    TEST,
    TEST_NO_MATCH,
    TEST_REQUEST_THINGS,
    TEST_REQUESTS,
)

TICKETS = build()


def by_role(role: str) -> list[dict]:
    return [t for t in TICKETS if t["label"]["role"] == role]


def body(ticket: dict) -> str:
    return ticket["thread"][0]["body"] if ticket["thread"] else ""


def test_saved_file_matches_the_generator() -> None:
    assert OUTPUT.read_text(encoding="utf-8") == render(TICKETS)


def test_there_are_1000_tickets_all_labelled_made_up() -> None:
    assert len(TICKETS) == 1000
    assert all(json.loads(line)["made_up"] is True for line in render(TICKETS).splitlines())


def test_the_mix_of_tickets_is_as_intended() -> None:
    assert Counter(t["label"]["role"] for t in TICKETS) == {"solved": 195, "rejected": 20, "new": 785}
    assert Counter(t["label"]["style"] for t in by_role("new")) == {
        "same_words": 65,
        "other_words": 220,
        "misspelled": 130,
        "misspelled_other_words": 65,
        "buried": 65,
        "no_match": 55,
        "no_match_request": 170,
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
    past = " ".join(body(t) for t in by_role("solved") + by_role("rejected")).lower()
    versions = [
        text.replace("{thing}", name).lower() for p in PROBLEMS for text in p.fresh for name in p.names or ("",)
    ]
    assert not [text for text in versions if text in past]


def test_no_ticket_keeps_an_unfilled_name() -> None:
    assert not [t["ticket_id"] for t in TICKETS if "{" in body(t)]
    assert all(p.names for p in PROBLEMS if any("{thing}" in text for text in p.fresh))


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
    assert halves == {"tune": {p.key for p in PRACTICE}, "test": {p.key for p in TEST}}
    assert not halves["tune"] & halves["test"]


def versions(sentences: tuple[str, ...], things: tuple[str, ...]) -> list[str]:
    return [s.replace("{thing}", thing) for s in sentences for thing in things]


def test_tickets_without_a_match_come_from_their_own_half() -> None:
    sources = {
        ("no_match", "tune"): list(PRACTICE_NO_MATCH),
        ("no_match", "test"): list(TEST_NO_MATCH),
        ("no_match_request", "tune"): versions(PRACTICE_REQUESTS, PRACTICE_REQUEST_THINGS),
        ("no_match_request", "test"): versions(TEST_REQUESTS, TEST_REQUEST_THINGS),
    }
    assert not set(PRACTICE_NO_MATCH) & set(TEST_NO_MATCH)
    assert not set(PRACTICE_REQUESTS) & set(TEST_REQUESTS)
    assert not set(PRACTICE_REQUEST_THINGS) & set(TEST_REQUEST_THINGS)
    counts: Counter[tuple[str, str]] = Counter()
    for t in by_role("new"):
        half = (t["label"]["style"], t["label"]["split"])
        if half in sources:
            counts[half] += 1
            assert any(text in body(t) for text in sources[half])
    assert counts == {
        ("no_match", "tune"): 25,
        ("no_match", "test"): 30,
        ("no_match_request", "tune"): 85,
        ("no_match_request", "test"): 85,
    }


def test_a_name_at_the_start_gets_a_capital() -> None:
    problem = next(p for p in TEST if p.key == "webcam_black")
    assert fill("{thing} is dark.", problem, random.Random(1)).startswith(("My ", "The "))  # noqa: S311


def test_new_tickets_carry_no_fix() -> None:
    assert all(e["kind"] == "comment" for t in by_role("new") for e in t["thread"])
