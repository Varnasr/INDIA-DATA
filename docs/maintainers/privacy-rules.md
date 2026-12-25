# Privacy rules

## Aggregates only

The repository holds counts, and the site publishes counts. Never commit a name, an EPIC number, an address or a row-level voter list, and never link to one. `check_data.py` fails on a field under `data/bihar` shaped like an EPIC number. The repository holds counts made from the lists of names behind the Bihar and Hyderabad figures, and the lists themselves are not published.

Tables that other people compiled from the named lists are not used, and the datasets page links only a maker's landing page or the report that carried its work. It links no file of names or rows.

## People in the record

A private person in a report, such as a petitioner, an applicant under the RTI Act or a booth level officer, is described by their role and is not named. A case title is shown only where the lead petition's parties are public. Officials acting in office, politicians, judges, lawyers and public commentators are named. The tags on researched items name organisations and offices only.

No item rests on anyone's religion, caste or citizenship. Religion and caste appear only on the Bihar and Hyderabad pages, estimated from names and given as ranges.

## Forms

The site has four forms, for sharing a list or table, for supporting the work, for feedback and corrections, and for an email when a state's final roll is published. All four are Netlify forms, and what is typed in them goes to Netlify. The final-roll alert sends one email, by hand, on the day that state's final roll is published. Nothing is sent automatically. `check_data.py` fails if a form is not wired for Netlify or if the terms page does not describe it. If a form changes, change the privacy section of the terms page in the same commit.

## Visits

The site counts visits without knowing who makes them. A page view, a chart shared or downloaded, an install or a search adds one to a tally for that day, that kind of action and that page. The tally carries no device identifier, no search words and nothing that could tie it to a person, and nothing is counted when the browser sends a Do Not Track or Global Privacy Control signal. The tables behind the tally are defined in `supabase/migrations/`. A second count is kept by Thumpboard. `assets/sir.js` loads its script from c.thumpboard.com only after the Do Not Track and Global Privacy Control check, with `data-storage="none"`, so it keeps nothing in the browser. It receives the page's address and title, the browser's time zone and the ordinary request.

## Other services

The Content-Security-Policy in `netlify.toml` allows only the site's own files, Chart.js from cdnjs, the fonts for Indian languages from Google Fonts and the visit tally. If a page starts loading anything from another service, add it to the policy and to the privacy section of the terms page in the same commit. The policy also allows c.thumpboard.com, for Thumpboard's script and the counts it sends.

## Secrets

No key, password or token is ever written into the repository, because the repository is public. Values that a function needs are kept in Netlify's environment.
