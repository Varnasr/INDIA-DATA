# Off the Roll

[Off the Roll](https://offtheroll.in) counts the names left off and deleted from India's electoral rolls in the Special Intensive Revision of 2025 and 2026, state by state, from the lists and tables the Election Commission and the Chief Electoral Officers published. It is published by [ImpactMojo](https://www.impactmojo.in/). This repository holds the site's sources, data, build scripts and checks.

On 30 November 2026 the site covered all India and 33 states and union territories. Thirteen have an analysis of their own (Bihar, Telangana with Hyderabad's Old City, Tamil Nadu, Karnataka, West Bengal, Kerala, Rajasthan, Uttar Pradesh, Delhi, Maharashtra, Gujarat, Uttarakhand and Assam), and twenty share one page design. Where a state published its figures by constituency or district, each has its own page. The site also follows the special summary revision with 1 January 2027 as the qualifying date, the court cases, protests and RTI replies about the revision, and what electors can do in each state at the stage its revision has reached.

The site publishes counts only. No name, EPIC number or address of any elector is published, committed or linked.

## Documentation

The documentation is published at [offtheroll.in/docs](https://offtheroll.in/docs/), linked from every page's footer. Its source is [`docs/`](docs/README.md), with the table of contents in [`docs/SUMMARY.md`](docs/SUMMARY.md).

- Readers can start with [using the site](docs/readers/using-the-site.md), [what to do if you were left off](docs/readers/what-to-do-now.md), and a guide to each part of the site.
- Journalists and researchers can start with [the words we use](docs/journalists/words-we-use.md), [sources and checking](docs/journalists/sources-and-checking.md), [citing and reusing](docs/journalists/citing-and-reuse.md) and [data formats](docs/journalists/data-formats.md).
- Maintainers can start with [architecture](docs/maintainers/architecture.md), [checks and CI](docs/maintainers/checks-and-ci.md), [deploying and publishing](docs/maintainers/deploy-and-publish.md), [adding a final roll](docs/maintainers/adding-a-final-roll.md) and the other guides.

`CLAUDE.md` is the maintainer's runbook.

## Commands

```bash
pip install -r requirements.txt
python3 scripts/check_data.py           # data checks, run by CI; rebuilds the data files with --check
python3 scripts/add_final.py --due      # final rolls: due and recorded
python3 scripts/add_draft.py --due      # summary-revision drafts: due and recorded
python3 scripts/check_contrast.py       # assets/sir.css tokens, both themes
python3 scripts/build_site.py           # every page, from site/places.json and site/pages; --check in CI
python3 scripts/build_i18n.py           # translation pieces, from i18n/<lang>.json; after build_site, before stamp
python3 scripts/stamp.py                # cache busting; run on every deploy
python3 -m http.server 8000             # then open http://localhost:8000
```

CI (`.github/workflows/ci.yml`) runs `check_data.py`, `verify_bihar.py`, `build_site.py --check`, `stamp.py --check`, `build_i18n.py --check`, `stage_site.py`, `check_contrast.py`, `check_i18n.py` and `check_writing.py`, and checks that every CSV under `data/` parses. [Checks and CI](docs/maintainers/checks-and-ci.md) describes each.

## Deploying

Netlify builds the site from `main` with `build_site.py`, `stamp.py` and `stage_site.py _site`, and publishes only `_site`, which holds the pages and the data they read. Scripts, raw research files, notes, `archive/` and these documents are not published. Auto-publishing is locked, so a merge goes live at the next daily publish at 20:00 IST. [Deploying and publishing](docs/maintainers/deploy-and-publish.md) has the details.

## Licence

MIT for the code. The analysis, charts, maps, tables and compiled data are under CC BY 4.0, with the credit "Off the Roll, ImpactMojo". Official data and other third-party material keep their own terms. See [`LICENSE`](LICENSE) and [Licence](docs/about/licence.md).

## Contact

Write to info@impactmojo.in, or use the [feedback form](https://offtheroll.in/feedback/).
