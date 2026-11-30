# Downloads, embeds, feeds and calendars

## Downloads

[Downloads](https://offtheroll.in/downloads/) holds every table behind the site.

- One Excel workbook for All India, one for each state with an analysis of its own, and one shared by the twenty states on the shared page. Each workbook opens on a sheet saying what every other sheet is, how many rows it has and what it cannot show, and its last sheet says what every column holds. A published table is one the pages draw. A source table is the Chief Electoral Officer's own and is found only in the workbook.
- One zip file, `downloads/all-tables.zip`, with every table as CSV, a list of the files and a sheet saying what every column holds.
- The reports as PDF and the slides as PowerPoint.
- A search that finds any column name in every table.

The Downloads button in the header of a place's pages opens this page at that place's workbook, and most of a place's pages carry a box near the foot with the workbook itself.

No file carries a name, an EPIC number or anything else that identifies an elector. The lists of names behind the Bihar and Hyderabad counts are not published and will not be. [Data files and formats](../journalists/data-formats.md) describes the files in more detail.

## Embedding a chart

A state's overview has a box headed "Embed this chart" with the code to place its chart on another website. The charts that can be shown this way live under `/embed/<place>/`. On 30 November 2026 there were fourteen, for All India and for Assam, Bihar, Delhi, Gujarat, Kerala, Maharashtra, Manipur, Meghalaya, Odisha, Rajasthan, Tamil Nadu, Uttarakhand and West Bengal. Each state's chart shows its districts in that state's own measure. These pages are in English only. Every other page on the site refuses to be shown inside another site's frame.

## The feed

[feed.xml](https://offtheroll.in/feed.xml) is an Atom feed with one entry for each day of What's new and one for each weekly issue.

## The calendars

[calendar.ics](https://offtheroll.in/calendar.ics) holds every state's draft and final roll, the Supreme Court's dated orders, the events still to come and the court hearings ahead. Each state has its own calendar under `calendar/<state>.ics`, linked from its overview, with that state's own dates. Any calendar application that takes an address can subscribe to them.

## The open data index

[data/index.json](https://offtheroll.in/data/index.json) lists every published data file, the CSV tables and the JSON files the pages read, with its path, what it holds, its format, its columns or keys, its size and its licence.
