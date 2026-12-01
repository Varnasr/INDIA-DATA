#!/usr/bin/env python3
"""Integrity checks for the SIR analyses. Run by CI.

    python3 scripts/check_data.py

Until September 2026 this file pinned five known defects in the Bihar data so
that they could not be forgotten. Those defects are now corrected, and the
checks below pin the corrections instead, so that none of them can come back
quietly. Each names the failure it guards against.
"""
import csv
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, 'data', 'bihar')
results = []


def check(name, fn):
    try:
        fn()
        results.append((True, name, ''))
    except AssertionError as e:
        results.append((False, name, str(e)))


def load(name):
    with open(os.path.join(B, name), encoding='utf-8') as fh:
        txt = fh.read()
    assert 'NaN' not in txt, '%s contains NaN, which is not JSON and breaks every page that reads it' % name
    return json.loads(txt)


S = load('summary.json')
A = load('constituencies.json')
T = S['totals']


def _fresh():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_bihar.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-600:]


def _tamilnadu_fresh():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_tamilnadu.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def _karnataka_fresh():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_karnataka.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def _westbengal_fresh():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_westbengal.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def _kerala_fresh():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_kerala.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def _hyderabad_fresh():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_hyderabad.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-600:]


def _hyderabad_totals():
    with open(os.path.join(ROOT, 'data', 'hyderabad', 'summary.json'), encoding='utf-8') as fh:
        H = json.load(fh)
    t = H['totals']
    assert len(H['acs']) == 5 and t['parts'] == 1158, 'expected five constituencies and 1,158 parts'
    assert t['electors'] == 1657207 and t['deleted'] == 662063, 'Hyderabad totals moved: %s' % t
    mal = [a for a in H['acs'] if a['name'] == 'Malakpet'][0]
    assert not mal['linked'] and mal['within_part']['unlinked_minus_linked'] is None, 'Malakpet has no 2002 linkage and must not be given a linked rate'


def _one_row_per_booth():
    # The six-fold join gave 39.2 million. One row per booth gives 6,559,626,
    # which the constituency-level SIR sheet confirms to within its own rounding.
    assert T['booths'] == 77837, T['booths']
    assert 6_500_000 < T['p1'] < 6_600_000, 'phase 1 total %s is not the SIR draft-roll figure' % T['p1']
    assert abs(sum(a['booths'] for a in A) - 77837) == 0


def _phases():
    assert T['p1'] + T['p2'] == T['total'] == 6910559, T
    assert T['female'] + T['male'] == T['total']


def _constituencies():
    assert len(A) == 243 and sorted(a['ac'] for a in A) == list(range(1, 244))
    # Two pairs of different seats share a name; a join on name merges them.
    names = [a['name'] for a in A]
    assert names.count('Kalyanpur') == 2 and names.count('Pipra') == 2, 'Kalyanpur and Pipra must stay two seats each'


def _labels_reconcile():
    bad = [r['pc'] for r in S['label_verification'] if not r['match']]
    assert len(S['label_verification']) == 40 and not bad, 'seats whose 2024 top two do not match the declared result: %s' % bad


def _alliances_cover_all():
    # The old alliance_2024_ls classified 131 of 243 seats.
    for y in ['al2020', 'al2024', 'al2025']:
        missing = [a['ac'] for a in A if a[y] not in ('NDA', 'INDIA', 'Other')]
        assert not missing, '%s unlabelled in %s' % (len(missing), y)
    assert sum(1 for a in A if a['al2025'] == 'NDA') == 202, '2025 NDA seats should be 202'


def _caste_not_uniform():
    # The old district caste file carried identical shares everywhere.
    I = load('identity.json')
    g = I['caste']['guardian']['A']['groups']
    assert abs(g['EBC']['share_of_classified'] - 60.9) > 5, 'EBC back at the Devi-inflated 60.9%'
    shares = {round(d['muslim_share_deleted_low'], 1) for d in I['districts']}
    assert len(shares) > 20, 'district religion shares are suspiciously uniform'


def _no_people():
    # Aggregates only: no file under data/bihar may carry an EPIC-like field.
    for dirpath, _, files in os.walk(B):
        for f in files:
            if f.endswith('.json'):
                with open(os.path.join(dirpath, f), encoding='utf-8') as fh:
                    head = fh.read(4000).lower()
                assert 'epic' not in head and 'elector_name' not in head, '%s looks like it carries individual records' % f


def _india():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_india.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]
    d = json.load(open(os.path.join(ROOT, 'data', 'india', 'states.json'), encoding='utf-8'))
    b = next(x for x in d['states'] if x['state'] == 'Bihar')
    rs = load('reasons.json')
    # Bihar's row is the lists' own count, not a rounded press figure.
    assert b['removed'] == rs['total'] and b['dead'] == rs['totals']['dead'] and b['duplicate'] == rs['totals']['already_enrolled'], 'Bihar row differs from the lists'
    assert b['shifted_absent_other'] == rs['totals']['shifted'] + rs['totals']['absent']


def _downloads():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_downloads.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _electors():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_electors.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _margins():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_margins.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _rajasthan():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_rajasthan.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _delhi():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_delhi.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _notices():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_notices.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _uttarpradesh():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_uttarpradesh.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _up_s1d():
    # Uttar Pradesh's counts from s1d labs' digitised rolls: counts only, and
    # every total reconciles with the README, the CEO's draft and each other.
    R = os.path.join(ROOT, 'data', 'uttarpradesh', 'raw')
    rd = lambda f: list(csv.DictReader(open(os.path.join(R, f), encoding='utf-8')))
    ac, ag = rd('s1d_ac.csv'), rd('s1d_age_sex.csv')
    bad = ('token', 'epic', 'part', 'serial', 'page', 'box', 'name', 'house', 'source')
    for f, rows in (('s1d_ac.csv', ac), ('s1d_age_sex.csv', ag)):
        cols = [c for c in rows[0] if c not in ('ge2024_not_on_draft_invalid_epic', 'draft_entries_in_added_parts')]
        assert not [c for c in cols if any(b in c for b in bad)], '%s carries a row-level field' % f
    assert [int(r['ac']) for r in ac] == list(range(1, 404)), 's1d_ac: 403 constituencies'
    T = lambda rows, k: sum(int(r[k]) for r in rows)
    assert T(ac, 'ge2024_entries') + T(ac, 'ge2024_stamped_deleted') == 156925128, 's1d_ac: the 2024 roll misses the README'
    assert T(ac, 'draft_entries') == 125556003 and T(ac, 'final_entries') + T(ac, 'final_stamped_deleted') == 134800792, 's1d_ac: a SIR roll misses the README'
    assert abs(T(ac, 'draft_entries') - 125556025) <= 100, 's1d_ac: the draft strays from the CEO\'s'
    assert T(ag, 'ge2024_entries') == T(ac, 'ge2024_entries') and T(ag, 'ge2024_not_on_draft') == T(ac, 'ge2024_not_on_draft'), 's1d_age_sex does not add to s1d_ac'
    bands = ['18 to 24', '25 to 29', '30 to 34', '35 to 44', '45 to 54', '55 to 64', '65 to 79', '80 and over']
    for sx in ('women', 'men'):
        assert [r['age_band'] for r in ag if r['sex'] == sx and r['age_band'] != 'not read'] == bands, 's1d_age_sex: %s bands' % sx
    assert all(0 <= int(r['ge2024_not_on_draft']) <= int(r['ge2024_entries']) for r in ag)
    assert all(int(r['ge2024_not_on_draft_invalid_epic']) <= int(r['ge2024_not_on_draft']) <= int(r['ge2024_entries']) for r in ac)


def _maharashtra():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_maharashtra.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _gujarat():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_gujarat.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'data', 'gujarat', 'raw', 'check_raw.py')], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _uttarakhand():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_uttarakhand.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'data', 'uttarakhand', 'raw', 'check_raw.py')], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _cities():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_cities.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _border():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_border.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _women():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_women.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _states():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_states.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _assam():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_assam.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _factors():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_factors.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]


def _urban():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_urban.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _tables():
    # sir.js defines SIR.table twice, sortable (element, [{k, label}]) and
    # simple (id, [{h}]). The second once overwrote the first, and every
    # sortable table on 25 pages rendered empty for three days with no error.
    js = open(os.path.join(ROOT, 'assets', 'sir.js'), encoding='utf-8').read()
    assert 'var sortable = SIR.table;' in js and 'return sortable.apply(this, arguments)' in js, \
        'the simple SIR.table no longer hands the sortable form to the first definition'


def _help():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_help.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _share():
    # the one form: Netlify must see it in the built page, the honeypot must be
    # there, the source must be required, and the terms page must say it exists
    page = open(os.path.join(ROOT, 'share', 'index.html'), encoding='utf-8').read()
    form = re.search(r'<form[^>]*name="share-data"[^>]*>', page)
    assert form, 'share/ has no share-data form'
    f = form.group(0)
    for a in ('data-netlify="true"', 'netlify-honeypot="company_website"', 'method="POST"', 'enctype="multipart/form-data"', 'action="/share/thanks/"'):
        assert a in f, 'share form lacks %s' % a
    assert '<input type="hidden" name="form-name" value="share-data">' in page, 'share form lacks its form-name field'
    assert re.search(r'<input[^>]*name="company_website"', page), 'share form lacks its honeypot field'
    assert re.search(r'<input[^>]*name="source"[^>]*required', page), 'the source field is not required'
    assert os.path.exists(os.path.join(ROOT, 'share', 'thanks', 'index.html')), 'share/thanks/ is missing'
    terms = open(os.path.join(ROOT, 'terms', 'index.html'), encoding='utf-8').read()
    assert 'share/' in terms and 'Netlify' in terms and 'no forms' not in terms, 'terms/ does not describe the form'


def _alerts():
    # the final-roll alert form: Netlify must see it on every pending state's
    # page and on the process page, with its honeypot and thanks page, the
    # policy must still let it post, and the terms page must describe it
    import glob
    pages = [p for p in glob.glob(os.path.join(ROOT, '*', 'index.html')) + [os.path.join(ROOT, 'india', 'process', 'index.html')]
             if 'name="roll-alert"' in open(p, encoding='utf-8').read()]
    assert os.path.join(ROOT, 'india', 'process', 'index.html') in pages, 'india/process/ has no alert form'
    assert len(pages) >= 2, 'no state page carries the alert form'
    for p in pages:
        page = open(p, encoding='utf-8').read()
        f = re.search(r'<form[^>]*name="roll-alert"[^>]*>', page).group(0)
        for a in ('data-netlify="true"', 'netlify-honeypot="company_website"', 'method="POST"', 'action="/alerts/thanks/"'):
            assert a in f, '%s: alert form lacks %s' % (os.path.relpath(p, ROOT), a)
        assert '<input type="hidden" name="form-name" value="roll-alert">' in page, '%s: alert form lacks its form-name field' % os.path.relpath(p, ROOT)
        assert re.search(r'<input[^>]*name="company_website"', page), '%s: alert form lacks its honeypot' % os.path.relpath(p, ROOT)
        assert re.search(r'<input[^>]*name="email"[^>]*required', page), '%s: the email field is not required' % os.path.relpath(p, ROOT)
    assert os.path.exists(os.path.join(ROOT, 'alerts', 'thanks', 'index.html')), 'alerts/thanks/ is missing'
    terms = open(os.path.join(ROOT, 'terms', 'index.html'), encoding='utf-8').read()
    assert 'final roll is published' in terms and 'Netlify' in terms and 'info@impactmojo.in' in terms, 'terms/ does not describe the alert form'
    toml = open(os.path.join(ROOT, 'netlify.toml'), encoding='utf-8').read()
    assert "form-action 'self'" in toml, "the policy no longer lets forms post to the site"


def _open_window():
    # the claims box (sir.js, SIR.owin): the summary revision's dates and
    # states, which the box states for a state whose final roll is out, must
    # be the ones the timeline entry's own text gives, and every state's
    # overview and the help page must carry the box
    P = json.load(open(os.path.join(ROOT, 'data', 'india', 'process.json'), encoding='utf-8'))
    M = 'January February March April May June July August September October November December'.split()
    long = lambda iso: '%d %s' % (int(iso[8:]), M[int(iso[5:7]) - 1])
    ssr = [t for t in P['timeline'] if t.get('ssr')]
    assert ssr, 'no timeline entry carries the summary revision\'s dates'
    names = {s['state'] for s in P['schedules']} | {'Assam'}
    dated = set()
    for t in sorted(ssr, key=lambda t: t['date']):
        q, text = t['ssr'], t['text']
        # a postponement carries no dates, and the pages say only that it was
        # postponed: each state it names is named in the entry's first
        # sentence, had a schedule before it, and the text says "postpone"
        if q.get('postponed'):
            assert not set(q) - {'states', 'postponed', 'by'}, '%s: a postponed summary revision carries dates (%s), which nothing reads' % (t['date'], ', '.join(sorted(set(q) - {'states', 'postponed', 'by'})))
            assert q['postponed'] is True and q['states'], '%s: postponed must be true and name its states' % t['date']
            assert 'postpone' in text, '%s: the entry for a postponed summary revision does not say it was postponed' % t['date']
            first = text.split('. ', 1)[0]
            for s in q['states']:
                assert s in first, '%s: %s, whose summary revision was postponed, is not named in the entry\'s first sentence' % (t['date'], s)
                assert s in dated, '%s: %s had no summary revision with dates before it was postponed' % (t['date'], s)
            continue
        dated.update(q['states'])
        for k in ('qualifying', 'draft', 'claims_end', 'decided', 'final'):
            assert long(q[k]) in text, '%s: the summary revision\'s %s (%s) is not in the entry\'s text' % (t['date'], k, q[k])
        # a later entry that moves one state's dates names that state in its
        # first sentence; the order for many states counts and lists them
        if len(q['states']) == 1:
            first = text.split('. ', 1)[0]
            assert q['states'][0] in first, '%s: the summary revision\'s one state is not named in the entry\'s first sentence' % t['date']
            assert q['states'][0] in names, '%s: %s is not a state the schedules know' % (t['date'], q['states'][0])
            continue
        assert len(q['states']) == len(set(q['states'])) and re.search(r'\bin %d states' % len(q['states']), text), '%s: the summary revision names a different number of states' % t['date']
        first = text.split('They are ', 1)[1].split('.', 1)[0]
        for s in q['states']:
            assert s in names, '%s: %s is not a state the schedules know' % (t['date'], s)
            assert s in first, '%s: %s is not among the states the entry names' % (t['date'], s)
    cfg = json.load(open(os.path.join(ROOT, 'site', 'places.json'), encoding='utf-8'))
    for pl in cfg['places']:
        if pl.get('zone') and pl['pages']:
            page = open(os.path.join(ROOT, pl['pages'][0][0], 'index.html'), encoding='utf-8').read()
            assert re.search(r'<aside class="owin" data-owin="[^"]+"', page), '%s has no claims box' % pl['pages'][0][0]
    helpp = open(os.path.join(ROOT, 'help', 'index.html'), encoding='utf-8').read()
    assert re.search(r'id="owinAll" data-owin-pages="\{[^"]+\}"', helpp), 'help/ lacks the claims picker or its list of state pages'


def _feeds():
    # the feed parses, the calendars are well formed, the data index lists
    # every published data file, and every published path but /embed/ refuses
    # to be framed while /embed/ allows it
    import xml.etree.ElementTree as ET
    import glob
    ns = '{http://www.w3.org/2005/Atom}'
    feed = ET.parse(os.path.join(ROOT, 'feed.xml')).getroot()
    assert feed.tag == ns + 'feed' and feed.findall(ns + 'entry'), 'feed.xml has no entries'
    for f in [os.path.join(ROOT, 'calendar.ics')] + glob.glob(os.path.join(ROOT, 'calendar', '*.ics')):
        t = open(f, encoding='utf-8', newline='').read()
        rel = os.path.relpath(f, ROOT)
        assert t.startswith('BEGIN:VCALENDAR\r\n') and t.endswith('END:VCALENDAR\r\n'), '%s is not a calendar' % rel
        assert '\n' not in t.replace('\r\n', ''), '%s has a line not ended by CRLF' % rel
        ev = t.split('BEGIN:VEVENT')[1:]
        assert ev and len(ev) == t.count('END:VEVENT'), '%s has unclosed events' % rel
        uids = re.findall(r'\r\nUID:([^\r]+)', t)
        assert len(uids) == len(ev) == len(set(uids)), '%s: every event needs one UID of its own' % rel
        assert all('DTSTART;VALUE=DATE:' in e and 'DTEND;VALUE=DATE:' in e for e in ev), '%s: an event is not all-day' % rel
        assert all(len(x.encode('utf-8')) <= 75 for x in t.split('\r\n')), '%s has a line longer than 75 octets' % rel
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import stage_site
    idx = {r['path'] for r in json.load(open(os.path.join(ROOT, 'data', 'index.json'), encoding='utf-8'))['files']}
    pub = {f for f in stage_site.published() if f.startswith(('data/', 'downloads/')) and not f.endswith('.html') and f != 'data/index.json'}
    assert idx == pub, 'data/index.json differs from the published data files: %s' % sorted(idx ^ pub)[:5]
    hdr = open(os.path.join(ROOT, '_headers'), encoding='utf-8').read()
    for d in stage_site.PUBLIC_DIRS - {'embed'}:
        assert '\n/%s/*\n  Content-Security-Policy: frame-ancestors \'none\'\n  X-Frame-Options: DENY\n' % d in hdr, '/%s/ may be framed' % d
    assert not re.search(r'^/embed', hdr, re.M), '_headers forbids framing /embed/'
    toml = open(os.path.join(ROOT, 'netlify.toml'), encoding='utf-8').read()
    star = re.search(r'for = "/\*"\s*\[headers.values\](.*?)(?=\[\[|\Z)', toml, re.S).group(1)
    assert 'frame-ancestors' not in star and 'X-Frame-Options' not in star, 'the rule for /* sets a frame rule, which Netlify joins onto /embed/'
    assert re.search(r'for = "/embed/\*"\s*\[headers.values\]\s*Content-Security-Policy = "default-src \'self\'[^"]*; frame-ancestors \*"', toml), '/embed/ cannot be framed, or carries no sitewide policy'


# A final roll that was due and is not recorded. Every state whose draft is
# out and whose final roll was due more than FINAL_GRACE_DAYS before today
# (the date the line under its pages gives, from scripts/final_roll.py) must
# carry electors_final in data/india/states.json, or stand here with a dated
# reason. The grace is there because Chief Electoral Officers often publish
# late in the evening or the next day, and the press a day after that. So a
# final roll that is missed fails CI on the third day after it was due, and an
# entry here whose roll is recorded, or whose date has not come, fails too.
# Today is the date in India; FINAL_CHECK_DAY=YYYY-MM-DD sets it, to test the
# check against a later day.
FINAL_GRACE_DAYS = 2
FINAL_PENDING = {
    # 'State': 'YYYY-MM-DD: why its final roll is not recorded although its date has passed',
}


def _finals_due():
    import datetime
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import final_roll
    today = os.environ.get('FINAL_CHECK_DAY') or (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=5, minutes=30)).date().isoformat()
    t = datetime.date.fromisoformat(today)
    P = json.load(open(os.path.join(ROOT, 'data', 'india', 'process.json'), encoding='utf-8'))
    S = json.load(open(os.path.join(ROOT, 'data', 'india', 'states.json'), encoding='utf-8'))['states']
    late, stale = [], []
    for name, why in FINAL_PENDING.items():
        assert re.match(r'\d{4}-\d\d-\d\d: \S', why), 'FINAL_PENDING: the reason for %s must start with the date it was written, YYYY-MM-DD: ' % name
    for r in S:
        name, due = r['state'], final_roll.due(r['state'], P)
        if r.get('electors_final') is not None:
            assert r['final_date'] <= today, '%s has a final roll dated %s, after today (%s)' % (name, r['final_date'], today)
            assert r['final_date'] >= r['draft_date'], '%s has a final roll dated before its draft' % name
            if name in FINAL_PENDING:
                stale.append('%s (its final roll is recorded)' % name)
        elif r.get('removed') is not None and due and (t - datetime.date.fromisoformat(due)).days > FINAL_GRACE_DAYS:
            if name not in FINAL_PENDING:
                late.append('%s (due %s)' % (name, due))
        elif name in FINAL_PENDING and not (r.get('removed') is not None and due and due < today):
            stale.append('%s (its final roll is not yet due)' % name)
    assert not late, ('final roll due more than %d days ago and not recorded: %s. Either record it, '
                      'python3 scripts/add_final.py --json <file> (CLAUDE.md, Final-roll day), or, if it has not been '
                      'published or its figures cannot be found, add the state to FINAL_PENDING in scripts/check_data.py '
                      'with a dated reason, for example \'%s\': \'%s: no final-roll press note on the CEO\'s site, and no report in the press\''
                      % (FINAL_GRACE_DAYS, ', '.join(late), late[0].split(' (')[0] if late else '', today))
    assert not stale, 'FINAL_PENDING lists %s. Remove the entry' % ', '.join(stale)


def _ssr_drafts():
    """data/india/raw/ssr_draft.csv, written by scripts/add_draft.py: every row
    names a state in a summary revision process.json records, adds up by sex
    where it is exact, and follows the final roll final.csv gives it."""
    import csv
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import add_draft
    p = os.path.join(ROOT, 'data', 'india', 'raw', 'ssr_draft.csv')
    with open(p, encoding='utf-8') as fh:
        rd = csv.reader(fh)
        head = next(rd)
        body = list(rd)
    assert head == add_draft.HEAD, 'ssr_draft.csv: the columns are not the ones add_draft.py writes'
    S = add_draft.schedules()
    seen = set()
    for r in body:
        x = dict(zip(head, r))
        st = x['state']
        assert (st, x['order_date']) not in seen, 'ssr_draft.csv: %s is there twice for the order of %s' % (st, x['order_date'])
        seen.add((st, x['order_date']))
        # a postponement is not an order a draft can belong to
        orders = {t['date'] for t in json.load(open(os.path.join(ROOT, 'data', 'india', 'process.json'), encoding='utf-8'))['timeline'] if t.get('ssr') and not t['ssr'].get('postponed') and st in t['ssr']['states']}
        assert x['order_date'] in orders, 'ssr_draft.csv: %s has no summary revision ordered on %s in process.json' % (st, x['order_date'])
        assert x['figures'] in add_draft.FIGS, 'ssr_draft.csv: %s has figures %r' % (st, x['figures'])
        assert x['figures'] == 'exact' or x['note'], 'ssr_draft.csv: %s needs a note, since its figures are %s' % (st, x['figures'])
        n = int(x['electors'])
        assert n > 0, 'ssr_draft.csv: %s has no electors' % st
        if x['men'] and x['figures'] == 'exact':
            assert int(x['men']) + int(x['women']) + int(x['third']) == n, 'ssr_draft.csv: %s men, women and third do not add to electors' % st
        base, base_date = add_draft.base_roll(st)
        assert (x['base'] or None) == (str(base) if base is not None else None) and (x['base_date'] or None) == base_date, \
            'ssr_draft.csv: %s records the roll before it as %s of %s, and final.csv gives %s of %s. Run add_draft.py again with --replace' % (st, x['base'], x['base_date'], base, base_date)
        if base_date:
            assert x['draft_date'] >= base_date, 'ssr_draft.csv: %s draft is dated before the final roll it follows' % st
        assert x['source_url'].startswith(('http://', 'https://')), 'ssr_draft.csv: %s has no source address' % st
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_ssr_draft.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _ac_change():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_ac_change.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _nrc():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_nrc.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _census_a01():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'census_a01.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _reserved():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_reserved.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]

def _telangana():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_telangana.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _bihar_final():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_bihar_final.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _bihar_tests():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_bihar_tests.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _impact():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_impact.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _swing():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_swing.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _robust():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_robust.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _repository():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_repository.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]


def _writing():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'check_writing.py')], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-600:]


def _cases():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_cases.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'cases', 'index.html'), encoding='utf-8').read()
    assert "SIR.showFaq('india', 'cases')" in page and 'id="short"' in page, 'the case studies lost their findings or their questions'


def _wbtrib():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_wbtrib.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'westbengal', 'tribunals', 'index.html'), encoding='utf-8').read()
    assert "SIR.showFaq('wb', 'tribunals')" in page and 'id="short"' in page and 'data/westbengal/tribunals.json' in page, 'the tribunals page lost its findings, its questions or its data'
    ov = open(os.path.join(ROOT, 'site', 'pages', 'westbengal', 'index.html'), encoding='utf-8').read()
    assert 'tribunals/' in ov, 'the West Bengal overview no longer links to the tribunals page'


def _courts():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_courts.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'courts', 'index.html'), encoding='utf-8').read()
    assert "SIR.showFaq('india', 'courts')" in page and 'id="short"' in page and 'data/india/courts.json' in page, 'the court cases page lost its findings, its questions or its data'
    # every entry the page shows is a confirmed entry of the disputes page, and
    # every matter's listings point at entries in it
    D = json.load(open(os.path.join(ROOT, 'data', 'india', 'disputes.json'), encoding='utf-8'))
    C = json.load(open(os.path.join(ROOT, 'data', 'india', 'courts.json'), encoding='utf-8'))
    ids = {i['id'] for s in D['sections'] for i in s['items']}
    assert set(C['items']) <= ids, 'the court cases page shows entries the disputes page does not carry: %s' % ', '.join(sorted(set(C['items']) - ids))
    for m in C['matters']:
        assert m['items'] and set(m['items']) <= set(C['items']), 'matter %s has no entry, or one the page does not carry' % m['id']
        assert all(C['listings'][x]['disputes_id'] in m['items'] for x in m['listings']), 'a listing of %s points outside it' % m['id']
        assert not set(m['items']) & {r['id'] for r in m['related']}, 'matter %s lists an entry as both in the case and related' % m['id']
    disp = open(os.path.join(ROOT, 'site', 'pages', 'india', 'disputes', 'index.html'), encoding='utf-8').read()
    assert 'href="../courts/"' in disp, 'the disputes page no longer links to the court cases page'


def _rti():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_rti.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'rti', 'index.html'), encoding='utf-8').read()
    assert "SIR.showFaq('india', 'rti')" in page and 'id="short"' in page, 'the RTI page lost its findings or its questions'


def _flags():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_flags.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'flags', 'index.html'), encoding='utf-8').read()
    assert "SIR.showFaq('india', 'flags')" in page and 'id="short"' in page, 'the page on logical discrepancies lost its findings or its questions'
    # the check sends nothing: no form to submit, no request, nothing stored
    m = re.search(r'<!--scripts-->(.*)', page, re.S)
    script = m.group(1) if m else ''
    assert '<form' not in page and not re.search(r'\b(fetch|XMLHttpRequest|sendBeacon|localStorage|sessionStorage|document\.cookie)\b', script), \
        'the check on the page on logical discrepancies must not submit, send or store what a reader enters'
    for p in ('process', 'ecinet'):
        assert 'href="../flags/"' in open(os.path.join(ROOT, 'site', 'pages', 'india', p, 'index.html'), encoding='utf-8').read(), \
            'india/%s/ no longer links to the page on logical discrepancies' % p


def _datasets():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_datasets.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'datasets', 'index.html'), encoding='utf-8').read()
    assert "SIR.showFaq('india', 'datasets')" in page and 'id="short"' in page, 'the page on other datasets lost its findings or its questions'
    # aggregates only: no entry links a file of rows
    D = json.load(open(os.path.join(ROOT, 'data', 'india', 'datasets.json'), encoding='utf-8'))
    for e in D['entries']:
        assert not re.search(r'\.(csv|tsv|parquet|tar|zip|gz|xlsx?|json)(\?|$)', e['url'], re.I), '%s links a file of rows' % e['id']
    for p in ('reading', 'method'):
        assert 'href="../datasets/"' in open(os.path.join(ROOT, 'site', 'pages', 'india', p, 'index.html'), encoding='utf-8').read(), \
            'india/%s/ no longer links to the page on other datasets' % p


def _brief():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_brief.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'brief', 'index.html'), encoding='utf-8').read()
    assert "SIR.showFaq('india', 'brief')" in page and 'id="short"' in page and 'not legal advice' in page, 'the brief page lost its findings, its questions or its notice'


def _panels():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_panels.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'reading', 'index.html'), encoding='utf-8').read()
    assert 'data/india/panels.json' in page and 'id="panels"' in page, 'the reading page lost its panels'


def _reads():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_reads.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'reading', 'index.html'), encoding='utf-8').read()
    assert "SIR.showFaq('india', 'reading')" in page and 'id="short"' in page, 'the reading page lost its findings or its questions'


def _disputes():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_disputes.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]
    # the court listings at the top of the page and in the calendars: each
    # date parses, each points at an entry the page carries, and the calendar
    # for all India holds every one of them
    import datetime
    D = json.load(open(os.path.join(ROOT, 'data', 'india', 'disputes.json'), encoding='utf-8'))
    ids = {i['id'] for s in D['sections'] for i in s['items']}
    cal = open(os.path.join(ROOT, 'calendar.ics'), encoding='utf-8', newline='').read()
    for x in D.get('listings', []):
        datetime.date.fromisoformat(x['date'])
        assert x['disputes_id'] in ids, 'court listing %s points at %s, which is not on the disputes page' % (x['id'], x['disputes_id'])
        assert 'UID:court-%s@offtheroll.in' % x['id'] in cal, 'court listing %s is not in calendar.ics' % x['id']


def _digest():
    # The weekly digest at the top of What's new (data/digest.json), written
    # by hand every Friday. Each issue ends on a Friday and covers the seven
    # days to it, each sentence keeps the writing rules and links to a page
    # the site has, under that page's own name, and every figure in a
    # sentence is a figure in one of the What's new entries it draws on.
    import datetime
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import check_writing
    M = 'January February March April May June July August September October November December'.split()
    D = json.load(open(os.path.join(ROOT, 'data', 'digest.json'), encoding='utf-8'))
    U = {e['date']: e['items'] for e in json.load(open(os.path.join(ROOT, 'data', 'updates.json'), encoding='utf-8'))['entries']}
    num = re.compile(r'\d+(?:[,.]\d+)*')
    issues = D['issues']
    assert issues, 'data/digest.json has no issue'
    ends = [i['week_ending'] for i in issues]
    assert ends == sorted(set(ends), reverse=True), 'the digest issues are not one per week, newest first'
    for i in issues:
        w = i['week_ending']
        end = datetime.date.fromisoformat(w)
        assert end.weekday() == 4, '%s: an issue ends on a Friday' % w
        assert i['week_start'] == (end - datetime.timedelta(days=6)).isoformat(), '%s: the week starts six days before it ends' % w
        assert i['title'] == 'Week ending %d %s %d' % (end.day, M[end.month - 1], end.year), '%s: the title is not "Week ending" and the date' % w
        assert 5 <= len(i['paragraphs']) <= 8, '%s: an issue has five to eight sentences, this one %d' % (w, len(i['paragraphs']))
        assert i['sources'] and i['sources'] == sorted(set(i['sources'])), '%s: sources are the dates drawn on, in order' % w
        figures = set()
        for d in i['sources']:
            assert i['week_start'] <= d <= w, '%s: source %s is outside the week' % (w, d)
            assert d in U, '%s: source %s has no What\'s new entry' % (w, d)
            for it in U[d]:
                figures |= set(num.findall(it[0]))
        assert w in U and any('#w-' + w in (it[1] or '') for it in U[w]), '%s: the What\'s new entry of that Friday does not link to the issue' % w
        for p in i['paragraphs']:
            t = p['text']
            assert re.match(r'[A-Z]', t) and t.endswith('.') and t.count('. ') == 0, '%s: one full sentence per item, in "%s"' % (w, t[:60])
            for what, rx in check_writing.PATTERNS + [check_writing.SEMI, check_writing.SELF,
                                                     ('a colon-hinged sentence', r'[a-z]: '), ('a dash', r'[\u2013\u2014]| - ')]:
                m = re.search(rx, t, flags=re.I if what != 'an em dash' else 0)
                assert not m, '%s: %s in "%s"' % (w, what, t[:80])
            for f in num.findall(t):
                assert f in figures, '%s: %s is in no What\'s new entry the issue draws on, in "%s"' % (w, f, t[:60])
            path, _, frag = p['link'].partition('#')
            path, _, query = path.partition('?')
            src = os.path.join(ROOT, 'site', 'pages', path, 'index.html')
            assert path.endswith('/') and os.path.exists(src), '%s: %s is not a page' % (w, p['link'])
            title = json.loads(re.match(r'<!--page (\{.*?\}) -->', open(src, encoding='utf-8').read()).group(1))['title']
            name = re.sub(r'(, All India|: Off the Roll)$', '', title)
            assert p['label'] == name, '%s: %s is labelled "%s", and the page is "%s"' % (w, p['link'], p['label'], name)
            if frag:
                built = _page_with_scripts(os.path.join(ROOT, path, 'index.html'))
                assert 'id="%s"' % frag in built, '%s: %s has no #%s' % (w, path, frag)
            if query:
                from urllib.parse import parse_qs
                q = parse_qs(query).get('q', [''])[0]
                assert path == 'india/disputes/' and q, '%s: only the disputes page takes a search, in %s' % (w, p['link'])
                assert q in open(os.path.join(ROOT, 'data', 'india', 'disputes.json'), encoding='utf-8').read(), '%s: a search for %s finds nothing' % (w, q)
    page = _page_with_scripts(os.path.join(ROOT, 'updates', 'index.html'))
    assert 'data/digest.json' in page and 'id="digest"' in page, 'the What\'s new page lost the weekly digest'
    feed = open(os.path.join(ROOT, 'feed.xml'), encoding='utf-8').read()
    for i in issues:
        assert '<id>%supdates/#w-%s</id>' % (json.load(open(os.path.join(ROOT, 'site', 'places.json')))['url'], i['week_ending']) in feed, 'feed.xml lacks the issue of %s' % i['week_ending']


def _form7_bulk():
    # The bulk Form 7 table on the process page: current, every row's links
    # are items the disputes page carries, and every count is a figure in the
    # checked claim of the entry it came from, written the way the claim
    # writes it. Read here from the published files, apart from the builder.
    import re
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_form7.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]
    B = json.load(open(os.path.join(ROOT, 'data', 'india', 'form7_bulk.json'), encoding='utf-8'))
    D = json.load(open(os.path.join(ROOT, 'data', 'india', 'disputes.json'), encoding='utf-8'))
    items = {i['id']: i for s in D['sections'] for i in s['items']}
    fmt = lambda n: re.sub(r'(\d)(?=(\d\d)+\d$)', r'\1,', str(n))
    assert B['rows'], 'the bulk Form 7 table is empty'
    assert B['context']['letter']['id'] in items, 'the report of the letter of 9 October is not on the disputes page'
    for row in B['rows']:
        for e in row['entries'] + row['outcomes']:
            assert e['id'] in items, 'row %s links to %s, which the disputes page does not carry' % (row['id'], e['id'])
        if row['count'] is None:
            continue
        assert row['count_from'] in [e['id'] for e in row['entries']], 'row %s takes its count from an entry it does not link' % row['id']
        claim = items[row['count_from']]['claim']
        for n in [row['count']] + ([row['count_to']] if row['count_to'] else []):
            assert isinstance(n, int) and re.search(r'(?<![\d,])' + re.escape(fmt(n)) + r'(?![\d,])', claim), \
                'row %s count %s is not a figure in %s' % (row['id'], n, row['count_from'])
    page = open(os.path.join(ROOT, 'site', 'pages', 'india', 'process', 'index.html'), encoding='utf-8').read()
    assert "SIR.json('data/india/form7_bulk.json')" in page and 'id="tBulk"' in page, 'the process page lost the bulk Form 7 table'


def _events():
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_events.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()[-300:]


def _migration():
    # The two migration measures in covariates.csv are Census 2011 D-01 counts
    # over the state's own enumerated population, both of them. Held to the
    # extract so the denominator cannot drift unnoticed.
    norm = lambda x: x.upper().replace('&', 'AND').replace('NCT OF ', '').replace('  ', ' ').strip()
    with open(os.path.join(ROOT, 'data', 'india', 'raw', 'census2011_d01_states.csv'), encoding='utf-8') as fh:
        d01 = {norm(r['state_2011']): r for r in csv.DictReader(fh)}
    with open(os.path.join(ROOT, 'data', 'india', 'raw', 'covariates.csv'), encoding='utf-8') as fh:
        cov = list(csv.DictReader(fh))
    n = 0
    for c in cov:
        r = d01.get(norm(c['state']))
        if not r or not c['out_migration']:
            continue
        pop = int(r['population_2011'])
        for col, num in (('out_migration', 'born_here_living_in_other_state'), ('in_migration', 'living_here_born_in_other_state')):
            want = round(100 * int(r[num]) / pop, 2)
            assert abs(float(c[col]) - want) < 0.006, '%s %s is %s, D-01 gives %s' % (c['state'], col, c[col], want)
        n += 1
    assert n >= 29, 'only %d states matched D-01' % n


def _seat_pages():
    # one page per constituency, from make_seat_pages.py; a seat added to or
    # renamed in a state's table needs its page rewritten
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'make_seat_pages.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'make_district_pages.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'make_embed_pages.py'), '--check'], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr).strip()


def _page_with_scripts(path):
    # A built page's own scripts live in assets/js/page/<hash>.js (build_site.py
    # moves them out of the page for the Content-Security-Policy), so a check
    # on what a page's script does reads those files with the page.
    import re
    html = open(path, encoding='utf-8').read()
    for h in re.findall(r'assets/js/page/([0-9a-f]+)\.js', html):
        html += open(os.path.join(ROOT, 'assets', 'js', 'page', h + '.js'), encoding='utf-8').read()
    return html


def _now():
    # each state's "What to do now" page (scripts/build_now.py, make_now_pages.py,
    # assets/now.js): its data and its source are current, its state has a
    # schedule for the stage to be worked out from, every source the page names
    # exists, and the built page links back to the overview whose box links to it
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
    import build_now
    for script in ('build_now.py', 'make_now_pages.py'):
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', script), '--check'], capture_output=True, text=True)
        assert r.returncode == 0, (r.stdout + r.stderr).strip()[-400:]
    P = json.load(open(os.path.join(ROOT, 'data', 'india', 'process.json'), encoding='utf-8'))
    X = json.load(open(os.path.join(ROOT, 'data', 'india', 'now.json'), encoding='utf-8'))
    sched = {x['state'] for x in P['schedules']}
    js = open(os.path.join(ROOT, 'assets', 'now.js'), encoding='utf-8').read()
    # a page's own sources: the Delhi bench, and the steps some states carry
    # (Delhi's Form 7, Goa's Form 8, the seven states' second chance for
    # electors marked absent, shifted, dead or duplicate, and Delhi's later
    # dates for it), named in
    # build_now.PAGES
    own = lambda pg: ([pg['bench']] if pg.get('bench') else []) + list(pg.get('form7') or []) + \
        [pg[k] for k in ('form8', 'asdd', 'asdd_dates', 'asdd_local') if pg.get(k)] + \
        ([pg['asdd_moved']['cite']] if pg.get('asdd_moved') else [])
    named = set(re.findall(r"\bc_[A-Za-z0-9_]+", js)) | {k for pg in X['pages'].values() for k in own(pg)}
    for k in sorted(named):
        assert k in X['cite'], 'assets/now.js names the source %s, which data/india/now.json does not hold' % k
        assert X['cite'][k]['items'] and all(i['url'].startswith('https://') for i in X['cite'][k]['items']), 'source %s has no document with an address' % k
    unused = sorted(set(X['cite']) - named)
    assert not unused, 'data/india/now.json holds sources no page names: %s' % ', '.join(unused)
    cfg = {pl['id']: pl for pl in json.load(open(os.path.join(ROOT, 'site', 'places.json'), encoding='utf-8'))['places']}
    assert sorted(X['pages']) == sorted(r['state'] for r in build_now.PAGES), 'now.json and build_now.PAGES name different states'
    for row in build_now.PAGES:
        name, path = row['state'], row['path']
        assert name in sched, '%s has a "What to do now" page and no schedule in process.json' % name
        assert path in [x[0] for x in cfg[row['place']]['pages']], 'places.json does not list %s' % path
        built = os.path.join(ROOT, path, 'index.html')
        assert os.path.exists(built), '%s has not been built' % path
        page = open(built, encoding='utf-8').read()
        assert 'data-now="%s"' % name in page, '%s does not name %s' % (path, name)
        overview = cfg[row['place']]['pages'][0][0]
        back = os.path.relpath(overview, path).replace(os.sep, '/') + '/'
        assert re.search(r'<p class="nowback"><a href="%s">' % re.escape(back), page), '%s does not link back to %s' % (path, overview)
        ov = open(os.path.join(ROOT, overview, 'index.html'), encoding='utf-8').read()
        assert re.search(r'<aside class="owin" data-owin="%s" data-owin-now="[^"]*%s' % (re.escape(name), re.escape(path)), ov), \
            '%s: the claims box does not link to %s' % (overview, path)
        for kind, url in row['ceo']:
            # a government site (gov.in, or nic.in, the National Informatics
            # Centre's domain many Chief Electoral Officers use) or an X account
            assert re.match(r'https://(x\.com/\w+|[a-z.]+\.(?:gov|nic)\.in/)$', url), '%s: %s is not an official address' % (name, url)
    helpp = open(os.path.join(ROOT, 'help', 'index.html'), encoding='utf-8').read()
    assert 'data-owin-now=' in helpp, 'the help page\'s state picker does not link to the "What to do now" pages'


def _short_and_faq():
    # Every page but the full reports opens with an "In short" box and carries
    # questions and answers: its own (#pageFaq) or, on an FAQ tab, all (#qas).
    import glob
    with open(os.path.join(ROOT, 'site', 'places.json'), encoding='utf-8') as fh:
        SECTIONS = {x[0].split('/')[0] for p in json.load(fh)['places'] for x in p['pages']}
    pages = ['index.html'] + sorted(glob.glob(os.path.join(ROOT, '*', '**', 'index.html'), recursive=True))
    for p in pages:
        rel = os.path.relpath(os.path.join(ROOT, p), ROOT)
        # the front page says what the site is; it carries no findings box
        if rel.split(os.sep)[0] not in SECTIONS:
            continue
        if os.sep + 'report' + os.sep in rel:
            continue
        html = _page_with_scripts(os.path.join(ROOT, rel))
        assert 'id="short"' in html, '%s has no In short box' % rel
        assert 'id="pageFaq"' in html or 'id="qas"' in html, '%s has no questions and answers' % rel
        assert 'SIR.showFaq(' in html or 'SIR.statePage(' in html or 'SIR.seatPage(' in html or 'SIR.districtPage(' in html or rel == os.path.join('india', 'index.html'), '%s never fills its box' % rel


def _pages_link_method():
    for p in ['bihar/index.html', 'bihar/results/index.html', 'bihar/people/index.html',
              'hyderabad/index.html', 'hyderabad/people/index.html', 'hyderabad/parts/index.html', 'hyderabad/hearings/index.html',
              'tamilnadu/index.html', 'tamilnadu/elections/index.html', 'karnataka/index.html',
              'westbengal/index.html', 'westbengal/elections/index.html',
              'kerala/index.html', 'kerala/elections/index.html', 'maharashtra/index.html',
              'gujarat/index.html', 'gujarat/elections/index.html', 'uttarakhand/index.html']:
        assert 'method/' in _page_with_scripts(os.path.join(ROOT, p)), '%s no longer links to the method page' % p


for name, fn in [
    ('generated data matches its sources', _fresh),
    ('Hyderabad data matches the explorer', _hyderabad_fresh),
    ('Tamil Nadu data matches its raw tables', _tamilnadu_fresh),
    ('Karnataka data matches its raw tables', _karnataka_fresh),
    ('West Bengal data matches its raw tables', _westbengal_fresh),
    ('Kerala data matches its raw tables', _kerala_fresh),
    ('Hyderabad totals, parts and Malakpet linkage', _hyderabad_totals),
    ('booth deletions counted once per booth', _one_row_per_booth),
    ('phases and sexes add to the total', _phases),
    ('243 constituencies, joined by number', _constituencies),
    ('2024 labels reconcile in all 40 seats', _labels_reconcile),
    ('every seat has an alliance in all three elections', _alliances_cover_all),
    ('caste and religion figures are measured, not repeated', _caste_not_uniform),
    ('no individual records in published data', _no_people),
    ('All India table current, and Bihar row equal to the lists', _india),
    ('every final roll that was due is recorded, or listed with the reason it is not', _finals_due),
    ('every summary-revision draft recorded adds up and follows its final roll', _ssr_drafts),
    ('downloadable tables current', _downloads),
    ('Lok Sabha electors current and within range', _electors),
    ('Rajasthan data matches its raw tables', _rajasthan),
    ('Uttar Pradesh data matches its raw tables', _uttarpradesh),
    ('Uttar Pradesh counts from the digitised rolls are counts only and reconcile', _up_s1d),
    ('Maharashtra data matches its raw tables', _maharashtra),
    ('Gujarat data matches its raw tables, and the raw tables add up', _gujarat),
    ('Uttarakhand data matches its raw tables, and the raw tables add up', _uttarakhand),
    ('the cities table is current and every city adds up from its state', _cities),
    ('the reserved-seat table is current and every state has its Delimitation Order seats', _reserved),
    ('the border table is current, every listed district is found and Bihar matches its own pages', _border),
    ('the women table is current and every rate lies between 0 and 100', _women),
    ('Census 2011 A-01 districts are current and add to the India totals', _census_a01),
    ('the rural and urban table is current and every district has a 2011 parent', _urban),
    ('the district factors are current and Bihar\'s survey values match its compendium', _factors),
    ('the NRC page carries only checked facts and is current', _nrc),
    ('the four-state constituency table is current and adds up', _ac_change),
    ('both forms of SIR.table work', _tables),
    ('the help page is current, every remedy and organisation read twice', _help),
    ('the share form is wired for Netlify and the terms page describes it', _share),
    ('the final-roll alert form is wired for Netlify and the terms page describes it', _alerts),
    ('the feed, the calendars, the data index and the frame rules are sound', _feeds),
    ('the claims box is on every state\'s overview and the help page, and the summary revision\'s dates are its text\'s', _open_window),
    ('every "What to do now" page is current, has a schedule, cites only sources that exist and links back to its overview', _now),
    ('the downloads manifest is current and every column is described', _repository),
    ('the disputes page carries only checked items and is current', _disputes),
    ('the weekly digest keeps to its week, its entries\' figures, the writing rules and pages that exist', _digest),
    ('the bulk Form 7 table is current, links only to disputes items and takes every count from its entry', _form7_bulk),
    ('the events page carries only events read twice and is current', _events),
    ('the court cases page holds only confirmed entries, grouped by its rules, and is current', _courts),
    ('the RTI page carries only checked applications and is current', _rti),
    ('every West Bengal tribunal figure names its source and a site item that cites it, and figures that differ are flagged', _wbtrib),
    ('the page on logical discrepancies cites only checked items, says what each says, and sends nothing', _flags),
    ('the page on other datasets cites only checked items, takes every figure from them and links no file of rows', _datasets),
    ('the case studies carry only checked items and are current', _cases),
    ('the site\'s own words keep the writing rules', _writing),
    ('the reading page carries only items read twice and is current', _reads),
    ('the reading page panels quote only what was read twice, take their national figures from states.json, and their figures are current', _panels),
    ('the brief page carries only rights read twice and says it is not legal advice', _brief),
    ('migration shares equal Census D-01 over each state\'s population', _migration),
    ('the Assam figures add up and are current', _assam),
    ('every shared state page\'s figures add up and are current', _states),
    ('Notices table matches its raw table', _notices),
    ('Delhi data matches its raw tables', _delhi),
    ('removals against winning margins current, 2024 margins match the published ones', _margins),
    ('Hyderabad against Telangana current, and two seats equal to the lists', _telangana),
    ('Bihar final roll current, and equal to the press note', _bihar_final),
    ('Bihar deaths and marriage tests current, and the census districts add up', _bihar_tests),
    ('Impact estimates for Bihar and Hyderabad current', _impact),
    ('2020 to 2025 swing current, 2025 votes match the declared result', _swing),
    ('robustness checks current', _robust),
    ('every page opens with In short and carries questions', _short_and_faq),
    ('a page for every constituency and district that has one', _seat_pages),
    ('findings pages link to the method page', _pages_link_method),
]:
    check(name, fn)

bad = [r for r in results if not r[0]]
for ok, name, msg in results:
    print(('  ok    ' if ok else '  FAIL  ') + name + ('' if ok else ': ' + msg))
print('FAIL: %d of %d' % (len(bad), len(results)) if bad else 'PASS: %d checks' % len(results))
sys.exit(1 if bad else 0)
