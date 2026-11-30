# Data files and formats

Every table behind the site can be downloaded, and every file the pages read can be read directly.

## The files

- Excel workbooks under `downloads/`, one for All India, one for each state with an analysis of its own, and one shared by the twenty states on the shared page. Each opens on a sheet describing the others and ends on a sheet describing every column. They hold the published tables the pages draw and the Chief Electoral Officers' own source tables.
- A zip, `downloads/all-tables.zip`, with every table as CSV.
- CSV tables under `data/`, such as `data/india/states.csv` (the state table), `data/india/final_rolls.csv`, `data/india/notices.csv`, `data/india/disputes.csv` and each state's `constituencies.csv` or `districts.csv`. The All India page and each state's pages list their own.
- JSON files under `data/`, which are what the pages read when they load. Each state has a folder, such as `data/tamilnadu/`, and the All India files are in `data/india/`.
- Reports as PDF and slides as PowerPoint, under `reports/`.

## The open data index

[data/index.json](https://offtheroll.in/data/index.json) lists every published data file with its path, a description, its format, its columns or keys, its size in bytes and its licence. On 30 November 2026 it listed 470 files. It also gives the licence note and the publisher.

## Reading the files from another site

Any website or program may read the files under `data/` directly, including from a page on another domain, because those files are served with `Access-Control-Allow-Origin: *`. They are cached for an hour. The pages themselves load each file at an address ending in `?v=` and a short hash of its contents, so a page is never paired with an older copy of a file. A program reading the files can use the plain address.

## Conventions

- Counts are integers. Rates are stored to four decimals, and a page shows them to one.
- Names and spellings of places follow the document each table comes from.
- A table that uses another count says so in its column descriptions. [About the data](https://offtheroll.in/about-the-data/) says what each count means.
- Constituencies are keyed by their number. A constituency's name is not a unique key, because two seats can share a name. Bihar has two seats called Kalyanpur and two called Pipra.

## What is not in the files

No file carries a name, an EPIC number or anything else that identifies an elector. The raw research folders, the build scripts and the working files are kept in the repository and are not published on the site.
