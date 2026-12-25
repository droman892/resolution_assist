from .word_search import Bm25, accepted_fixes, evaluate, letters, main, words

TEXTS = {"1": "The printer is offline", "2": "My password expired"}
PROBLEM_OF = {"1": "printer", "2": "password"}


def ticket(key: str, text: str, **label: object) -> dict:
    return {"ticket_id": key, "thread": [{"kind": "comment", "body": text}], "label": label}


def test_word_search_ranks_the_ticket_with_shared_words_first() -> None:
    assert Bm25(TEXTS, words).rank("printer went offline again")[0][1] == "1"


def test_letter_search_survives_a_misspelling_that_word_search_misses() -> None:
    assert Bm25(TEXTS, words).rank("ofline")[0][0] == 0
    assert Bm25(TEXTS, letters).rank("ofline")[0][1] == "1"


def test_rejected_and_new_tickets_are_never_searched() -> None:
    tickets = [ticket(role, "printer offline", role=role) for role in ("solved", "rejected", "new")]
    assert [t["ticket_id"] for t in accepted_fixes(tickets)] == ["solved"]


def test_scores_count_known_problems_and_nothing_similar() -> None:
    tickets = [ticket(k, t, role="solved", problem=PROBLEM_OF[k]) for k, t in TEXTS.items()]
    for split in ("tune", "test"):
        tickets += [
            ticket("3", "printer offline", role="new", problem="printer", style="same_words", split=split),
            ticket("4", "coffee please", role="new", problem=None, style="no_match", split=split),
            ticket("5", "coffee please", role="new", problem="password", style="other_words", split=split),
        ]
    scores = evaluate(tickets, Bm25(TEXTS, words).rank)
    assert scores["same_words"] == (1, 1, 1)
    assert scores["no_match"] == (1, 1, 1)
    assert scores["other_words"] == (0, 0, 1)


def test_report_runs_on_the_saved_tickets(capsys) -> None:
    main()
    assert "other_words" in capsys.readouterr().out
