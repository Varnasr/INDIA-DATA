# Adding a disputes item and other researched items

The pages of protests and disputes, court cases, events, RTI replies, further reading, the commentators' panels, datasets, case studies, the brief and logical discrepancies are built from researched items. They share one pattern. Every item is read twice, and only an item the second reading confirmed or corrected reaches the page.

## The files

Each page has a research folder under `data/india/raw/`. For the disputes page it is `data/india/raw/disputes_research/`, which holds these files.

- The first reading, in one file per kind of item, which are `courts.json`, `protests.json`, `form7.json`, `software.json` and `up.json` for Uttar Pradesh. Each item carries an id, a section, the state, the date, whether the source is primary or press, the outlet, the case where there is one, the headline, the address, the claim in the site's own words, a verbatim quotation, and the Commission's reply where one was reported.
- The second reading, one file per first-reading file, named `verified_<name>.json`. For each item id it holds a status (`confirmed`, `corrected`, or another such as `rejected` or `superseded`) and a note saying what was checked. A corrected item carries the corrected fields, which replace the original claim, quote, date, address or other field.
- `tags.json`, which gives every item its court, the organisations acting or acted against, the places named, and one to three issues from a fixed list. The page's filters read these. Tags are assigned from the item's own text only, and no private individual is tagged.
- `listings.json` and `verified_listings.json`, the hearings and deadlines ahead that a source dates, for the "Next in court" list and the calendars. A listing must name a disputes item on the page and carry its court, matter and what is due in each of the five languages.

## Adding an item

1. Open the source and write the item into the right first-reading file, with a new id, the claim in plain words that keep the [writing rules](writing-rules.md), and a quotation copied exactly from the source.
2. Have a second reader open the same source independently and record the result in the matching `verified_<name>.json`.
3. Add the item's tags to `tags.json`.
4. Run the builders.

```bash
python3 scripts/build_disputes.py
python3 scripts/build_courts.py
python3 scripts/check_data.py
```

`build_disputes.py` writes `data/india/disputes.json` and `disputes.csv`. It fails on an item with no tags, an issue outside the list, a missing source, date or claim, or a dash in a claim. Items that were not confirmed are listed on the page under "What could not be confirmed" with the reason. `build_courts.py` then groups the court entries into matters. An entry that names a case number no matter holds, beside one a matter does, fails the build, so a person decides each new connection in that script, in a matter's numbers, phrases or links in `MATTERS`, or in `JOINED` or `RELATED`.

## The rules for every researched item

- The claim is the site's own sentence and keeps the writing rules. The quotation, the headline and the address stay the source's own.
- A party's claim is its allegation, under its name, with the Commission's reply beside it where one was reported. Nothing says the revision was meant to exclude anyone.
- A private person is described by their role and never named. Officials acting in office, politicians, judges, lawyers and public commentators are named.
- No item links a list that names electors, or a file of rows compiled from such lists.
- When a source is partly for subscribers, only its free part is used, and the item says it is a subscription.

## The other researched pages

The other pages follow the same pattern with their own folders and builders.

- The events are in `data/india/raw/events_research/`, built by `build_events.py`.
- The RTI replies are in `data/india/raw/rti_research/`, built by `build_rti.py`. An applicant is given as an organisation or a role, and no private applicant is named.
- The further reading is in `data/india/raw/reads_research/`, built by `build_reads.py`.
- The commentators' panels are in `data/india/raw/panels_research/`, built by `build_panels.py`. The national figures in the site's own text are written as keys in braces, which the build fills from `data/india/states.json`.
- The datasets are in `data/india/raw/datasets_research/`, built by `build_datasets.py`. An entry may rest only on items the site already carries after their second reading.
- The case studies are in `data/india/raw/cases_research/`, built by `build_cases.py`.
- The brief's rights section is in `data/india/raw/brief_research/`, built by `build_brief.py`.
- The page on logical discrepancies is built by `build_flags.py` from items already on the site, with passages quoted word for word in `data/india/raw/flags_research/`.
- West Bengal's tribunals are in `data/westbengal/raw/tribunals.csv` and `tribunal_orders.csv`, built by `build_wbtrib.py`. Every figure names its source and a site item that cites the same address.

Each builder's docstring sets out its own rules. Each has a `--check` mode, and `check_data.py` runs it.

## After adding

Add a What's new line to `data/updates.json` for anything a reader can use. If the item changes something already on the site, add a corrections entry to `site/pages/corrections/index.html` as well.
