# Adding a final roll

When a state's Chief Electoral Officer publishes the final roll of the intensive revision, it is recorded with `scripts/add_final.py`. The script checks the figures, writes them where the site reads them, rebuilds what depends on them and runs every check.

## Which rolls are due

```bash
python3 scripts/add_final.py --due
```

This lists every state whose final roll is not recorded, with the date it is due. The date comes from `data/india/process.json`, which holds the latest schedule step or a later date reported in the press. `check_data.py` fails once a due date is more than two days past and the roll is not recorded, unless the state is listed in `FINAL_PENDING` in that script with a reason that starts with its date. The two days allow for Chief Electoral Officers who publish late or the next day.

`FINAL_CHECK_DAY=YYYY-MM-DD` makes both scripts act as if the day were that date, for a rehearsal.

## Finding the figures

Look for the Chief Electoral Officer's final-roll press note first, then the office's account on X, then the press. The places each office has published before are listed in `CLAUDE.md` at the repository root.

Read these from the note.

- The final roll of general electors, and the service electors apart from it.
- Men, women and third-gender electors.
- The names added and deleted after the draft, by form.
- Any names withheld from the final roll while undecided.
- The draft as the note prints it, which must agree with the site's draft within half a per cent.

## Recording it

Write the figures to a small JSON file. The keys are in the docstring at the top of `scripts/add_final.py`. Then run it, with `PLAYWRIGHT_CORE` set.

```bash
python3 scripts/add_final.py --json mh.json --dry-run   # refusals, warnings and the diff
python3 scripts/add_final.py --json mh.json             # write, rebuild, run every check
```

The script refuses a final roll that is at or below zero, dated before the draft or after today, whose sexes do not add to it, or whose draft plus additions less deletions misses it. That sum must be exact when `figures` is `exact`, and within 0.1 per cent when it is `rounded`. It also refuses a source that puts the draft more than half a per cent from the site's. Use `net` or `no` with a note when the published figures do not allow more, and leave `electors_draft` out if the source counts its draft on another footing. It warns when the source is not an official site or a Chief Electoral Officer's own account.

It writes the state's row in `data/india/raw/final.csv`, the state's `raw/normal.json` (for a state on the shared page) or `raw/final.json` (for Maharashtra, Delhi, Telangana and Karnataka), and a published step in `process.json`. Then it runs the data builders, the site build and every check, and stops at the first that fails. Several states in one day are several runs, one after another.

## What is left to do by hand

The script prints drafts of the rest, which a person writes.

- The What's new line in `data/updates.json`.
- The state's `SOURCES.md`.
- A corrections entry, if a figure already recorded has changed.
- The front-page card.
- The prose in `process.json` and the claims dates of the new schedule step.
- The reading-page panel sentences, which `add_final.py` prints where a figure moved. The figures in them fill themselves in from `data/india/states.json`, so they need no editing. Read each sentence once for sense.

## Merging

Commit the sources only, open the pull request and merge once for the day's states. A second reader checks every figure before the merge. Nothing goes live until the 20:00 IST publish.
