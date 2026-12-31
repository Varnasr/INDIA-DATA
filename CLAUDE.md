# INDIA-DATA

Shared engineering standard: @.claude/engineering-standards.md. It applies to all work in this repository. This file adds what is specific to the project, and wins where the two disagree.

The SIR analyses hub at offtheroll.in: counts of electors left off or deleted in
the Special Intensive Revision, state by state, with Bihar and the other states
analysed in more detail. Static HTML, Chart.js from cdnjs, one stylesheet
(`assets/sir.css`) and one helper script (`assets/sir.js`) shared by every page.
Netlify deploys the repository root from `main`. The full working notes for this
repository are kept in a separate private repository; ask the maintainer.

## Commands

```bash
pip install -r requirements.txt
python3 scripts/check_data.py           # data checks, run by CI; rebuilds the data files with --check
python3 scripts/add_draft.py --due      # summary-revision drafts: due and recorded
python3 scripts/check_contrast.py       # assets/sir.css tokens, both themes
python3 scripts/build_site.py           # every page, from site/places.json and site/pages; --check in CI
python3 scripts/build_i18n.py           # translation pieces, from i18n/<lang>.json; after build_site, before stamp
python3 scripts/stamp.py                # cache busting; run on every deploy
python3 -m http.server 8000
```

## Rules that keep the data honest

- **Aggregates only.** This repository holds counts. Never commit names, EPIC
  numbers or row-level voter lists, or links to them. CI fails on an EPIC-like
  field under `data/bihar`.
- **Never edit a built page.** Every page is written by `scripts/build_site.py`
  from `site/places.json` and `site/pages/<path>/index.html`. A new state or
  place is an entry in `places.json` and a folder in `site/pages`.
- **Sentences come from the data.** Findings on a page are computed from the JSON
  when the page loads. Do not hard-code a figure in prose.
- **Each place is measured in its own measure** (names left off, names removed,
  fall in the roll). Do not rank or add across places.
- **Left off, deleted and fall in the roll are different counts.** Use the words
  the site's "Words we use" section defines, and `scripts/check_writing.py` will
  fail on the ones it can catch.
- **Rates are stored to four decimals.** Pages show one decimal through
  `SIR.d`. Do not round a stored figure to the precision it is shown at.
- **`ac_name` is not a key.** Join constituencies on `ac_number`.
- **Every file a page loads carries `?v=<hash>`**, written by `scripts/stamp.py`.
  A new `fetch` must go through `SIR.json`.
- **Translations live in `i18n/<lang>.json`.** Pages never load them whole:
  `scripts/build_i18n.py` splits each into a core, a file per shared script
  with sentences, and a file per page group, and `check_i18n.py` fails if a
  page shows a string that none of its files holds.
- **Content-Security-Policy:** `script-src` has no `'unsafe-inline'`. Write page
  scripts inline in `site/pages` as before (the build moves them out) and bind
  events with `addEventListener`, never an inline handler.
- **Thumpboard** keeps a second count. `assets/sir.js` loads `c.thumpboard.com/p.js`
  after the Do Not Track and Global Privacy Control check, with `data-storage="none"`.
  The Terms page's privacy section and `netlify.toml`'s `script-src` and
  `connect-src` name it. Change all three together.
- **Colours** live in `assets/sir.css` tokens with the dark block written twice.
  `scripts/check_contrast.py` measures them; run it when you touch colour.
- **Every merge to `main` is a production deploy**, and a deploy costs money.
  Batch work and merge once.
- **Publishing is separate from building.** Auto-publishing is locked, so a
  merge builds and nothing goes live until a build is published, once a day at
  20:00 IST, by `tools/publish-locked.py` in the Democracy-by-Design repository,
  which publishes every locked site on the Netlify team. A Claude scheduled task
  starts it at 20:01 IST, because GitHub starts its own scheduled runs hours late.

## Feeds, calendars, embeds and alerts

- `scripts/build_site.py` also writes, through `scripts/build_feeds.py`,
  `feed.xml` (from `data/updates.json`), `calendar.ics` and `calendar/<state>.ics`
  (from `data/india/process.json`, `states.json` and `events.json`),
  `data/index.json` (every published data file) and `_headers`. All are
  committed, deterministic and covered by `--check`. Calendars are CRLF by
  RFC 5545 (`.gitattributes`); read them with `newline=''`.
- **Framing.** Netlify joins the values of a header that two matching rules set,
  so the `/*` block in `netlify.toml` carries no frame rule. `_headers` sends
  `frame-ancestors 'none'` and `X-Frame-Options: DENY` for every published
  folder except `embed/`, which `netlify.toml` opens to any site.
  `check_data.py` fails if either half drifts.
- `/embed/<place>/` pages come from `scripts/make_embed_pages.py`; their shell has
  no header or footer. A state's chart adds its constituency table up by district
  in the measure `assets/seat.js` names, so it never sets one state against another.
- The final-roll alert form (`roll-alert`) is written by `build_site.py` on every
  pending state's overview and on `india/process/`. Nothing sends mail: the owner
  sends each alert by hand. The terms page describes it; keep the two in step.
- "Cite this page" carries the build hash `scripts/stamp.py` writes; the date
  without a script is the latest date in `data/updates.json`.

## "What to do now" pages

Every state and union territory with a schedule of the revision in
`process.json` has a page at `<state>/now/` (Telangana's is
`hyderabad/telangana/now/`), 32 in all. Assam, Himachal Pradesh, Jammu and
Kashmir and Ladakh have no schedule and no page. Where the Commission's special
summary revision of 15 October 2026 covers a state, the page shows its dates
by stage, and West Bengal's carries the Supreme Court's orders on the
appellate tribunals. The states are `PAGES` in `scripts/build_now.py`;
`scripts/make_now_pages.py` writes their sources from one template, and
`build_now.py` writes `data/india/now.json`, the sources each step cites (by
key into help.json, process.json's forms and timeline, and the disputes) and
each state's extras. `assets/now.js` decides the stage in the browser with
`SIR.owin.stage`, the claims box's own code, so the page changes with the date.
A step says only what its cited document says, and a step with no source is
left out. A new state is a row in `PAGES`, a tab in `places.json`, a run of
both scripts, then the usual build and translations. `check_data.py` fails on a
state with no schedule, a cited key that does not resolve, or a page that does
not link back to its overview.

## Final-roll day

`python3 scripts/add_final.py --due` lists every state whose final roll is not
recorded and the date it is due, from `data/india/process.json` (the latest
schedule step, or a later date reported in the press). `check_data.py` fails
once a due date is more than two days past (`FINAL_GRACE_DAYS`, since CEOs
often publish late or the next day) if the roll is not recorded and the state
is not in `FINAL_PENDING` there with a reason that starts with its date.
`FINAL_CHECK_DAY=YYYY-MM-DD` fakes the day for both scripts, to rehearse.

Where each state's Chief Electoral Officer has published before, as the
repository cites it. Look for the final-roll press note first, then the
office's account on X, then the press.

- Maharashtra: ceoelection.maharashtra.gov.in, Downloads, PDF, Notification (English and Marathi notes).
- Haryana: ceoharyana.gov.in, and the state's releases at prms.prharyana.gov.in.
- Andhra Pradesh: x.com/CEOAndhra, and the Commission's documents on eci.gov.in.
- Telangana: x.com/CEO_Telangana. Telangana Today has carried its schedules.
- Nagaland: ceo.nagaland.gov.in, media/sir2026.
- Jharkhand: no CEO site is cited here. The draft came through ETV Bharat and
  The Hindu, and the date of 30 November through Town Post quoting the CEO.
- Delhi: ceodelhi.gov.in, PDFFolders/2026, and x.com/CeodelhiOffice.
- The Commission's schedules are on pib.gov.in.

Read in the note: the final roll of general electors, and service electors
apart from it; men, women and third gender; the names added and deleted after
the draft, by form; any names withheld; and the draft as the note prints it,
which must agree with ours within half a per cent.

Then write the figures to a small JSON file (the keys are in the docstring of
`scripts/add_final.py`) and run, with `PLAYWRIGHT_CORE` set:

```bash
python3 scripts/add_final.py --json mh.json --dry-run   # refusals, warnings and the diff
python3 scripts/add_final.py --json mh.json             # write, rebuild, run every check
```

It refuses a final roll at or below zero, dated before the draft or after
today, whose sexes do not add to it, whose draft plus additions less
deletions misses it (exactly for `exact`, within 0.1 per cent for `rounded`),
or whose source puts the draft more than half a per cent from ours. Use `net`
or `no` with a note otherwise, and leave `electors_draft` out if the source
counts its draft on another footing. Five states in one day are five runs,
one after another, each rebuilding everything (about two minutes each). It warns when the source is not an
official site or a CEO's account. It writes `data/india/raw/final.csv`, the
state's `normal.json` (shared page) or `raw/final.json` (Maharashtra, Delhi,
Telangana, Karnataka), and a published step in `process.json`. The pages of
Maharashtra, Delhi and Telangana switch from "due on" to "published on" by
themselves. It leaves to a person, and prints with drafts: the What's New line
(`data/updates.json`), `SOURCES.md`, a corrections entry if a recorded figure
changed, the front-page card, process.json's prose and the claims dates of
the new schedule step, and the reading-page panel sentences.

The reading-page panels take their national figures from
`data/india/states.json` when `scripts/build_panels.py` runs, which
`add_final.py` does. `data/india/raw/panels_research/plain.json` never writes
one out. It names each in braces, such as `{final.removed}`,
`{final.made_up_pct:1}`, `{n.no_final:Word}` or
`{states.West Bengal.withheld}`, and the top of `build_panels.py` lists the
forms. The build fails on a key states.json does not carry, on a count of a
thousand or more that equals a national one, and on any count of states, rate
or share written in the words that name a national set ("24 states with a
final roll", "13.8 per cent of the names left off"), whatever its value. A
figure that only looks national, such as a person's own set of states, goes
in that person's `literal` list with the phrase and the reason. A count of
states in words fails once it falls below two, because its sentence then
needs rewriting. `add_final.py` prints each sentence whose figure moved, as it
now reads, and the `literal` phrases. Read them once for sense. The figures
need no editing.

Commit the sources only, open the pull request and merge once for the day's
states. Nothing goes live until the 20:00 IST publish. When the owner says
"publish", run the "Publish locked sites" workflow in Democracy-by-Design for
this site.

## Summary-revision drafts

The Commission's special summary revisions (1 January 2027 qualifying date)
publish draft rolls on dates that the Commission has moved more than once
(West Bengal's went from 23 November to 15 December). Read the current date
for each state from `scripts/add_draft.py --due`, not from this file. They are the
`ssr` blocks of timeline steps in `data/india/process.json`, and a later
block naming a state replaces an earlier one.

`python3 scripts/add_draft.py --due` lists them and whether each is recorded.
Read the CEO's draft-roll note (the same places as the final rolls above),
put the figures in a small JSON file (keys in the script's docstring), run
`python3 scripts/add_draft.py --json <file> --dry-run`, read the refusals and
warnings, then run it without `--dry-run`. It writes one row of
`data/india/raw/ssr_draft.csv`, with the intensive revision's final roll from
`final.csv` beside it, and runs `check_data.py`. It refuses a draft whose
sexes do not add up, one dated before the order or after today, and a state
in no summary revision. It warns when the date differs from the schedule,
when the source is not official, and when the draft is more than 3 per cent
from the final roll before it. The page india/summary-revision/ reads
data/india/ssr_draft.json, process.json and states.json in the browser and
shows every draft against its final roll, so a new draft needs no edit to it.
A second reader checks every figure before the merge, as for a final roll.

## West Bengal's appellate tribunals

`westbengal/tribunals/` reads `data/westbengal/tribunals.json`, which
`scripts/build_wbtrib.py` writes from `data/westbengal/raw/tribunals.csv` (one
row a dated figure: the words of its source, who gave it, its basis, its
address and the site item that cites that address) and `tribunal_orders.csv`
(the orders and events). A row with no source, an item the site does not show
or an item that does not cite the row's address fails the build. Figures for
the same measure and date, or from the same document where one is undated, that
cannot both be true are flagged, and so is a count of appeals filed or decided,
or of judges who resigned, lower than an earlier one. A count its source says
covers only part of the whole (the Civic Research Group's portal counts) carries
approx `part` and is read as a floor, so it is never flagged for being lower. Nothing is corrected: a new figure is a new row, read from its
source, and the page shows each with its flag. `check_data.py` runs `--check`.

## Court cases

`india/courts/` sets the court cases on the revision out matter by matter, from
`data/india/courts.json`, which `scripts/build_courts.py` writes from
`data/india/disputes.json` (confirmed entries only) and its listings. The
matters are `MATTERS` in that script. An entry joins a matter by a case number
read from its case field, by a phrase the matter's entries use for themselves,
or by a link the script accepts only when one entry cites the other before the
same court. A second number joins a matter only through an entry named in
`JOINED` that writes it beside the first. Anything looser is listed as related
and never counted in the matter, and an entry naming an unknown number beside a
matter's number fails the build, so a new entry that connects two cases is
decided by a person. Everything else with a case field is under "Other cases",
by court. Matter titles carry their own translations in the script.
A matter that holds separate cases on one subject (West Bengal's appellate
tribunals, the Karnataka High Court petitions against the Form 7 FIRs) carries
a `note`, with translations, that the page prints beside it. A case title is
shown only where the lead petition's parties are public, so the batch on the
Commission's functioning has none.
`check_data.py` runs it with `--check`. After adding disputes entries, run
`build_disputes.py`, then `build_courts.py`.

## Writing

Plain, full sentences with facts in them. No em dashes, no "X, not Y" turns, no
stock vocabulary, no emoji. `scripts/check_writing.py` catches what a pattern can;
read what you write.

## Private pages

`/briefs/iycc/` is a page for one group, served by the edge function
`netlify/edge-functions/iycc-brief.js` only after the password is entered. The
repository is public, so the page sits in that file only as AES-GCM ciphertext.
The key and the password are the Netlify environment variables `IYCC_KEY` and
`IYCC_PASSWORD`, and neither is ever written to the repository. Changing either
signs everyone out. The text is kept in the owner's Claude Docs note and is
re-encrypted from there when it changes. Nothing links to the page, and it sends
`noindex`.

## Documentation

`docs/` is the guide for readers, journalists and maintainers, and it is
published at `/docs/`, linked from every footer. `docs/index.html` is a
Docsify reader, the same arrangement as JanVayu and ImpactMojo: it reads the
Markdown in the browser. Docsify, its search and pagination plugins and the
themeable "simple" theme are copied into `assets/docs/` (licences in
`LICENSES.txt`), because the policy allows no inline script and no CDN but
cdnjs; `assets/docs/docs.js` holds the settings and `docs.css` paints the
theme with the tokens from `sir.css`. Edit `docs/SUMMARY.md` for the table of
contents: `build_site.py` writes `docs/_sidebar.md` from it with addresses
from the docs root, and `--check` fails if it is stale. `stage_site.py`
publishes Markdown under `docs/` and nowhere else.

Every page is translated into Hindi, Urdu, Bengali, Tamil and Telugu
under `docs/<lang>/`, by machine. The pages carry no notice of their own:
`assets/docs/docs.js` puts House of the People's notice at the top of every
translated page (machine translated, no native speaker has read it, the
English page is the reference) with a link to the same page in English, and
the language links in the top bar point at the same page in each language.
`build_site.py` writes one `_sidebar.md` per language from its `SUMMARY.md`;
`DOC_LANGS` lists them. Docsify applies an alias to its own result, so the
English sidebar alias must not match a language folder. Change an English
page and change its five copies in the same commit, or the translations say
something the English no longer does.

## The revision in 2026

`india/2026/` sets the year out month by month from `states.json` (drafts and
final rolls dated in 2026), `ssr_draft.json`, the court documents in
`courts.json` (kind `primary`) and the timeline in `process.json`, and ends on
where each state stands, read from the latest schedule. Nothing in it is typed:
a final roll added to `states.json` moves into its month and out of the list
still to come. It adds no figure across states and counts no entry the site
keeps. It has its own link-preview card, `assets/og/india-2026.png`, named by
the `"og"` field of its page source (`build_site.py` reads it) and drawn by
`og_cards.mjs`. The year is the `Y` constant in the page script.
