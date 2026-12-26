# resolution_assist

Helps a support agent fix a ticket by showing what fixed similar tickets before. It works alongside [ticket_service](https://github.com/droman892/ticket_service), which owns the tickets, and [support_portal](https://github.com/droman892/support_portal), the web app agents use.

**Status: early.** The service itself is not built yet. This repo holds the test set that decides how it will search, and the plain word search that any model has to beat.

## Problem

The answer to a new ticket is often in an old one, but the two rarely use the same words. "Nothing comes out when I hit print" and "the printer shows as offline" can be the same fault, and a word search does not connect them.

## What version one will do

- For an open ticket, show similar tickets whose fix the customer accepted, with the problem, the fix and the ticket number.
- Say so when nothing is similar enough, rather than guess.
- Only find past fixes. It will not write answers.
- Read tickets through the ticket_service API with its own read-only login, never from the database.
- Show suggestions to staff only, because they can come from another customer's ticket.

## Where a model fits, and where it does not

A small model that compares text by meaning is the candidate for one job, finding similar tickets. Who may see a suggestion, which tickets count as solved and what is shown will be ordinary code. If the model does not beat word search on the test below, word search stays.

## The test set

`tests/eval/tickets.jsonl` holds 1,000 tickets. **Every one is made up and labelled `"made_up": true`. No customer data is used.** They are meant to be hard:

- new tickets describe a known problem in different words, with misspellings, or buried in a long message
- problems share a subject but need different fixes, such as a printer that is offline and one that jams
- some new tickets match nothing, including requests such as "Which scanner do you recommend?", and some have no description
- some past fixes were rejected by the customer and must never be suggested

### Word search results

Settings are chosen on one group of problems and scores come from a separate group of 25 problems. This is how often a correct fix is in the top three on that second group. `words` matches whole words. `letters` matches three-letter pieces, which copes with misspellings.

| New ticket | words | letters |
|---|---|---|
| Same words | 25/25 | 25/25 |
| Misspelled | 46/50 | 50/50 |
| Reworded | 19/100 | 23/100 |
| Reworded and misspelled | 4/25 | 6/25 |
| Buried in a long message | 1/25 | 3/25 |

These scores ignore how sure the search is. Once unsure suggestions are hidden, so that it can say when nothing is similar, `words` drops to 0 of 100 on reworded tickets and `letters` to 3 of 100. The second script below prints every score.

The reworded tickets were written to mostly avoid the original words, so these scores compare search methods. They do not predict accuracy on real tickets.

## Run it

Requires Python 3.13. Node 22 runs the shared checks.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
lefthook install

python -m tests.eval.generate_tickets   # rebuild the tickets
python -m tests.eval.word_search        # print the full scores
node tools/checks/gate.mjs format lint typecheck test docs
```

## From branch to `main`

1. Push a branch. `.github/workflows/open-pr.yml` opens the pull request, titled after the first commit. The checks run on the push.
2. Someone other than the author reviews the exact commit for security and records the result as a commit status called `Security review`.
3. `.github/workflows/auto-merge.yml` waits for every required check, then rebase-merges. It stops if a check fails, the review is missing or the branch is behind `main`. A new commit needs a new review.

The ruleset on `main` still decides, and nothing bypasses it. Changes to `.github/`, `tools/checks/`, `lefthook.yml` or a gitleaks file are never merged automatically, because they could weaken the checks. Both workflows act only on branches in this repository, never on forks, and use GitHub's built-in token, so no access key is stored. They need **Settings > Actions > General > Allow GitHub Actions to create and approve pull requests**.

## License

MIT
