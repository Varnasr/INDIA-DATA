Promise.all([SIR.json('data/india/states.json'), SIR.json('data/india/process.json'), SIR.json('data/india/courts.json'),
  SIR.json('data/india/ssr_draft.json'), SIR.json('data/india/events.json'), SIR.json('data/india/now.json').catch(function () { return null; })]).then(function (r) {
  var ST = r[0], P = r[1], C = r[2], G = r[3].states, EV = r[4].events, NW = (r[5] && r[5].pages) || {}, E = SIR.esc, n = SIR.n;
  var Y = '2026', S = {};
  ST.states.forEach(function (s) { S[s.state] = s; });
  var asof = ST.as_of > P.as_of ? ST.as_of : P.as_of;
  var MON = [L('January'), L('February'), L('March'), L('April'), L('May'), L('June'), L('July'), L('August'), L('September'), L('October'), L('November'), L('December')];
  var day = function (iso) { var p = iso.split('-'); return L('{d} {m} {y}', { d: +p[2], m: MON[+p[1] - 1], y: p[0] }); };
  var and = function (a) { return a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + L(' and ') + a[a.length - 1]; };
  var en = function (s) { return '<span lang="en" dir="ltr">' + E(s) + '</span>'; };
  var key = function (s) { return 's-' + s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); };
  // a state's own page where it has one, else its dates on the process page
  var link = function (s) {
    var pg = NW[s], href = pg ? '../../' + pg.path.replace(/now\/$/, '') : '../process/#' + key(s);
    return '<a href="' + E(href) + '">' + E(s) + '</a>';
  };
  var inYear = function (d) { return !!d && d.slice(0, 4) === Y; };

  // each state's latest schedule: the last step that gives a date
  var sched = {};
  P.schedules.forEach(function (sc) {
    var m = { draft: null, final: null, finals: [] };
    sc.steps.forEach(function (st) {
      if (st.draft) m.draft = st.draft;
      if (st.final) { m.final = st.final; if (st.kind !== 'published' && m.finals.indexOf(st.final) < 0) m.finals.push(st.final); }
    });
    m.phase = sc.phase;
    sched[sc.state] = m;
  });
  var all = P.schedules.map(function (sc) { return sc.state; });
  var drafts = ST.states.filter(function (s) { return s.removed != null && inYear(s.draft_date); });
  var finals = ST.states.filter(function (s) { return s.electors_final != null && inYear(s.final_date); });
  var done = ST.states.filter(function (s) { return s.electors_final != null; });
  var pending = all.filter(function (s) { return !S[s] || S[s].electors_final == null; });
  var bihar = S['Bihar'];
  var before = ST.states.filter(function (s) { return s.state !== 'Bihar' && s.removed != null && s.draft_date && s.draft_date < Y; })
    .map(function (s) { return s.draft_date; }).sort();
  var p3 = all.filter(function (s) { return sched[s].phase === 'III'; });
  var p3moved = p3.filter(function (s) { return sched[s].finals.length > 1; });
  var p3order = P.timeline.filter(function (t) { return t.phase === 'Phase III' && inYear(t.date); })[0];

  SIR.inShort([
    L('In {y}, {d} states and union territories published the draft roll of the Special Intensive Revision, and {f} published the final roll.', { y: Y, d: n(drafts.length), f: n(finals.length) }),
    bihar && bihar.final_date && before.length ? L('The revision had begun in Bihar, whose final roll was published on {b}, and the draft rolls of {k} more were published between {a} and {c}.', { b: day(bihar.final_date), k: n(before.length), a: day(before[0]), c: day(before[before.length - 1]) }) : '',
    p3order ? L('The Commission ordered the third phase, for {n} states and union territories, on {d}. The date set for the final roll was moved at least once in {m} of them.', { n: n(p3.length), d: day(p3order.date), m: n(p3moved.length) }) : '',
    L('On {t}, {f} of the {n} states and union territories in the revision had published a final roll, and {k} were still to publish one.', { t: day(asof), f: n(done.length), n: n(all.length), k: n(pending.length) })
  ], L('Every figure is the state\'s own, against its own roll before the revision. Nothing here says why a name was left off or what anyone intended.'));

  document.getElementById('kpis').innerHTML = [
    [n(drafts.length), L('draft rolls published in {y}', { y: Y })], [n(finals.length), L('final rolls published in {y}', { y: Y })], [n(pending.length), L('final rolls still to come')]
  ].map(function (k) { return '<div><b>' + k[0] + '</b><span>' + k[1] + '</span></div>'; }).join('');
  document.getElementById('lead').innerHTML = L('The year of the revision, month by month. Each draft and final roll is given as its state published it, beside the courts\' orders and the Commission\'s changes to the dates.');

  // where it stands
  document.getElementById('sNow').innerHTML = L('On {t}, {f} of the {n} states and union territories in the revision had published a final roll. These had still to publish one.', { t: day(asof), f: n(done.length), n: n(all.length) });
  document.getElementById('sDue').innerHTML = pending.map(function (s) {
    var m = sched[s], st = S[s];
    if (!st || st.removed == null) return '<li>' + (m.draft ? L('{s}. The draft roll is due on {a} and the final roll on {d}.', { s: link(s), a: day(m.draft), d: day(m.final) }) : L('{s}. No date has been set for the draft roll.', { s: link(s) })) + '</li>';
    if (!m.final) return '<li>' + L('{s}. The draft roll was published on {a}, and no date has been set for the final roll.', { s: link(s), a: day(st.draft_date) }) + '</li>';
    return '<li>' + (m.final < asof ? L('{s}. The final roll was due on {d} and has not been found.', { s: link(s), d: day(m.final) })
      : L('{s}. The draft roll was published on {a}, and the final roll is due on {d}.', { s: link(s), a: day(st.draft_date), d: day(m.final) })) + '</li>';
  }).join('');
  var got = G.filter(function (g) { return g.draft; });
  document.getElementById('sSsr').innerHTML = L('The Commission then ordered a special summary revision of the roll in {k} states and union territories, Assam among them. A count of its draft roll is on record for {g} of them.', { k: n(G.length), g: n(got.length) }) +
    ' <a href="../summary-revision/">' + L('The summary revision, state by state') + '</a>';

  // month by month
  var months = {};
  var add = function (d, kind, x) { if (!inYear(d)) return; var k = d.slice(0, 7); (months[k] = months[k] || { draft: [], final: [], ssr: [], court: [], order: [], ev: 0, rep: 0 })[kind].push(x); };
  drafts.forEach(function (s) { add(s.draft_date, 'draft', s); });
  finals.forEach(function (s) { add(s.final_date, 'final', s); });
  got.forEach(function (g) { add(g.draft.date, 'ssr', g); });
  var mat = {}; C.matters.forEach(function (m) { m.items.forEach(function (i) { mat[i] = m; }); });
  // a court order is a primary entry whose source is the court itself; a
  // letter between the parties and the Commission is primary and is not one
  var isOrder = function (it) { return it.kind === 'primary' && /Court/.test(it.outlet); };
  // court-06 is the petition entry dated 27 May 2026, the day of the Bihar
  // judgment, which court-22 and court-23 already list, so it is left out here
  var notOrder = { 'court-06': 1 };
  Object.keys(C.items).forEach(function (id) { var it = C.items[id]; if (isOrder(it) && !notOrder[id]) add(it.date, 'court', { id: id, it: it }); });
  // each timeline entry has its own address on the process page, #t-<date>
  var seen = {};
  P.timeline.forEach(function (t) { var k = 't-' + t.date; seen[k] = (seen[k] || 0) + 1; add(t.date, 'order', { t: t, id: k + (seen[k] > 1 ? '-' + seen[k] : '') }); });
  var tally = function (d, f) { if (inYear(d) && months[d.slice(0, 7)]) months[d.slice(0, 7)][f]++; };
  EV.forEach(function (e) { tally(e.start, 'ev'); });
  Object.keys(C.items).forEach(function (id) { if (!isOrder(C.items[id])) tally(C.items[id].date, 'rep'); });
  var byDate = function (a, b) { return a < b ? -1 : a > b ? 1 : 0; };
  var keys = Object.keys(months).sort();

  document.getElementById('months').innerHTML = keys.map(function (k) {
    var M = months[k], items = [];
    var sub = function (head, rows) { return '<li><p><b>' + head + '</b></p><ul>' + rows.join('') + '</ul></li>'; };
    if (M.draft.length) items.push(sub(L('Draft rolls of the revision'), M.draft.sort(function (a, b) { return byDate(a.draft_date, b.draft_date); }).map(function (s) {
      return '<li>' + L('{s} on {d}, with {x} names left off the draft, {p} of every 100 electors on the roll before the revision.', { s: link(s.state), d: day(s.draft_date), x: n(s.removed), p: SIR.d(s.per_100, 1) }) + '</li>';
    })));
    if (M.final.length) items.push(sub(L('Final rolls of the revision'), M.final.sort(function (a, b) { return byDate(a.final_date, b.final_date); }).map(function (s) {
      var t = L('{s} on {d}, with {e} electors.', { s: link(s.state), d: day(s.final_date), e: n(s.electors_final) });
      if (s.net_fall > 0) t += ' ' + L('The roll fell by {x} from the roll before the revision, {p} of every 100 electors on it.', { x: n(s.net_fall), p: SIR.d(s.net_fall_per_100, 1) });
      else if (s.net_fall < 0) t += ' ' + L('The roll was {x} larger than the roll before the revision.', { x: n(-s.net_fall) });
      // the names under adjudication are inside the roll's fall, so where it fell the sentence says so
      if (s.withheld) t += ' ' + (s.net_fall > 0 ? L('Of that fall, {w} names were under adjudication and are not on this final roll.', { w: n(s.withheld) })
        : L('{w} names were under adjudication and are not on this final roll.', { w: n(s.withheld) }));
      return '<li>' + t + '</li>';
    })));
    if (M.ssr.length) items.push(sub(L('Draft rolls of the summary revision'), M.ssr.sort(function (a, b) { return byDate(a.draft.date, b.draft.date); }).map(function (g) {
      return '<li>' + L('{s} on {d}, with {e} electors on the draft.', { s: (NW[g.state] || sched[g.state]) ? link(g.state) : E(g.state), d: day(g.draft.date), e: n(g.draft.electors) }) + (g.draft.press ? ' ' + L('The count is from a press report.') : '') + '</li>';
    })));
    if (M.court.length) items.push(sub(L('Orders and judgments of the courts'), M.court.sort(function (a, b) { return byDate(a.it.date, b.it.date); }).map(function (c) {
      var m = mat[c.id], lang = window.L && L.lang || 'en', title = m ? (lang !== 'en' && m.t && m.t[lang] ? E(m.t[lang]) : E(m.title.replace(/^The /, 'the '))) : '';
      return '<li>' + L('{court}, {d}.', { court: en(c.it.court), d: day(c.it.date) }) + ' <a href="../disputes/#d-' + E(c.id) + '">' + en(c.it.headline) + '</a>.' +
        (title ? ' <span class="muted">' + L('In the matter of {t}.', { t: '<a href="../courts/#m-' + E(m.id) + '">' + title + '</a>' }) + '</span>' : '') + '</li>';
    })));
    if (M.order.length) items.push('<li><details><summary>' + L('Orders, letters and changes of dates ({k})', { k: n(M.order.length) }) + '</summary><ul>' +
      M.order.map(function (o) { return '<li><time datetime="' + o.t.date + '">' + day(o.t.date) + '</time>. <a href="../process/#' + E(o.id) + '">' + en(o.t.title) + '</a></li>'; }).join('') + '</ul></details></li>');
    var more = [];
    if (M.rep) more.push(L('Reports of other hearings and petitions in the month are on <a href="../courts/">the court cases page</a>.'));
    if (M.ev) more.push(L('Protests, public hearings and other events on the revision in the month are on <a href="../events/">the events page</a>.'));
    var p = k.split('-');
    // counts of states and of court orders in the month, shown while the month is folded
    var cnt = L('Draft rolls {d}, final rolls {f}, orders of the courts {c}', { d: n(M.draft.length + M.ssr.length), f: n(M.final.length), c: n(M.court.length) });
    return '<details class="month"><summary><h3 id="m-' + k + '">' + L('{m} {y}', { m: MON[+p[1] - 1], y: p[0] }) + '</h3><span class="mcount">' + cnt + '</span></summary><ol class="nfacts">' +
      items.join('') + '</ol>' + (more.length ? '<p class="note">' + more.join(' ') + '</p>' : '') + '</details>';
  }).join('');
  // On a wide screen every month is open. On a phone they are folded, except
  // a month the address points at, and they follow the width when it changes.
  var wide = matchMedia('(min-width: 720px)'), folds = [].slice.call(document.querySelectorAll('#months details.month'));
  var fold = function () {
    var h = SIR.hashId();
    folds.forEach(function (d) { d.open = wide.matches || (!!h && !!d.querySelector('[id="' + h.replace(/"/g, '') + '"]')); });
  };
  fold();
  if (wide.addEventListener) wide.addEventListener('change', fold); else if (wide.addListener) wide.addListener(fold);
  addEventListener('hashchange', function () {
    var h = SIR.hashId(), t = h && document.getElementById(h), d = t && t.closest('details.month');
    if (d) { d.open = true; t.scrollIntoView({ block: 'start' }); }
  });

  SIR.anchors && SIR.anchors();
  SIR.toc && SIR.toc();
  SIR.tools();
  SIR.jump && SIR.jump();
}).catch(SIR.fail);
