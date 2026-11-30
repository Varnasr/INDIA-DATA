# Checks and CI

Every failure these checks guard against is quiet. A stale page, a figure that no longer adds up or a missing translation would otherwise ship with no error anywhere. Run them before opening a pull request.

## The commands

```bash
pip install -r requirements.txt
python3 scripts/check_data.py          # data checks; rebuilds the data files with --check
python3 scripts/verify_bihar.py        # recomputes every Bihar figure from the raw files
python3 scripts/build_site.py --check  # every page matches its source and the shell
python3 scripts/stamp.py --check       # every reference carries its file's current stamp
python3 scripts/build_i18n.py --check  # the translation pieces match i18n/<lang>.json
python3 scripts/stage_site.py          # every top-level entry is published or kept back
python3 scripts/check_contrast.py      # colour tokens, both themes
python3 scripts/check_i18n.py          # every string translated, placeholders and links intact
python3 scripts/check_writing.py       # the writing rules on the site's own words
```

The two dependencies, pandas and openpyxl, are pinned in `requirements.txt`, because a pandas that reads a sheet differently would move the published figures without an error.

## What CI runs

`.github/workflows/ci.yml` runs on every push to `main` and every pull request to it. It installs Python 3.11 and the two dependencies and runs each command above in turn. A last step checks that every CSV under `data/` parses and has rows of one width. A newer commit on a pull request cancels the run still going for an older one.

## What check_data.py covers

`scripts/check_data.py` ran 71 checks on 30 November 2026, and each names the failure it guards against. They fall into a few groups.

- Every builder's output is current. Each builder is run with `--check`, so a source changed without a rebuild fails.
- The Bihar and Hyderabad totals are pinned to the figures the lists give, and the joins that once went wrong (a join on booth that counted each booth six times, two seats in Bihar that share a name) are pinned so they cannot come back.
- No file under `data/bihar` carries a field shaped like an EPIC number.
- Every shared state page's figures add up, and so do the figures of each state with its own analysis.
- A final roll that is more than two days overdue and not recorded fails, unless the state is listed in `FINAL_PENDING` in the script with a dated reason.
- The researched pages (disputes, courts, events, RTI replies, further reading, the panels, datasets, case studies, the brief, logical discrepancies and West Bengal's tribunals) carry only items that a second reading confirmed or corrected.
- The weekly digest keeps to its week, to the figures in that week's What's new entries, to the writing rules and to pages that exist.
- The forms are wired for Netlify, and the terms page describes each of them.
- The feed, the calendars, the data index and the frame rules are sound.
- Every "What to do now" page is current, has a schedule, cites only sources that exist and links back to its overview.
- Every page opens with "In short" and carries questions, and every findings page links to its method page.

Read the script for the full list. A check reads its failure in plain words, so a red run says what is wrong.

## Rehearsing a date

`FINAL_CHECK_DAY=YYYY-MM-DD` makes `check_data.py` and `add_final.py` act as if the day were that date. Use it to see what would fail once a final roll falls due.

## What the checks cannot see

`check_writing.py` catches what a pattern can, such as a dash, a banned word or an "X, not Y" turn. It cannot see a fragment, a flourish or a sentence hinged on a colon. Read what you write.
