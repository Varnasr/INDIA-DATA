# Sources and how figures are checked

## Where the figures come from

Every figure is counted from lists and tables published by the Election Commission of India and the Chief Electoral Officers of the states, or from another public source that the page's method page names. Each state's method page names the exact tables behind its figures and says what they can and cannot show. In the repository, each state's research folder (`data/<state>/raw/`) holds a `SOURCES.md` that records every source document with its address.

Some sources are official, such as a Chief Electoral Officer's press note, a table on an official site or a court order. Where an official document could not be read, a figure may come from a press report of it, and the page says so. A figure from a news report, from counsel or from a source a newspaper does not name is marked as that source's claim.

Some figures need other public data beside the rolls. These include the 2011 Census, NFHS-5, the Election Commission's statistical reports of election results, and population projections. Each is named on the page that uses it.

Religion and caste do not appear in any official table. On the Bihar and Hyderabad pages they are estimated from names and given as a range. A figure from a news report that estimated religion from names is marked as the report's.

## How the counts are checked

- Every count is checked against the totals printed in its source. Each state's data file is built by a script that checks its identities, such as the reasons adding up to no more than the names left off and a district's constituencies adding up to the district's own figure, and the build stops if they do not.
- The Bihar figures are computed a second time from the raw files by a separate script that shares no code with the build, and the two must agree.
- A final roll or a summary-revision draft is recorded only when its figures add up, and a second reader checks every figure before it is merged.
- Rates are stored to four decimals and shown to one, so a figure on a page is never a rounded figure rounded again.

## How the researched items are checked

Every item on the pages of disputes, court cases, events, RTI replies, further reading, case studies and the commentators' panels, and every point in the rights section of the brief, is read twice. A first reader opens the source and records the claim, a verbatim quotation, the date and the address. A second reader opens the same source independently and confirms the item, corrects it, or rejects it. Only items that were confirmed or corrected reach the page, and a correction replaces what the first reading said. Items that could not be confirmed are listed under "What could not be confirmed" on the disputes and RTI pages. An entry on the datasets page, and a rule on the page on logical discrepancies, may rest only on items that were already read twice.

## Reports behind a paywall

When a source is a news report that is partly for subscribers, only the part that is free to read is used. That is usually the headline, the standfirst and the opening paragraph. The entry is marked as a subscription. When an entry was found to rest on text behind a paywall, the subscriber text was taken out and the change was listed on the [corrections page](https://offtheroll.in/corrections/).

## What is never used

The site does not use lists that name electors, and it does not use tables other people compiled from the named lists. Items that named or identified a private person, or that rested on anyone's religion, caste or citizenship, are left out.
