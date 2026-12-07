# Notices to electors kept on the SIR draft roll: sources

Compiled 2026-10-03. Aggregates only. No list of individual electors, names or
EPIC numbers was opened, downloaded or counted. Several CEOs and district
offices publish the lists of persons issued notices (Karnataka, Delhi,
Telangana, West Bengal, and UP districts such as Sitapur, Amroha and
Maharajganj); those lists exist and were not opened.

`notices.csv` has one row per figure: state, phase, date of the figure,
category, count, whether the source gave it rounded (lakh or crore, "about",
"over"), primary or press, the URL that was read, the sentence the figure
comes from, and a note. Categories:

- `discrepancy`: electors flagged for "logical discrepancy" (also called
  "anomaly" or "mapping discrepancy"), that is, linked to the last intensive
  revision roll but with a mismatch the ECINET software flagged.
- `no_mapping`: electors who could not be linked to the last intensive
  revision roll ("unmapped", "no mapping").
- `all_notices`: notices issued or to be issued, both categories together.
- `hearings_held`: hearings or verifications completed.
- `deleted_after_notice`: electors marked ineligible or deleted after the
  notice process.

Several rows are interim figures from states where the notice phase was still
running on 2026-10-03 (all of phase 3 except Arunachal Pradesh, Manipur,
Sikkim, Odisha and Uttarakhand). The date column says when. Where two
sources disagree, both are rows and each note names the other. Do not sum
rows: the same quantity appears more than once.

## Primary sources (18 rows reach a primary document)

- **Goa**: CEO press note of 21/02/2026, https://ceogoa.nic.in/PDF/SIR2026/press-note-Final-publication.pdf.
  Unmapped 1,82,403; logical discrepancies 58,923 in five categories (progeny
  > 6, 3,348; father name mismatch, 41,116; parent age gap < 15, 7,197;
  > 50, 3,830; grandparent gap < 40, 3,432; they sum to 58,923); 35,780 marked
  ineligible after deciding those cases. The note does not give a count of
  notices issued.
- **Arunachal Pradesh**: CEO press note EN/OP/SIR-01/2026 of 22 September 2026,
  https://ceoarunachal.nic.in/componenthelper/getcomponentfile/68 (scanned,
  OCR'd). 85,175 + 1,33,413 = 2,18,588 notices; 28,899 found ineligible.
- **Manipur**: CEO press note of 6 September 2026,
  https://ceomanipur.nic.in/Documents/PressNote/2026-2027/PRESS%20NOTE%20SIR%20FINAL%20EROLL%202026.pdf.
  An image-only PDF; the figures were read off the page image (page 2,
  para 5). 91,178 + 11,30,655 = 12,21,833 notices; 26,362 marked ineligible,
  including those absent or found dead, shifted or repeated at the hearing.
  Logical discrepancy notices went to 58% of the draft roll.
- **Sikkim**: Sikkim government news release of 07-Sep-2026 on the CEO's
  briefing, https://www.sikkim.gov.in/media/news-announcement/news-info?name=Final+Electoral+Roll+under+SIR+2026+Published+in+Sikkim.
  72,135 + 52,384 = 1,24,519 notices; 16,485 found ineligible and deleted.
  Counted as primary because it is the state government's own release.
- **Haryana**: Haryana Public Relations Department release of 5 August 2026,
  https://prms.prharyana.gov.in/press-release/3846. 44,86,035 notices to be
  generated, 42,69,239 prepared. No split by category.
- **West Bengal**: Supreme Court order of 19 January 2026, W.P.(C) 1089/2025,
  https://api.sci.gov.in/supremecourt/2025/64235/64235_2025_1_30_67603_Order_19-Jan-2026.pdf,
  para 2: "approximately 1.40 crore individuals have been issued notices" and
  logical discrepancy "accounting for approximately 1.36 crore voters". The
  Court's words are "It appears that", so this is the Court's reading of the
  record, not a count it made. The CEO's final press note PN-05-2026
  (https://ceowestbengal.wb.gov.in/Downloads/News/Final%20Press%20Note%20CEO-PN-05-2026.pdf)
  was read and carries no notice counts; its 60,06,675 "under adjudication"
  are the notice cases still undecided on 28 February 2026, not a count of
  notices, so they are not a row here (they are in
  `data/westbengal/raw/adjudication_state.csv`).

## Press, by state

Every press row quotes the reporter's sentence. Most attribute the figure to
the CEO or the CEO's office; the note on each row says when they do not.

- **Uttar Pradesh**: The Hindu (PTI), 7 March 2026, CEO Navdeep Rinwa:
  notices 3.26 crore, of which 1.4 crore unmapped and 2.02 crore
  discrepancies. Those two add to 3.42 crore, not 3.26; the article does not
  explain it. The same article says 3.60 crore notices (93.8%) were served,
  which cannot be right against 3.26 crore and is treated as a misprint.
  Hearings around 2.80 crore by 7 March. The Times of India of 19 February
  2026, also reporting the CEO, gives the same 3.26 crore as 1.04 crore for no
  mapping and 2.22 crore for logical discrepancies, which adds up exactly, and
  ThePrint of 10 April 2026 repeats those two figures. The build prefers a
  total whose own report gives lists that add up to it, so the Times of India
  split is the one used. Deleted for not responding to notices:
  3,50,026 (New Indian Express, 11 April 2026).
- **West Bengal**: ECI breakdown of 91.46 lakh logical discrepancy cases and 30
  lakh unmapped (National Herald, 3 January 2026) against the Supreme Court's
  1.36 crore of 19 January; The Reporters' Collective's 1.31 crore initial flag
  and 95 lakh by 2 January (already in `process_research`). Hearings 9.3 lakh by
  14 January (Times of India). After adjudication 27,16,393 of 60,06,675 stood
  deleted (Indian Express, 7 April 2026).
- **Tamil Nadu**: CEO Archana Patnaik at the final roll (New Indian Express, 24
  February 2026): around 13 lakh mapping notices, roughly 1.58 crore logical
  discrepancies, around 2,000 of the mapping cases left out. A DMK application
  to the Supreme Court claimed 1.7 crore logical discrepancy forms (The Hindu,
  28 January 2026); recorded as a party's claim.
- **Kerala**: 36,88,948 notices, all heard (The Hindu, 14 February 2026, CEO
  Rathan U. Kelkar); 19.32 lakh no mapping and 17.56 lakh logical
  discrepancies (Indian Express, 21 February 2026). Ineligible after hearings:
  28,158 by 9 February, "close to 40,000" by 14 February. No final count found.
- **Madhya Pradesh**: 8,46,184 unmapped at the draft (NDTV, 23 December 2025;
  the same article also says "more than 8.35 lakh"); 2.35 crore initial
  logical discrepancy flag from ECI internal records (Reporters' Collective, 4
  February 2026). No count of notices issued was found.
- **Rajasthan**: about 11 lakh unmapped at the draft (New Indian Express and ETV
  Bharat, 16 December 2025) against more than 8.29 lakh in an ECI status report
  of 25 December (Amar Ujala). No logical discrepancy count found.
- **Gujarat**: about 44 lakh notices to be issued (Times of India, 7 January
  2026, an unnamed senior officer in the CEO's office). No split, no outcome.
- **Andaman and Nicobar Islands**: 25,407 unmapped to receive notices (Nicobar
  Times, 23 December 2025).
- **Phase 2 together**: around 5 crore hearing notices (NDTV, 10 April 2026,
  EC sources).
- **Delhi**: 13,79,785 no mapping and 19,33,134 logical discrepancies, 33,12,919
  in all (Hindustan Times, 21 September 2026; the same figures are in the writ
  petition reported by LiveLaw, The Hindu and Business Standard). Conflicts:
  32,27,443 notices "so far" and 13,40,213 not mapped (ETV Bharat, 21 September,
  from an analysis of EC data by Mandate Analytics), and "more than 31 lakh"
  (Newslaundry, 26 September, citing the CEO). Hearings 4,01,670 by 29 September
  (ThePrint/PTI); more than 350 marked ineligible by 27 September (The Hindu).
- **Karnataka**: 20.35 lakh logical discrepancies and 23.45 lakh no mapping,
  43.80 lakh in all (The Hindu, 20 August 2026); 43,81,141 notices generated
  (Hindustan Times, 5 September). HT's own split, 43,81,335 anomaly and
  23,45,500 unmapped, cannot both be right and its first figure is probably the
  total; not used as a split. Hearings 28.81 lakh by 25 September (Deccan
  Herald).
- **Telangana**: 92.88 lakh notices generated, 60.5 lakh logical discrepancies,
  32.3 lakh unmapped, hearings in 61.87 lakh cases, 46.88 lakh found eligible
  (Times of India, 29 September 2026, from the CEO's status). Frontline (26
  September) gives the same 60.5 lakh and "over 32 lakh".
- **Maharashtra**: 1,22,24,007 flagged, 62,48,281 logical discrepancies,
  59,75,726 unmapped (Times of India, 17 September 2026). Indian Express (2
  October) gives the same in lakh.
- **Jharkhand**: 63,24,116 notices: 14,03,205 no mapping, 45,55,227 logical
  discrepancies and 3,65,684 "demographic similar entries", a third category
  seen only here (Times of India, 6 August; ETV Bharat, 7 August 2026).
- **Odisha**: 12,98,779 unmapped + 45,37,613 logical discrepancies = 58,36,392
  notices; 24,070 found ineligible (New Indian Express, 22 September 2026).
- **Andhra Pradesh**: 44,28,444 notices; verification done for 44,00,225; 1,53,600
  declared ineligible by 24 September (ETV Bharat). No split found.
- **Uttarakhand**: 24.30 lakh notices targeted, 20.27 lakh served, 19,04,380
  logical discrepancies (New Indian Express, 6 August 2026); 97,186 marked
  "ineligible for final" at the final roll (Indian Express, 3 October 2026).
  The CEO said the ineligible were all logical discrepancy cases (Hindustan
  Times, 25 September).
- **Punjab**: 22.69 lakh logical discrepancies, 98.77% cleared by 23 September
  (Hindustan Times). No unmapped count found.
- **Chandigarh**: 1,37,814 notices proposed: 69,461 no linkage and 68,353
  logical discrepancies (The Tribune, 28 July 2026, from the district review
  meeting).
- **Meghalaya**: 6,51,735 notices: 2,22,786 no mapping and 4,28,949 mapping
  discrepancies; 6,06,939 completed and 1,194 found ineligible by 1 October
  (Syllad, CEO BDR Tiwari).
- **Nagaland**: "about five lakh" expected (New Indian Express, 21 September
  2026). The Additional CEO gave only shares (9.33% no mapping, 27.31%
  anomalies); against the draft of 11.99 lakh those come to about 4.4 lakh,
  below "about five lakh". Flagged, not resolved; no counts recorded from the
  shares.

## Not found

- **Bihar** (phase 1): no row. The "logical discrepancy" category did not exist
  in the Bihar SIR; Frontline (26 September 2026,
  https://frontline.thehindu.com/the-nation/telangana-special-intensive-revision-voter-deletions-sir/article71498928.ece):
  "The logical discrepancies notice did not exist in the SIR's pilot project in
  Bihar. It was, in fact, instituted by the Election Commission of India (ECI)
  during the SIR's phase II". No comparable state count of notices for Bihar
  was found.
- **Chhattisgarh, Puducherry, Lakshadweep, Mizoram, Dadra and Nagar Haveli and
  Daman and Diu**: no state count of unmapped, discrepancy or notices found.
  Chhattisgarh: only a Raipur district release (dprcg.gov.in, not read) and
  press on district figures. Mizoram: the DIPR release of the CEO's final-roll
  briefing (dipr.mizoram.gov.in) answers 403 to curl and Firecrawl; The Hindu's
  report of it (7 September 2026) gives no notice figures. Puducherry: the
  CEO's final-roll post on X was not readable.
- **Tripura**: the SIR has not reached notices. The schedule starts on 27
  October 2026 with a draft on 12 December 2026 (tripurainfo.com, 2 October).
- **Unreachable primary sites**: ceodelhi.gov.in and ceo.karnataka.gov.in reset
  the connection from this sandbox (curl and Firecrawl), so the Delhi CEO press
  notes and the Karnataka daily notes (latest 2 October 2026,
  https://ceo.karnataka.gov.in/uploads/Press%20Note%20-%2002_1790928798.pdf)
  were not read; ceouttarpradesh.nic.in likewise (see
  `data/uttarpradesh/raw/SOURCES.md`). eci.gov.in was not tried for notice
  counts; no ECI or PIB release with state-wise notice counts was found by
  search. The PIB release of 26 September 2026 (PRID 2315309) concerns
  procedure and gives no counts.
- **Read and not used**: Dainik Bhaskar (Rajasthan, before the draft, 16.46
  lakh "must submit documents", an estimate not a notice count); Naidunia and
  Jagran district figures for Indore and Bhopal; HT's Mumbai district figures;
  a Sikkim Chronicle post (via Instagram) on 92,079 cases heard by 10 August,
  not readable; an Instagram post giving 92 to 93.7 lakh notices for Andhra
  Pradesh, which matches Telangana's figures and appears to be a mix-up; the
  Pioneer e-paper's "68,700" for Chandigarh; a PTI story on Haryana (44.91 lakh
  notices, 4.35 lakh hearings pending, about 1 October 2026) whose text could
  not be read.

## Second pass

Every source URL in `notices.csv` was fetched again on 2026-10-03 (curl into a
fresh folder; Firecrawl with `maxAge: 0` for NDTV, Syllad and Deccan Herald,
which block curl), and each quote's figures and wording were checked against
the page. The Manipur PDF was downloaded again (same MD5) and paragraph 5 was
read off the page image again. All 84 rows were confirmed. One correction came
out of it: the Deccan Herald Karnataka hearings story is dated 25 September
2026 on the page, not the 26th of its metadata.

### Could not confirm

None dropped.

## Update of 2026-10-10

Six rows added from reports of 6 to 9 October 2026, each opened on 2026-10-10
and checked by a second reader. All are press.

- **Haryana**: 44,91,923 notices with 3,15,173 hearings pending on 7 October,
  after about 28,000 hearings at special camps that day (UNI, 16:50). UNI's
  morning report gave the same total and 3,43,127 pending. No count of
  hearings held is printed, so none is entered. The primary row of 1 October
  stays the chosen total.
- **Meghalaya**: hearings complete in 6,13,512 of the 6,51,735 cases and 1,510
  found ineligible on 6 October (Northeast Now, 7 October, CEO BDR Tiwari).
- **Telangana**: 92,88,187 notices, 82,11,205 heard, 74,62,851 found eligible
  and 12,969 ineligible by 8 October (Siasat, 9 October). Siasat and Oneindia
  print the cases still undecided as 18,12,237. That is a digit slip. Notices
  less the eligible and the ineligible come to 18,12,367, which Telangana
  Today prints, and they are 10,76,982 not yet heard plus 7,35,385 heard and
  not decided.

## Update of 2026-10-24

Sixteen rows were added and nine changed, each opened again with curl on
2026-10-24 and checked against the page or the PDF. All figures are
aggregates.

- **Meghalaya**: the CEO's numbered press notes on meghalaya.gov.in
  (EL.63/2026/76, 83, 87, 88 and 96, of 15 and 29 September and 1, 6 and 12
  October) carry every figure that the rows of 1, 6 and 12 October took from
  Syllad, Northeast Now and India Today NE. Those nine rows now cite the notes
  and are primary, and each note names the outlet that reported the figure
  first. Notes 83, 87 and 88 are scans, so their figures were read off the page
  images. Four rows add the hearings and the electors found ineligible on 15
  and 29 September from notes 76 and 83.
- **Delhi**: five counts of notices decided, from 10.28 lakh on 6 October to
  29.5 lakh on 23 October (The Indian Express and PTI). The sources say
  "disposed of", "verified", "resolved" and "parked for the final roll". Since
  30 September an ERO can decide a notice without a hearing, so these rows
  count decisions with or without one. The CEO's office has not said how many
  of the decided cases were rejected.
- **Telangana**: hearings and electors found ineligible on 12, 13 and 18
  October (Deccan Chronicle, Telangana Today, The Hans India). Ineligible rose
  from 12,969 on 8 October to 30,407 on 18 October. The reports give the
  notice total three ways, 92,88,180 (Siasat, 30 September), 92,88,187 (8 to
  13 October) and 92,88,188 (18 and 19 October). No document of the Chief
  Electoral Officer giving the total was found, and no total row was added.
- **Andhra Pradesh**: hearings in 44.27 lakh of 44.28 lakh notices by 29
  September (Deccan Chronicle).

## Update of 2026-10-28

- **Delhi**: a sixth count of notices decided, 31.2 lakh of 33.1 lakh by 26
  October (The Times of India, Alok K N Mishra, 28 October 2026), read in full
  with Firecrawl. The report says "disposed of and parked for inclusion in the
  final electoral rolls". The same caveat as the five counts above applies, and
  the report gives no count of cases rejected.

## Update of 2026-10-30

Four rows were added, each read in full with curl on 2026-10-30. All figures
are aggregates.

- **Telangana**: 92,88,188 notices generated and 92,81,189 delivered, hearings
  concluded for 92,08,443, and 50,690 electors found ineligible, as of 29
  October (Telangana Today, 30 October 2026, 00:24 IST). The News Minute of the
  same morning gives the same figures, attributing the notice counts to the
  Chief Electoral Officer's office and the 50,690 found ineligible to the
  Commission. No total row was added at 92,88,188. It is one
  more than the 92,88,187 row of 8 October, and adding it would move the
  national total by one, which the reading page quotes. The same reports give
  2,59,22,684 electors cleared for the final roll, which counts electors never
  sent a notice, so it is not a row. The Commission moved the end of the notice
  phase from 5 to 26 November and the final roll from 9 to 30 November 2026.
- **Andhra Pradesh**: hearings concluded for 44,28,858 notices and 1,73,662
  electors found ineligible (Telangana Today, IANS, 30 October 2026, 12:15
  IST). The report gives no date and no source for these figures, so the rows
  carry the report's date. The hearings exceed the 44,28,444 notices ETV
  Bharat reported on 24 September by 414, and the 42,55,630 cleared and
  1,73,662 ineligible in the same sentence add to 434 more than the hearings.
  The report explains neither gap. Notices are now decided by 20 November and
  the final roll is due on 30 November 2026.

## Update of 2026-11-07

One row was added, read in full with curl on 2026-11-07. The figure is an
aggregate.

- **Delhi**: 32,35,212 of 33.1 lakh notices parked for the final roll as of 4
  November, from the office of the Delhi Chief Electoral Officer (PTI in the
  Daily Excelsior, dated New Delhi, 6 November 2026). The same caveat as the
  earlier Delhi counts applies, and the report gives no count of cases
  rejected. "Parked for the final roll" counts the electors cleared for it,
  so a notice decided against an elector is left out and, as a count of
  notices decided, the figure is a floor. The Times of India row of 26 October
  used the same word. It supersedes the 32 lakh of 30 October.

## Update of 2026-11-08

One row was added, read in full with curl on 2026-11-08 and read again
independently the same day. The figure is an aggregate.

- **Telangana**: 54,418 electors found ineligible after a notice, from data
  released by the Chief Electoral Officer, C. Sudarshan Reddy, on Friday 6
  November (Siasat, News Desk, 7 November 2026, 17:49 IST, modified 19:42
  IST). It is the same count as the earlier `deleted_after_notice` rows for
  Telangana, electors found ineligible for inclusion in the final roll, and
  it supersedes the 50,690 of 29 October. The report gives 92.8 lakh notices,
  nearly 91 lakh cleared and about 1.3 lakh pending, all rounded, so no
  notices or hearings row was added from it.

## Update of 2026-11-10

No row was added. One report was read in full with curl on 2026-11-10 and
read again independently the same day.

- **Maharashtra**: 97.16 per cent of the 12.22 million electors flagged after
  enumeration had completed verification, 97.94 per cent of the 6.25 million
  in the logical discrepancy list and 96.35 per cent of the 5.98 million
  unmapped (5.97 million earlier in the same report), from the Election
  Commission (Hindustan Times, Surendra P. Gangan, 4 November 2026, 1:31 pm
  IST). The report gives shares only, with no count and no date for them, so
  no count is recorded from the shares, as for Nagaland. Applied to the
  1,22,24,007 notices in the Chief Electoral Officer's release of 4 September
  the total share would come to about 1,18,77,000, and the two lists' shares
  to 1,18,77,178 together, 333 more. The Wire of 5 November repeats the
  figures from the Hindustan Times. The report's deadline of 25 November for
  claims and documents is the date by which notices and claims are to be
  decided under the schedule of 29 October in process.json, and no new
  schedule step was added for it.

## Update of 2026-11-16

Two rows were added, read in full with curl on 2026-11-16 and read again
independently the same day. The figures are aggregates.

- **Telangana**: hearings completed for 92,78,967 electors and 54,863 found
  ineligible after a notice, as of Saturday 14 November (Telangana Today,
  Yuvraj Akula, 15 November 2026, 16:50 IST). The report attributes the 54,863
  to the Commission and names no source for the hearings. It splits the 54,863
  into 21,514 who did not submit documents for a logical discrepancy and 33,349
  who could not be linked to the 2002 roll. They supersede the 92,08,443
  hearings of 29 October and the 54,418 found ineligible on 6 November. The
  same report gives 92,88,188 notices generated, 92,87,963 served and 9,221
  hearings lapsed, and no total row was added at 92,88,188, for the reason
  given under the update of 2026-10-30. Its 91,72,454 electors marked for
  inclusion after a notice and the 54,863 found ineligible come to 92,27,317,
  so 51,650 heard cases were not yet decided. Its count of 2,63,18,514 electors
  in the state includes electors never sent a notice, so it is not a row.

## Update of 2026-11-19

One row was added, read in full with Firecrawl on 2026-11-19 because the page
refuses curl, and read again independently the same day. One more report was
read in full with curl the same day, and again independently, and no row was
taken from it. The figures are aggregates.

- **Delhi**: more than 32.8 lakh of over 33 lakh notices addressed, from
  figures available with the Election Commission (NDTV, 18 November 2026,
  23:39 IST). The report gives no date for the figure, so the row carries the
  report's date. The word in the source is "addressed", and the same caveat
  as the earlier Delhi counts applies. It supersedes the 32,35,212 of 4
  November. The same report gives the forms received by the office of the
  Chief Electoral Officer in its daily bulletin of 17 November, which are not
  notices and are not rows here.
- **Maharashtra**: 18,248 notices pending in 84 of the 288 Assembly
  constituencies till Tuesday 17 November, 7,712 of them in Pune district,
  from the pending-notice data on district election office websites, and
  99.41 per cent of the 1.2 crore electors served notices cleared (The Times
  of India, Nisha Nambiar, 19 November 2026, 00:55 IST). No row was added. The
  file has no category for pending notices, the count covers 84
  constituencies only, and the share gives no count.

## Update of 2026-11-20

Two rows were added, read in full with curl on 2026-11-20 and read again
independently the same day. The figures are aggregates.

- **Jharkhand**: 45,49,961 logical discrepancy cases and 14,03,981 no-mapping
  cases as of 19 November, from official figures (Amar Ujala, Ashutosh Pratap
  Singh, 20 November 2026, 13:05 IST), with the same counts in Dainik Jagran
  (Neeraj Ambastha, 19 November 2026, 18:09 IST) from the office of the Chief
  Electoral Officer. 41,03,251 discrepancy cases (90.18 per cent) and 10,42,976
  no-mapping cases (74.29 per cent) had been disposed of, and 4,46,710 and
  3,61,005 were pending. They supersede the pair of 4 November, when 14,88,802
  and 7,95,415 were pending. The no-mapping count is 52 fewer than the
  14,04,033 of 4 November and neither paper says why. No hearings row was
  added, because neither paper gives a total of cases disposed and this file
  does not add the two. A third category, called other, with 1,61,65,853 cases
  and 76,676 pending, is not a row, because neither paper says what it holds.
  Amar Ujala's headline gives 41 lakh disposed and 8 lakh pending, and the
  41 lakh is the discrepancy category alone.

## Update of 2026-11-22

One row was added, read in full with curl on 2026-11-22 and read again
independently the same day. The figure is an aggregate.

- **Jharkhand**: 16,919 cases marked ineligible for inclusion in the final
  roll in the two notice categories, 9,153 logical discrepancy and 7,766 no
  mapping, from the latest data of the office of the Chief Electoral Officer
  (The Times of India, Saptarshi Banerjee, 21 November 2026, 21:59 IST), with
  disposal figures as of 21 November. It is the first count of electors found
  ineligible after notice for Jharkhand, and an interim one. The paper's total
  is 18,425, and it also holds 1,506 cases in a category called other. Those
  are left out of the row, because `deleted_after_notice` counts electors found
  ineligible after the notice process, and the other category, with
  1,61,65,853 cases on 19 November, is far larger than the 63,24,116 notices of
  August. The paper says the two notice categories make up nearly 92 per cent
  of the cases marked ineligible, and 16,919 is 91.83 per cent of 18,425. The
  first reading carried the 18,425, and the second reading changed the row to
  the two notice categories. The same data give 2,13,65,467 of 2,21,19,847
  cases disposed of and 7,54,380 pending (3,71,970 logical discrepancy,
  3,11,757 no mapping and 70,653 other). No hearings row was added, because
  the disposed count includes the other category and the report gives no total
  for each category. The category totals of 19 November add to 2,21,19,795, 52
  fewer than this report's total, and with the no-mapping count of 4 November
  (14,04,033) they add to it exactly.

## Update of 2026-11-24

Two rows were added from one primary source, read on 2026-11-24 from the
images posted with it. The figures are aggregates.

- **Delhi**: 32,95,950 of 33,14,032 electors issued notices for no mapping or
  logical discrepancies parked for inclusion in the final roll as on 23
  November, from the press note of the office of the Delhi Chief Electoral
  Officer dated 23 November 2026, posted on the office's account on X. It is
  the first primary count of notices decided for Delhi in this file, and
  exact. The same caveat as the earlier Delhi counts applies, and the note
  gives no count of notices decided against electors. It supersedes the more
  than 32.8 lakh of 18 November. The 33,14,032 is a second row, as a primary
  total of notices issued. It is 1,113 more than the 33,12,919 that Hindustan
  Times reported on 21 September with the two lists, and the build keeps that
  total for Delhi, because its two lists add to it. Hindustan Times gave the
  same exact counts on 24 November, PTI in the Deccan Chronicle gave them in
  lakh on 23 November, and The Times of India gave them rounded on 24
  November.

## Update of 2026-11-25

One row was added, read in full with curl on 2026-11-25. The figure is an
aggregate.

- **Telangana**: 57,819 electors marked ineligible in the two notice
  categories, 35,934 unmapped and 21,885 with logical discrepancies (The Times
  of India, U Sudhakar Reddy, 25 November 2026, 00:17 IST), from the office of
  the Chief Electoral Officer and district reports. The paper puts its notice
  figures as of 20 November and gives no separate date for the ineligible
  counts, and the row carries 20 November. The same report gives 58,772 marked
  ineligible of the 2,64,87,213 electors on the draft, 953 more than the two
  categories, and does not say what the 953 are. They are left out of the row,
  as Jharkhand's other category was on 2026-11-22. It is an interim count and
  supersedes the 54,863 of 14 November. The report's 92.8 lakh notices and
  92 lakh cleared are rounded, so no hearings row was added. Its 2,63,96,341
  electors marked for inclusion include electors never sent a notice, so they
  are not a row, and its 32,100 pending cases have no category here.

## Update of 2026-12-02

Five rows were added, each read in full with curl on 2026-12-02 and read
again independently the same day. The figures are aggregates.

- **Jharkhand**: the data bulletin of the Chief Electoral Officer's office of
  1 December (The Times of India, Saptarshi Banerjee, 1 December 2026, 7:44 pm
  IST) gives 14,03,972 no-mapping cases with 28,930 found ineligible, and
  45,50,022 logical discrepancy cases with 36,131 found ineligible. The two
  lists are rows, and so are the 65,061 found ineligible in the two, which the
  paper itself gives. It supersedes the 16,919 of 21 November. The two lists
  add to 59,53,994, which the paper also gives. That sum is not a row as a
  total of notices, because the total of 63,24,116 of 6 August also counted
  3,65,684 demographically similar entries, and a total on the narrower basis
  would lower the state's figure. The bulletin's
  third category, called other, with 1,61,47,548 cases and 3,057 found
  ineligible, is left out as before. No hearings row was added, because the
  disposed count of 2,17,29,666 marked for inclusion and 68,118 found
  ineligible covers all three categories.
- **Telangana**: 92,87,635 hearings completed and 58,440 found ineligible
  (Telangana Today, Yuvraj Akula, 1 December 2026, 18:33 IST). The report
  names no source for the notice figures. They supersede the 92,78,967 of
  14 November and the 57,819 of 20 November. The report's 92,88,185 notices
  served is not a row, because the state's total is the count of notices
  generated, 92,88,187 and later 92,88,188, and a served count would lower it.
  The report does not say whether the 58,440 covers only electors sent a
  notice. It is given beside the 92,26,520 electors sent a notice and marked
  for inclusion, and the two together stay within the hearings completed.

## Update of 2026-12-03

Two rows were added from two primary sources, read on 2026-12-03 from the
images posted with them at full size, and read again independently the same
day. The figures are aggregates.

- **Delhi**: 33,04,991 of 33,14,032 electors issued notices for no mapping or
  logical discrepancies parked for inclusion in the final roll as on 30
  November, and 33,05,466 as on 2 December, from the press notes of the
  office of the Delhi Chief Electoral Officer of those dates, posted on the
  office's account on X. Both are exact, and the second leaves 8,566. The same
  caveat as the earlier Delhi counts applies, and neither note gives a count
  of notices decided against electors. The 30 November count supersedes the
  33,00,164 of 26 November and is superseded by the 2 December count.
  The note of 30 November gives 38,457 Form 7 applications disposed of and
  the note of 2 December gives 83,581, beside 88,509 received till 25
  November, a rise the notes do not explain.

## Update of 2026-12-07

One row was added from a press report, read on 2026-12-07 and checked
against a second report and the office's post on X. The figure is an
aggregate.

- **Jharkhand**: 57,28,171 notices disposed of and digitised as on 3
  December, from the Chief Electoral Officer, K. Ravi Kumar, at a review
  meeting (The Times of India, Ranchi, 3 December 2026, 9:02 pm IST, free to
  read). The New Indian Express (4 December 2026, with inputs from PTI)
  gives the same 59,53,994 notices and 57,28,171 processed and digitised.
  The CEO gives 59,53,994 notices in the no mapping, logical discrepancy
  and other categories, but the number equals the two notice categories of
  the bulletin of 1 December exactly (14,03,972 and 45,50,022), so the row
  is read as those two. The 59,53,994 is not added as a total of notices,
  for the reason given on 1 December. The figures do not add up. 59,53,994
  less 57,28,171 is 2,25,823, and the CEO gives 2,25,623 pending, 200
  fewer. The office's post on X (@ceojharkhand, 3 December 2026, 12:14
  UTC) gives 59.53 lakh, 57.27 lakh and 2.25 lakh, which settles neither
  figure. The row carries the disposed count as both papers print it. The
  pages set it against the 63,24,116 notices of 6 August, which also
  counted 3,65,684 demographically similar entries, so they show 90.6
  heard for every 100 sent where the CEO's own figures give 96.2. Read
  that way the count is a floor.
