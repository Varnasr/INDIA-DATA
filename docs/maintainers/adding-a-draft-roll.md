# Adding a summary-revision draft

The special summary revisions with 1 January 2027 as the qualifying date publish a draft roll in each state they cover. A draft is recorded with `scripts/add_draft.py`.

## Which drafts are due

```bash
python3 scripts/add_draft.py --due
```

This lists every state with a summary-revision draft, its date, and whether it is recorded. The schedules are the `ssr` blocks of the timeline steps in `data/india/process.json`. A later block naming a state replaces an earlier one. A block marked "postponed", with no dates, stops the state's schedule until a later block gives new dates, and a draft for that state is refused until then.

## Recording it

Read the Chief Electoral Officer's draft-roll note, from the same places as the final rolls. Put the figures in a small JSON file, with the keys given in the docstring at the top of `scripts/add_draft.py`. Then run it.

```bash
python3 scripts/add_draft.py --json draft.json --dry-run   # refusals, warnings and the diff
python3 scripts/add_draft.py --json draft.json             # write the row and run check_data.py
```

The script refuses a draft whose sexes do not add up, one dated before the order or after today, and a state that no summary revision covers. It warns when the date differs from the schedule, when the source is not official, and when the draft is more than 3 per cent from the final roll before it.

It writes one row of `data/india/raw/ssr_draft.csv`, with the intensive revision's final roll from `final.csv` beside it, then runs `scripts/build_ssr_draft.py`, which writes `data/india/ssr_draft.json`, and `check_data.py`. The change from the final roll to the draft is printed and is never added to any figure the pages show.

## Where it appears

The summary revision page, the claims box on each state's overview, the summary-revision section of each "What to do now" page and the table on the page on how the revision was run all read `data/india/ssr_draft.json`. A new draft needs no edit to any of them.

## Special campaign days

The days on which booth level officers sit at the polling stations to take claims come from `data/india/raw/ssr_campaign.json`, read twice each. The Commission left them to each Chief Electoral Officer, so a state has them only where a source gives them, and a source that speaks for one district is kept to that district. The build stops on a day outside the state's claims window.

## Merging

A second reader checks every figure before the merge, as for a final roll. Add a What's new line, and merge with the day's other work.
