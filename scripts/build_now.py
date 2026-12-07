#!/usr/bin/env python3
"""The "What to do now" page of each state: which states have one, and the
small data file those pages read.

    python3 scripts/build_now.py           # write data/india/now.json
    python3 scripts/build_now.py --check   # fail if it is stale

A state's page (site/pages/<place>/now/, written by scripts/make_now_pages.py)
works out the stage of its revision in the browser, from process.json and
states.json, with the same code as the claims box on the state's overview
(SIR.owin in assets/sir.js), so it changes with the date and needs no
rebuild. What it also needs is gathered here into one file, so a phone
fetches one small file in place of the five large ones it comes from:

  * cite: every document a step on the page rests on, by a short key that
    assets/now.js names. Each key points into a file the site already
    publishes or holds (the help page's remedies, the forms and timeline of
    process.json, the disputes, states.json), and this script fails if one
    no longer resolves, so a step cannot lose its source quietly;
  * pages: for each state, its page and overview, its Chief Electoral
    Officer's official site and account where the repository cites them,
    how many organisations the help page lists for it, its court matters by
    court on the disputes page, its notice figures (notices.json) and, for
    Delhi, the Supreme Court hearing of 28 October 2026 and The Hindu's count
    of the names left off, and, for West Bengal, the Supreme Court's orders
    on the appellate tribunals.

A new state is a row in PAGES, an entry in site/places.json, and a run of
make_now_pages.py, this script, build_site.py and the translations.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'india', 'now.json')
MONTHS = 'January February March April May June July August September October November December'.split()
# the day the Commission's letter of 17 November 2026 (c_asdd_dates) set for
# deciding the forms of electors marked absent, shifted, dead or duplicate;
# build() checks the step says it
ASDD_DECIDED = '2026-12-10'

# One row per state with a page. "place" is the state's id in places.json;
# "ceo" holds only official addresses the repository already cites (CLAUDE.md,
# "Final-roll day", and the sources in data/india/states.csv): Jharkhand has
# none. "bench" names the source in CITE, a disputes item, whose remarks the page states, and
# "split" asks for The Hindu's count from the state's note in states.json.
PAGES = [
    {'state': 'Delhi', 'place': 'dl', 'path': 'delhi/now/', 'asdd': 'c_asdd_again', 'asdd_dates': 'c_asdd_dates',
     'asdd_local': 'c_dl_asdd',
     # the Commission's order of 30 November 2026 moved Delhi's dates for
     # these forms; "until" and "decided" are the dates the order set, and
     # "by" the outlets the step names as reporting it
     'asdd_moved': {'cite': 'c_dl_asdd_moved', 'until': '2026-12-07', 'decided': '2026-12-15',
                    'by': 'The Tribune and The Indian Express'},
     'ceo': [['site', 'https://ceodelhi.gov.in/'], ['x', 'https://x.com/CeodelhiOffice']],
     'bench': 'c_bench', 'split': True, 'form7': ['c_dl_form7', 'c_dl_form7_verify']},
    {'state': 'Maharashtra', 'place': 'mh', 'path': 'maharashtra/now/', 'asdd': 'c_asdd_again', 'asdd_dates': 'c_asdd_dates',
     # the Commission's letter of 2 December 2026, as the Chief Electoral
     # Officer's press note of 3 December gives it, moved the last day for
     # these forms to 5 December and left 10 December for deciding them
     'asdd_moved': {'cite': 'c_mh_asdd_moved', 'until': '2026-12-05', 'decided': '2026-12-10',
                    'by': 'the Chief Electoral Officer'},
     'ceo': [['site', 'https://ceoelection.maharashtra.gov.in/']]},
    {'state': 'Jharkhand', 'place': 'jh', 'path': 'jharkhand/now/', 'ceo': [], 'asdd': 'c_asdd_again', 'asdd_dates': 'c_asdd_dates',
     # the Commission's letter of 1 December 2026, read on its website:
     # forms until 5 December, 10 December for deciding them kept. "by" is
     # None because the step rests on the letter and names no outlet for it
     'asdd_moved': {'cite': 'c_jh_asdd_moved', 'until': '2026-12-05', 'decided': '2026-12-10', 'by': None}},
    {'state': 'Andhra Pradesh', 'place': 'ap', 'path': 'andhrapradesh/now/', 'asdd': 'c_asdd_again', 'asdd_dates': 'c_asdd_dates',
     # the Commission's letter of 1 December 2026, read on its website
     'asdd_moved': {'cite': 'c_ap_asdd_moved', 'until': '2026-12-05', 'decided': '2026-12-10', 'by': None},
     'ceo': [['x', 'https://x.com/CEOAndhra']]},
    {'state': 'Telangana', 'place': 'hyd', 'path': 'hyderabad/telangana/now/', 'asdd': 'c_asdd_again', 'asdd_dates': 'c_asdd_dates',
     # the Commission's letter of 1 December 2026 moved the last day for
     # these forms to 5 December and left 10 December for deciding them
     'asdd_moved': {'cite': 'c_tg_asdd_moved', 'until': '2026-12-05', 'decided': '2026-12-10',
                    'by': 'The Times of India and Telangana Today'},
     'ceo': [['x', 'https://x.com/CEO_Telangana']]},
    {'state': 'Haryana', 'place': 'hr', 'path': 'haryana/now/', 'asdd': 'c_asdd_again', 'asdd_dates': 'c_asdd_dates',
     # the Commission's letter of 1 December 2026, read on its website:
     # forms until 7 December and decided by 15 December
     'asdd_moved': {'cite': 'c_hr_asdd_moved', 'until': '2026-12-07', 'decided': '2026-12-15', 'by': None},
     'ceo': [['site', 'https://ceoharyana.gov.in/']]},
    {'state': 'Nagaland', 'place': 'nl', 'path': 'nagaland/now/', 'asdd': 'c_asdd_again', 'asdd_dates': 'c_asdd_dates',
     # the Commission's order of 4 December 2026, as Eastern Mirror gives it:
     # forms until 7 December and decided by 15 December. The order itself
     # was not found on the Commission's website
     'asdd_moved': {'cite': 'c_nl_asdd_moved', 'until': '2026-12-07', 'decided': '2026-12-15',
                    'by': 'Eastern Mirror'},
     'ceo': [['site', 'https://ceo.nagaland.gov.in/']]},
    # The states and union territories whose revision is over, and Tripura,
    # whose draft is still to come. A Chief Electoral Officer's address is
    # given only where states.json, process.json or the state's SOURCES.md
    # names it as that office's own site or account. The SOURCES.md of
    # Punjab, Tripura and the Andaman and Nicobar Islands each name two hosts
    # for the site and neither was reached, so neither is given, and the
    # Andaman account the repository cites is the Administration's. The
    # Dadra and Nagar Haveli and Daman and Diu SOURCES.md names
    # ceodaman.nic.in without saying whose site it is. Assam, Himachal
    # Pradesh, Jammu and Kashmir and Ladakh have no schedule of the revision
    # in process.json and so no page.
    {'state': 'Bihar', 'place': 'bihar', 'path': 'bihar/now/',
     'ceo': [['site', 'https://ceoelection.bihar.gov.in/']]},
    {'state': 'Uttar Pradesh', 'place': 'up', 'path': 'uttarpradesh/now/',
     'ceo': [['site', 'https://ceouttarpradesh.nic.in/']]},
    {'state': 'Tamil Nadu', 'place': 'tn', 'path': 'tamilnadu/now/',
     'ceo': [['site', 'https://www.elections.tn.gov.in/']]},
    {'state': 'Gujarat', 'place': 'gj', 'path': 'gujarat/now/',
     'ceo': [['site', 'https://ceo.gujarat.gov.in/']]},
    # "tribunal": the Supreme Court's orders on the appellate tribunals that
    # hear appeals against the judicial officers' orders (the disputes page)
    {'state': 'West Bengal', 'place': 'wb', 'path': 'westbengal/now/',
     'ceo': [['site', 'https://ceowestbengal.wb.gov.in/']], 'tribunal': True},
    {'state': 'Madhya Pradesh', 'place': 'mp', 'path': 'madhyapradesh/now/',
     'ceo': [['site', 'https://ceoelection.mp.gov.in/']]},
    {'state': 'Rajasthan', 'place': 'rj', 'path': 'rajasthan/now/',
     'ceo': [['site', 'https://election.rajasthan.gov.in/']]},
    {'state': 'Chhattisgarh', 'place': 'cg', 'path': 'chhattisgarh/now/',
     'ceo': [['site', 'https://ceochhattisgarh.nic.in/']]},
    {'state': 'Kerala', 'place': 'kl', 'path': 'kerala/now/',
     'ceo': [['site', 'https://www.ceo.kerala.gov.in/']]},
    {'state': 'Puducherry', 'place': 'py', 'path': 'puducherry/now/',
     'ceo': [['site', 'https://ceopuducherry.py.gov.in/'], ['x', 'https://x.com/ceopuducherry']]},
    {'state': 'Goa', 'place': 'ga', 'path': 'goa/now/',
     'ceo': [['site', 'https://ceogoa.nic.in/']], 'form8': 'c_goa_form8'},
    {'state': 'Andaman and Nicobar Islands', 'place': 'an', 'path': 'andaman/now/', 'ceo': []},
    {'state': 'Lakshadweep', 'place': 'ld', 'path': 'lakshadweep/now/',
     'ceo': [['site', 'https://ceolakshadweep.gov.in/']]},
    {'state': 'Karnataka', 'place': 'ka', 'path': 'karnataka/now/',
     'ceo': [['site', 'https://ceo.karnataka.gov.in/']]},
    {'state': 'Punjab', 'place': 'pb', 'path': 'punjab/now/', 'ceo': []},
    {'state': 'Odisha', 'place': 'od', 'path': 'odisha/now/',
     'ceo': [['site', 'https://ceoodisha.nic.in/'], ['x', 'https://x.com/OdishaCeo']]},
    {'state': 'Uttarakhand', 'place': 'uk', 'path': 'uttarakhand/now/',
     'ceo': [['site', 'https://ceo.uk.gov.in/']]},
    {'state': 'Meghalaya', 'place': 'ml', 'path': 'meghalaya/now/',
     'ceo': [['site', 'https://ceomeghalaya.nic.in/']]},
    {'state': 'Arunachal Pradesh', 'place': 'ar', 'path': 'arunachal/now/',
     'ceo': [['site', 'https://ceoarunachal.nic.in/']]},
    {'state': 'Manipur', 'place': 'mn', 'path': 'manipur/now/',
     'ceo': [['site', 'https://ceomanipur.nic.in/']]},
    {'state': 'Dadra and Nagar Haveli and Daman and Diu', 'place': 'dd', 'path': 'dnhdd/now/', 'ceo': []},
    {'state': 'Chandigarh', 'place': 'ch', 'path': 'chandigarh/now/',
     'ceo': [['site', 'https://ceochandigarh.gov.in/'], ['x', 'https://x.com/ceochandigarh']]},
    {'state': 'Mizoram', 'place': 'mz', 'path': 'mizoram/now/',
     'ceo': [['site', 'https://ceo.mizoram.gov.in/']]},
    {'state': 'Sikkim', 'place': 'sk', 'path': 'sikkim/now/',
     'ceo': [['site', 'https://ceo.sikkim.gov.in/']]},
    {'state': 'Tripura', 'place': 'tr', 'path': 'tripura/now/', 'ceo': []},
]

# Every source a step cites. ('help', remedy id, [doc prefixes]) takes those
# documents from the help page's remedy (data/india/help.json, from
# raw/help_research/remedies.json); ('forms' or 'timeline', date, title) one
# entry of process.json; ('disputes', id) one item of the disputes page.
CITE = {
    'c_lists': ('timeline', '2025-12-10', 'Lists before the draft'),
    'c_listed_daily': ('forms', '2025-06-24', 'How objections were to be handled'),
    'c_form6_late': ('forms', '2025-06-24', 'Form 6 for those whose forms did not come back'),
    'c_decl_II': ('forms', '2025-10-27', 'A new declaration for Phase II'),
    'c_decl_III': ('forms', '2026-05-14', 'Phase III keeps the declaration'),
    'c_notices_III': ('timeline', '2026-05-14', 'The rest of the country'),
    'c_docs_home': ('timeline', '2026-09-26', 'Documents at the door, and a drive for those left off'),
    'c_h_form6_sir': ('help', 'form6', ['ECI SIR guidelines with Order No. 23/2025-ERS (Vol.II) of 24.06.2025, para 4(c)']),
    'c_h_get_form6': ('help', 'form6', ['Form 6, Application Form for New Voters (ECI)',
                                      'CEO Karnataka, Press Note on the SIR-2026 draft roll, 24.08.2026, para 6(b)']),
    'c_h_anytime': ('help', 'form6', ['ECI Press Note ECI/PN/120/2026, 26.09.2026',
                                    'ECI press release on Bihar final roll, PIB, 30.09.2025',
                                    'Representation of the People Act, 1950, section 23(3)']),
    'c_h_reapply': ('help', 'form6', ['ECI, Manual on Electoral Rolls, Document 10, Edition 2, March 2023',
                                    'Representation of the People Act, 1950, section 23(1)']),
    'c_h_drive': ('help', 'helpline_drive', ['ECI letter No. 23/2025/ERS(Vol-II), 01.10.2026, para 4(i)-(ii)']),
    'c_h_drive_form6': ('help', 'form6', ['ECI letter No. 23/2025/ERS(Vol-II), 01.10.2026']),
    'c_h_form7': ('help', 'form7', ['Form 7 (ECI)', 'ECI SIR Order No. 23/2025-ERS (Vol.II) of 24.06.2025, para 14',
                                  'ECI SIR guidelines, para 5']),
    'c_h_hearing': ('help', 'form7', ['Registration of Electors Rules, 1960, rule 19(1)(b)(ii)',
                                    'Registration of Electors Rules, 1960, rule 20(2)']),
    'c_h_appeal': ('help', 'appeal', ['Representation of the People Act, 1950, section 24',
                                    'CEO Goa, Press Note on the final roll of the SIR, 21.02.2026',
                                    'Registration of Electors Rules, 1960, rule 27(1)(a)-(b)']),
    'c_h_appeal_order': ('help', 'appeal', ['ECI SIR Order No. 23/2025-ERS (Vol.II) of 24.06.2025, para 14']),
    'c_h_helpline': ('help', 'helpline_drive', ['ECI press release, PIB, 29.10.2025']),
    'c_h_legal': ('help', 'legal_aid', ['Legal Services Authorities Act, 1987, section 12', 'NALSA, Legal Aid page (section 12', 'NALSA home page']),
    'c_bench': ('disputes', 'court-54'),
    # the Commission's letter of 3 November 2026 on Form 6 from electors who
    # were on an earlier roll, and section 31 of the 1950 Act
    'c_form6_clar': ('timeline', '2026-11-03', 'Form 6 for electors who were on the roll before'),
    # the Commission's letter of 6 November 2026 to seven states: one more
    # chance for electors left off the draft as absent, shifted, dead or
    # duplicate, on the enumeration form
    'c_asdd_again': ('timeline', '2026-11-06', 'One more chance for electors marked absent, shifted, dead or duplicate'),
    # the Commission's letter of 17 November 2026 to the same seven states:
    # the forms handed out and collected 18 to 30 November and decided by
    # 10 December, and the final rolls of the six states moved to 22 December
    'c_asdd_dates': ('timeline', '2026-11-17', 'Dates for the forms of electors marked absent, shifted, dead or duplicate, and final rolls on 22 December'),
    # Delhi: the Chief Electoral Officer's press note of 17 November 2026 on
    # the drive, with Annexures B and C
    'c_dl_asdd': ('timeline', '2026-11-17', "Delhi's drive for electors marked absent, shifted, dead or duplicate"),
    # Delhi: the Commission's order of 30 November 2026, on the Chief
    # Electoral Officer's request of 27 November, moving the last day for
    # handing out and collecting those forms to 7 December and the day for
    # deciding them to 15 December
    'c_dl_asdd_moved': ('timeline', '2026-11-30', "Delhi's forms for electors marked absent, shifted, dead or duplicate taken until 7 December"),
    # Telangana: the Commission's letter of 1 December 2026, on the Chief
    # Electoral Officer's request of 30 November, moving the last day for
    # handing out and collecting those forms to 5 December and leaving 10
    # December for deciding them
    'c_tg_asdd_moved': ('timeline', '2026-12-01', "Telangana's forms for electors marked absent, shifted, dead or duplicate taken until 5 December"),
    # Andhra Pradesh, Haryana and Jharkhand: the Commission's letters of 1
    # December 2026, each on the Chief Electoral Officer's request of 30
    # November, read on the Commission's website. Haryana's moved the day
    # for deciding the forms to 15 December, the other two kept 10 December
    'c_ap_asdd_moved': ('timeline', '2026-12-01', "Andhra Pradesh's forms for electors marked absent, shifted, dead or duplicate taken until 5 December"),
    'c_hr_asdd_moved': ('timeline', '2026-12-01', "Haryana's forms for electors marked absent, shifted, dead or duplicate taken until 7 December"),
    'c_jh_asdd_moved': ('timeline', '2026-12-01', "Jharkhand's forms for electors marked absent, shifted, dead or duplicate taken until 5 December"),
    # Maharashtra: the Commission's letter of 2 December 2026, as the Chief
    # Electoral Officer's press note of 3 December gives it
    'c_mh_asdd_moved': ('timeline', '2026-12-02', "Maharashtra's forms for electors marked absent, shifted, dead or duplicate taken until 5 December"),
    # Nagaland: the Commission's order of 4 December 2026, on the Chief
    # Electoral Officer's request, as Eastern Mirror reported it
    'c_nl_asdd_moved': ('timeline', '2026-12-04', "Nagaland's forms for electors marked absent, shifted, dead or duplicate taken until 7 December"),
    # the special summary revision of 15 October 2026 in 17 states and union
    # territories, and the forms of the 1960 Rules used outside the revision
    'c_ssr': ('timeline', '2026-10-15', 'A summary revision where the revision is over'),
    'c_h_rules': ('help', 'form6', ['ECI Press Note ECI/PN/120/2026, 26.09.2026, decision iii',
                                  'Form 6, Application Form for New Voters (ECI)',
                                  'CEO Karnataka, Press Note on the SIR-2026 draft roll, 24.08.2026, para 6(b)']),
    # West Bengal: appeals against the judicial officers' orders go to tribunals
    'c_wb_tribunal': ('disputes', 'court-18'),
    'c_wb_pending': ('disputes', 'court-20'),
    # Goa: the Bombay High Court at Goa's judgment of 5 November 2026 in one
    # family's petition, that Form 8 for a move within the constituency is to
    # be decided while a revision is under way (paras 27, 29, 44 and 45)
    'c_goa_form8': ('disputes', 'court-63'),
    # Delhi: the Commission's directive of 9 October on false Form 7
    # complaints, as The Hindu quotes it, and the North East Delhi District
    # Election Officer on verifying every Form 7 in Mustafabad
    'c_dl_form7': ('disputes', 'form7-60'),
    'c_dl_form7_verify': ('disputes', 'form7-58'),
}


def J(*p):
    with open(os.path.join(ROOT, 'data', *p), encoding='utf-8') as fh:
        return json.load(fh)


def long_to_iso(s):
    d, m, y = s.split()
    return '%s-%02d-%02d' % (y, MONTHS.index(m) + 1, int(d))


def resolve(key, spec, H, P, D):
    """The documents one key cites: [{name, url, quote?}], and its date."""
    kind = spec[0]
    if kind == 'help':
        rem = next((r for r in H['remedies'] if r['id'] == spec[1]), None)
        if rem is None:
            raise SystemExit('FAIL - %s: the help page has no remedy %r' % (key, spec[1]))
        items, date = [], None
        for pre in spec[2]:
            # a whole name matches only itself; a prefix ends where a name goes on
            got = [s for s in rem['sources'] if s['doc'] == pre] or [s for s in rem['sources'] if s['doc'].startswith(pre)]
            if not got:
                raise SystemExit('FAIL - %s: the help page\'s remedy %r cites no document starting %r' % (key, spec[1], pre))
            for s in got:
                it = {'name': s['doc'], 'url': s['url'], 'date': s.get('date')}
                if s.get('quote'):
                    it['quote'] = s['quote']
                if s.get('status') == 'press':
                    it['press'] = True
                items.append(it)
                date = date or s.get('date')
        return {'items': items, 'date': date}
    if kind in ('forms', 'timeline'):
        e = [x for x in P[kind] if x['date'] == spec[1] and x['title'] == spec[2]]
        if len(e) != 1:
            raise SystemExit('FAIL - %s: process.json %s has %d entries of %s titled %r' % (key, kind, len(e), spec[1], spec[2]))
        return {'items': [{'name': s['name'], 'url': s['url']} for s in e[0]['src']], 'date': spec[1]}
    if kind == 'disputes':
        e = [it for sec in D['sections'] for it in sec['items'] if it['id'] == spec[1]]
        if len(e) != 1:
            raise SystemExit('FAIL - %s: the disputes page has %d items %r' % (key, len(e), spec[1]))
        it = e[0]
        items = [{'name': it['outlet'] + ', ' + it['headline'], 'url': it['url']}]
        if it.get('second_url'):
            items.append({'name': 'Bar and Bench' if 'barandbench' in it['second_url'] else it['second_url'], 'url': it['second_url']})
        return {'items': items, 'date': it['date'], 'disputes': 'india/disputes/#d-' + it['id']}
    raise SystemExit('FAIL - %s: unknown kind %r' % (key, kind))


def latest(series, cat):
    rows = [x for x in series if x['category'] == cat]
    if not rows:
        return None
    x = max(rows, key=lambda r: r['date'])
    return {'n': x['count'], 'date': x['date'], 'kind': x['kind'], 'url': x['source_url'], 'rounded': bool(x.get('rounded'))}


def split_of(note):
    """The Hindu's count of Delhi's names left off, from the state's note."""
    m = re.search(r"The Hindu's count of the Chief Electoral Officer's booth-wise lists of names left off, published on "
                  r"(\d{1,2} [A-Z][a-z]+ \d{4}), puts (\d+\.\d+) lakh of them as permanently shifted and (\d+\.\d+) lakh as untraceable or absent", note)
    if not m:
        raise SystemExit('FAIL - the Delhi note in states.json no longer gives The Hindu\'s count in the words this script reads')
    return {'date': long_to_iso(m.group(1)), 'shifted': m.group(2), 'absent': m.group(3)}


def places():
    with open(os.path.join(ROOT, 'site', 'places.json'), encoding='utf-8') as fh:
        return {p['id']: p for p in json.load(fh)['places']}


def build():
    H, P, D, S, N = J('india', 'help.json'), J('india', 'process.json'), J('india', 'disputes.json'), J('india', 'states.json'), J('india', 'notices.json')
    PL = places()
    sched = {s['state']: s for s in P['schedules']}
    srow = {r['state']: r for r in S['states']}
    nrow = {r['state']: r for r in N['states']}
    cite = {k: resolve(k, v, H, P, D) for k, v in sorted(CITE.items())}
    pages = {}
    for row in PAGES:
        name = row['state']
        if name not in sched:
            raise SystemExit('FAIL - %s has a "What to do now" page and no schedule in process.json' % name)
        pl = PL.get(row['place'])
        if pl is None or not pl.get('pages'):
            raise SystemExit('FAIL - %s: no place %r with pages in places.json' % (name, row['place']))
        if row['path'] not in [x[0] for x in pl['pages']]:
            raise SystemExit('FAIL - %s: places.json does not list %s among %s\'s pages' % (name, row['path'], row['place']))
        for kind, url in row['ceo']:
            assert kind in ('site', 'x') and url.startswith('https://'), (name, url)
        orgs = sum(1 for o in H['orgs'] if o['state'] == name)
        # the items the disputes page shows when filtered to the state and
        # one court, counted the way its filter counts them
        courts = {}
        for sec in D['sections']:
            for it in sec['items']:
                if name in it['states'] and it['court']:
                    courts[it['court']] = courts.get(it['court'], 0) + 1
        nr = nrow.get(name)
        notices = None
        if nr and nr.get('notices'):
            notices = {'n': nr['notices'], 'date': nr['date'], 'kind': nr['kind'], 'url': nr['source_url'], 'rounded': bool(nr.get('rounded')),
                       'no_mapping': nr.get('no_mapping'), 'discrepancy': nr.get('discrepancy'),
                       'lists_url': nr.get('lists_source') or (nr['source_url'] if nr.get('lists_same_source') else None),
                       'lists_date': nr.get('lists_date'),
                       'hearings': latest(nr.get('series', []), 'hearings_held'),
                       'deleted': latest(nr.get('series', []), 'deleted_after_notice')}
        page = {'path': row['path'], 'overview': pl['pages'][0][0], 'label': pl['label'], 'phase': sched[name]['phase'],
                'ceo': row['ceo'], 'orgs': orgs, 'courts': [[c, k] for c, k in sorted(courts.items(), key=lambda x: (-x[1], x[0]))],
                'notices': notices}
        if row.get('tribunal'):
            page['tribunal'] = True
        for k in ('form7', 'form8', 'asdd', 'asdd_dates', 'asdd_local'):
            if row.get(k):
                for key in (row[k] if isinstance(row[k], list) else [row[k]]):
                    if key not in CITE:
                        raise SystemExit('FAIL - %s: its %s source %r is not in CITE' % (name, k, key))
                page[k] = row[k]
        if row.get('asdd_moved'):
            m = row['asdd_moved']
            spec = CITE['c_asdd_dates']
            y, mo, d = ASDD_DECIDED.split('-')
            if 'decided by %d %s' % (int(d), MONTHS[int(mo) - 1]) not in [x['text'] for x in P[spec[0]] if x['date'] == spec[1] and x['title'] == spec[2]][0]:
                raise SystemExit('FAIL - the step c_asdd_dates cites does not set %s for deciding the forms' % ASDD_DECIDED)
            if m['cite'] not in CITE:
                raise SystemExit('FAIL - %s: its asdd_moved source %r is not in CITE' % (name, m['cite']))
            # the dates must be ones the cited step states, in its own words
            spec = CITE[m['cite']]
            said = [x['text'] for x in P[spec[0]] if x['date'] == spec[1] and x['title'] == spec[2]][0]
            for k in ('until', 'decided'):
                y, mo, d = m[k].split('-')
                if '%d %s' % (int(d), MONTHS[int(mo) - 1]) not in said:
                    raise SystemExit('FAIL - %s: its asdd_moved date %s (%s) is not in the step it cites' % (name, k, m[k]))
            # the outlets the page names must be the ones the step names.
            # "by" is None only where the step rests on the Commission's
            # letter itself, and then the step must cite that letter on the
            # Commission's website
            if m['by'] is None:
                srcs = [x['src'] for x in P[spec[0]] if x['date'] == spec[1] and x['title'] == spec[2]][0]
                if not any(u['url'].startswith('https://www.eci.gov.in/eci/public/api/document?id=') for u in srcs):
                    raise SystemExit('FAIL - %s: its asdd_moved names no outlet and the step it cites gives no letter of the Commission' % name)
            elif m['by'] + ' reported' not in said:
                raise SystemExit('FAIL - %s: its asdd_moved outlets %r are not named in the step it cites' % (name, m['by']))
            # a day for deciding the forms that the order left where the
            # Commission's letter of 17 November put it is "kept", and the
            # page says so in place of calling it moved
            kept = m['decided'] == ASDD_DECIDED
            page['asdd_moved'] = {'cite': m['cite'], 'until': m['until'], 'decided': m['decided'], 'by': m['by'], 'kept': kept}
        if row.get('bench'):
            if row['bench'] not in CITE:
                raise SystemExit('FAIL - %s: its bench %r is not a source in CITE' % (name, row['bench']))
            page['bench'] = row['bench']
        if row.get('split'):
            r = srow[name]
            d = r['draft_date']
            page['split'] = dict(split_of(r['note']), url=r['source_url'],
                                 name='Chief Electoral Officer, %s, press note on the draft roll of %s.%s.%s' % (name, d[8:], d[5:7], d[:4]))
        pages[name] = page
    return {'cite': cite, 'pages': pages}


def text():
    return json.dumps(build(), ensure_ascii=False, indent=1, sort_keys=True) + '\n'


if __name__ == '__main__':
    new = text()
    old = open(OUT, encoding='utf-8').read() if os.path.exists(OUT) else None
    if '--check' in sys.argv:
        if old != new:
            sys.exit('STALE: data/india/now.json, run python3 scripts/build_now.py')
        print('OK: data/india/now.json is current')
    else:
        if old != new:
            open(OUT, 'w', encoding='utf-8').write(new)
        print('wrote data/india/now.json' if old != new else 'data/india/now.json unchanged')
