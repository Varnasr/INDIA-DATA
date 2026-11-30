# Architecture

Off the Roll is a static site. Every page is an HTML file written by a Python script from a source in `site/`, every figure is read from a JSON file under `data/` when the page loads, and Netlify serves a copy of only the files meant to be public.

## The layout of the repository

- `site/places.json` names the site and every place in it. Each place has its label, its zone, its pages and its downloads, and Bihar and Hyderabad also have their dashboard tabs. The site's title, address, contact address and credit are at the top.
- `site/pages/<path>/index.html` holds the content of each page. Its first line is a comment holding a JSON object with the page's title, description and place. The content follows, and after a `<!--scripts-->` line come the scripts the page loads.
- `scripts/build_site.py` writes every page at `<path>/index.html` in the repository root, inside one shell (the head, the header, the Places and Start here menus, the tab row and the footer). It also writes `sitemap.xml`, `robots.txt`, `data/search.json` and, through `scripts/build_feeds.py`, `feed.xml`, `calendar.ics`, `calendar/<state>.ics`, `data/index.json` and `_headers`. A built page is never edited by hand.
- `data/<place>/raw/` holds each place's research files, with a `SOURCES.md` naming every source document. A builder for each place reads them and writes `data/<place>/*.json` and the CSV tables.
- `data/india/` holds the All India files, and `data/india/raw/` the research behind them, including the disputes, the reading list, the events, the RTI replies and the record of the process in `data/india/process.json`.
- `assets/` holds the one stylesheet (`assets/sir.css`), the shared helper script (`assets/sir.js`), the scripts that draw the shared state page, the constituency and district pages, the "What to do now" pages and the embedded charts, and the translation pieces under `assets/i18n/<lang>/`.
- `i18n/<lang>.json` holds the translations. [Translations](translations.md) describes them.
- `downloads/` holds the Excel workbooks and the zip, and `reports/` the PDF reports and slides. `scripts/reports/build.sh` rebuilds the reports.
- `archive/` holds older working files and is not published.

## Pages hold no figures

A sentence that states a figure is computed from the data when the page loads. The shared state page, the constituency pages, the district pages and the embedded charts hold no figure in their sources at all. They name their place, and a script draws everything from that place's data file. This is what lets a new final roll reach every page that mentions it without anyone editing prose.

## The data builders

Each builder is a script in `scripts/` named `build_<thing>.py`. Each writes its output from its inputs and has a `--check` mode that fails if the committed output is stale. The main ones are these.

- `build_india.py` writes `data/india/states.json`, the national table, from `data/india/raw/states.csv`.
- `build_states.py` writes the summary of each state on the shared page from its `raw/normal.json`. The shape of that file is in `scripts/state_schema.md`.
- `build_bihar.py`, `build_hyderabad.py`, `build_tamilnadu.py` and a builder for each other state with an analysis of its own write that state's files.
- `build_disputes.py`, `build_courts.py`, `build_events.py`, `build_rti.py`, `build_reads.py`, `build_panels.py`, `build_datasets.py`, `build_cases.py`, `build_brief.py`, `build_flags.py` and `build_wbtrib.py` write the researched pages' data. [Adding a disputes item](adding-research-items.md) describes the pattern they share.
- `build_now.py` writes `data/india/now.json`, which the "What to do now" pages read, and `build_ssr_draft.py` writes `data/india/ssr_draft.json`.
- `build_repository.py` writes the workbooks, the zip and the downloads manifest.

`scripts/check_data.py` runs every builder's `--check`, so a source changed without a rebuild fails CI.

## Page generators

Some page sources are written by scripts, because there are thousands of them.

- `make_state_pages.py` writes the overview, questions and method page sources of a state on the shared page, and its entry in `site/places.json`.
- `make_seat_pages.py` and `make_district_pages.py` write one page source per constituency and per district.
- `make_now_pages.py` writes the "What to do now" page sources from one template.
- `make_embed_pages.py` writes the pages under `embed/`.

Each has a `--check` mode. Run `build_site.py` after any of them.

## Adding a state

A state on the shared page is a row in `STATES` in `build_states.py` and a research folder with `raw/normal.json` and `SOURCES.md`. Running `build_states.py` writes its summary, and `make_state_pages.py`, run once, writes its three page sources and its entry in `site/places.json`. A state's "What to do now" page is a row in `PAGES` in `build_now.py`, a run of `make_now_pages.py` and `build_now.py`, and then the usual site build and translations.

## Cache busting

`scripts/stamp.py` gives every script, stylesheet, data file and download a page loads an address ending in `?v=` and a short hash of the file's contents. A changed file therefore has a new address, and a browser cannot pair a new page with an old copy of it. Data files fetched by scripts go through `SIR.json` in `assets/sir.js`, which uses the hashes `stamp.py` writes into `assets/i18n.js`. A new fetch must go through `SIR.json`. `stamp.py` also writes the build's hash into every page's "Cite this page" box.

## Security headers

`netlify.toml` sets a Content-Security-Policy on every response. It allows only the site's own files, Chart.js from cdnjs, the fonts for Indian languages from Google Fonts and the anonymous visit tally. `script-src` has no `'unsafe-inline'`. Page scripts are written inline in `site/pages`, and the build moves them into files. Events are bound with `addEventListener` and never with an inline handler.

Every published path except `/embed/` refuses to be framed by another site. `_headers` sends `frame-ancestors 'none'` and `X-Frame-Options: DENY`, and `netlify.toml` opens `/embed/` to any site. Netlify joins the values of a header that two matching rules set, so the `/*` block in `netlify.toml` carries no frame rule. `check_data.py` fails if either half drifts.

The files under `/data/` are served with `Access-Control-Allow-Origin: *` and cached for an hour, and the files under `/assets/` are cached for a year.

## What is published

`scripts/stage_site.py` copies only the public files into `_site`, and Netlify publishes only `_site`. The copy holds the page folders, `assets`, `data`, `downloads`, `fonts`, `reports`, the calendars and the root files it lists. Inside them it leaves out every `raw/` folder, every `.md`, `.py`, `.mjs` and `.sh` file and the working files it names. A new top-level file or folder fails the check until it is named as published or kept back. This documentation folder and `.gitbook.yaml` are kept back.

`_redirects` carries 404 rules for the private paths as a second line behind the copy.

## Colours

The palette lives in tokens in `assets/sir.css`, with the dark block written twice. `scripts/check_contrast.py` measures every ink against every surface it is painted on, in both themes. Run it whenever colour changes.
