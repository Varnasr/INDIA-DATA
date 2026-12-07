// "What to do now" in one state: the steps open to an elector on the day the
// page is read, chosen by the stage the state's revision has reached. The
// stage is SIR.owin's (assets/sir.js), worked out in the browser from
// process.json and states.json exactly as the claims box on the state's
// overview works it out, so the page moves on with the date and needs no
// rebuild. The page source (site/pages/<place>/now/, from
// scripts/make_now_pages.py) names the state in <main data-now>.
//
// Every step names the documents it rests on by a key into
// data/india/now.json (scripts/build_now.py), which fails to build if a key
// no longer resolves; check_data.py fails if this file names a key that
// now.json lacks. Where the documents say nothing, the page says nothing.
(function () {
  var main = document.querySelector('main[data-now]');
  if (!main || !window.SIR) return;
  var SIR = window.SIR, E = SIR.esc, D = SIR.date, N = SIR.n, root = SIR.root;
  var name = main.getAttribute('data-now');
  var ready = Promise.all([SIR.json('data/india/process.json'), SIR.json('data/india/states.json'), SIR.json('data/india/now.json'), SIR.json('data/india/ssr_draft.json').catch(function () { return null; })]);
  var C = {};
  var p = function (x) { return x ? '<p>' + x + '</p>' : ''; };
  var tel = function (x) { return '<a href="tel:' + x.replace(/-/g, '') + '">' + x + '</a>'; };

  // the documents behind a section, as the help page lists them
  function src(keys, extra) {
    var seen = {}, li = [];
    keys.forEach(function (k) {
      if (!k) return;
      var c = C[k];
      if (!c) { if (window.console) console.error('data/india/now.json has no source ' + k); return; }
      c.items.forEach(function (it) {
        if (seen[it.name + it.url]) return;
        seen[it.name + it.url] = 1;
        li.push('<li><a href="' + E(it.url) + '" rel="noopener">' + E(it.name) + '</a>' +
          (it.quote ? '<blockquote>' + E(it.quote) + '</blockquote>' : '') + '</li>');
      });
      // the bench's remarks were made at a hearing; any other item is an
      // order, a judgment or a report
      if (c.disputes) li.push('<li lang="' + E(L.lang) + '" dir="auto"><a href="' + root + E(c.disputes) + '">' + (k === 'c_bench' ? L('The hearing, on the protests and disputes page') : L('The entry on the protests and disputes page')) + '</a></li>');
    });
    (extra || []).forEach(function (it) { li.push('<li><a href="' + E(it.url) + '" rel="noopener">' + E(it.name) + '</a></li>'); });
    return li.length ? '<details class="hsrc"><summary>' + L('Where this comes from') + '</summary><ul lang="en" dir="ltr">' + li.join('') + '</ul></details>' : '';
  }
  function sec(id, h, body, keys, extra) {
    return body ? '<h2 id="' + id + '">' + h + '</h2>' + body + src(keys || [], extra) : '';
  }
  // the schedule steps and press report the dates come from, as the box names them
  function steps(r) {
    var out = (r && r.src || []).filter(function (st) { return st.src; }).map(function (st) { return { name: st.label, url: st.src }; });
    if (r && r.rep) out.push({ name: r.rep.outlet + ', ' + D(r.rep.date), url: r.rep.url });
    return out;
  }

  function draw(d) {
    var P = d[0], S = {}, X = d[2], pg = X.pages[name], T = SIR.owin.today;
    C = X.cite;
    d[1].states.forEach(function (s) { S[s.state] = s; });
    // the summary revision's draft rolls (scripts/build_ssr_draft.py), by state
    var G = {};
    if (d[3]) d[3].states.forEach(function (g) { G[g.state] = g; });
    if (!pg) throw new Error('data/india/now.json has no page for ' + name);
    var s = E(name), r = SIR.owin.stage(P, S, name, T);
    var sc = P.schedules.filter(function (x) { return x.state === name; })[0];
    var decl = pg.phase === 'III' ? 'c_decl_III' : pg.phase === 'II' ? 'c_decl_II' : null;
    var kind = !r ? 'nodraft' : r.k === 'open' ? 'open' : r.k === 'closed' ? 'closed' : 'final';
    document.getElementById('nowH').textContent = L('What to do now in {s}', { s: name });
    var box = document.getElementById('nowBox');
    if (r) {
      box.className = 'owin ' + r.k;
      box.setAttribute('aria-label', L('Claims and objections'));
      box.innerHTML = SIR.owin.html(r, P, G);
      box.hidden = false;
    }
    var ceo = pg.ceo.length ? '<h3 id="the-chief-electoral-officer">' + L('The Chief Electoral Officer of {s}', { s: s }) + '</h3><ul class="nowlinks">' +
      pg.ceo.map(function (c) {
        return '<li><a href="' + E(c[1]) + '" rel="noopener">' + (c[0] === 'x' ? L('The Chief Electoral Officer\'s account on X') : L('The Chief Electoral Officer\'s website')) + '</a></li>';
      }).join('') + '</ul>' : '';
    var out = [], short = [];
    // who may still be added, and when the Act stops it (section 23(3))
    var tenDays = L('The Commission has said that an application can be submitted up to ten days before the last date for filing nominations for an election.'),
      s233 = L('Under section 23(3) of the Representation of the People Act, 1950, no direction to include a name in the roll of a constituency can be given after the last date for making nominations for an election in that constituency, or in the parliamentary constituency that contains it, and before that election is completed.'),
      addAfter = L('After the revision, Form 6 can still be filed at any time under continuous updation.') + ' ' + tenDays + ' ' + s233;

    // the Commission's letter of 6 November 2026 to seven states: electors
    // left off the draft as absent, shifted, dead or duplicate have one more
    // opportunity to submit the enumeration form, as the Commission's letter sets out
    var mv = pg.asdd_moved && C[pg.asdd_moved.cite] ? pg.asdd_moved : null;
    // the outlets that reported the order, as build_now.py checked them
    // against the step it cites, each a sentence of its own to translate
    var BY = {
      'The Tribune and The Indian Express': L('The Tribune and The Indian Express'),
      'The Times of India and Telangana Today': L('The Times of India and Telangana Today'),
      'the Chief Electoral Officer': L('the Chief Electoral Officer')
    };
    var mvBy = mv ? (BY[mv.by] || E(mv.by)) : '';
    var asdd = pg.asdd && C[pg.asdd] ? sec('marked-absent-shifted-dead-or-duplicate', L('If you were left off the draft as absent, shifted, dead or duplicate'),
      p(L('The Commission\'s letter of {d} to the Chief Electoral Officers of seven states, {s} among them, gives one more opportunity to electors who were issued an enumeration form but were left off the draft roll because they were marked absent, shifted, dead or duplicate. The lists of these electors, booth by booth and with the probable reason each was left off, are to be put up again at the polling stations, panchayat bhawans and urban local body offices and on the Chief Electoral Officer\'s website.', { d: D(C[pg.asdd].date), s: s })) +
      p(L('If you still live at the same address, submit the enumeration form with a statement of why it was not submitted earlier, to the registration officer, the assistant registration officer or the booth level officer, or online on ECINet with an e-sign. If you have moved within the state, you need not file Form 8. Submit the enumeration form with a statement of your new address and Assembly constituency and proof of address to the registration officer or the assistant registration officer of the constituency you have moved to. For a homeless elector with no address document, the booth level officer\'s field verification report serves as proof of residence.')) +
      p(L('The form can be downloaded and filled on the Commission\'s website or the ECINet app with the EPIC number you held before your name was left off. The registration officer examines each form under rule 21(1) of the Registration of Electors Rules, 1960, checking eligibility and ordinary residence, and a form accepted is kept apart for the final roll with your earlier EPIC number. If you have already filed Form 6 during the revision, you need not submit the enumeration form.')) +
      // the Commission's letter of 17 November 2026: the dates for these forms
      (pg.asdd_dates && C[pg.asdd_dates] ? p(L('The Commission\'s letter of {d}, as Hindustan Times reported it, set 18 to 30 November for handing out and collecting these forms and 10 December for deciding them.', { d: D(C[pg.asdd_dates].date) })) : '') +
      // a state's own later dates for these forms: Delhi's by the
      // Commission's order of 30 November 2026, Telangana's by its letter of
      // 1 December, which left the day for deciding them as it was. The
      // "kept" sentence says "decision", because no report on Telangana's
      // calls the under secretary's communication of 1 December an order
      // a step resting on the Commission's own letter, with no outlet
      // between it and the reader (build_now.py allows "by" to be empty
      // only then), says so and names no one
      (mv && !mv.by ? p((mv.kept
        ? L('The Commission\'s letter of {d} moved the last day for handing out and collecting these forms in {s} to {u}, and kept {x} as the day for deciding them.', { d: D(C[mv.cite].date), s: s, u: D(mv.until), x: D(mv.decided) })
        : L('The Commission\'s letter of {d} moved the last day for handing out and collecting these forms in {s} to {u}, and the day for deciding them to {x}.', { d: D(C[mv.cite].date), s: s, u: D(mv.until), x: D(mv.decided) }))) :
      mv ? p((mv.kept
        ? L('The Commission\'s decision of {d}, as {o} reported it, moved the last day for handing out and collecting these forms in {s} to {u}, and kept {x} as the day for deciding them.', { d: D(C[mv.cite].date), o: mvBy, s: s, u: D(mv.until), x: D(mv.decided) })
        : L('The Commission\'s order of {d}, as {o} reported it, moved the last day for handing out and collecting these forms in {s} to {u}, and the day for deciding them to {x}.', { d: D(C[mv.cite].date), o: mvBy, s: s, u: D(mv.until), x: D(mv.decided) }))) : '') +
      // Delhi: the Chief Electoral Officer's press note of 17 November 2026
      (pg.asdd_local && C[pg.asdd_local] ? p(L('The Chief Electoral Officer\'s press note of {d} says the lists are also on the websites of the Chief Electoral Officer and the District Election Officers and with the booth level officers, and the form can be had from the booth level officer in person or by WhatsApp, SMS or email. An elector at the same address attaches Annexure B, giving the reason the form was not submitted earlier, and an elector who has moved within {s} attaches Annexure C, giving the new address and Assembly constituency.', { d: D(C[pg.asdd_local].date), s: s })) : ''),
      [pg.asdd, pg.asdd_dates, mv ? mv.cite : null, pg.asdd_local]) : '';
    // the dates for these forms in the short list: a state's own later dates
    // where the Commission moved them, else the letter of 17 November
    // "decision" where the day for deciding them was kept, as in the
    // paragraph above
    var mvA = mv ? { d: D(C[mv.cite].date), s: s, u: D(mv.until), x: D(mv.decided) } : null;
    var asddWhen = mv ? (T <= mv.until
        ? (mv.kept
          ? L('Under the Commission\'s decision of {d}, those forms can be handed out and collected in {s} until {u} and are to be decided by {x}.', mvA)
          : L('Under the Commission\'s order of {d}, those forms can be handed out and collected in {s} until {u} and are to be decided by {x}.', mvA))
        : (mv.kept
          ? L('Under the Commission\'s decision of {d}, the last day for handing out and collecting those forms in {s} was {u}, and the day for deciding them {x}.', mvA)
          : L('Under the Commission\'s order of {d}, the last day for handing out and collecting those forms in {s} was {u}, and the day for deciding them {x}.', mvA)))
      : pg.asdd_dates && C[pg.asdd_dates] ? L('Those forms are to be handed out and collected from 18 to 30 November and decided by 10 December.') : '';
    if (kind === 'open') {
      out.push(sec('check-the-draft-roll', L('Check whether your name is on the draft roll'),
        p(L('In the second phase of the revision, the Election Commission said in its release of {d} that after the draft, the lists of electors marked absent, shifted, dead or duplicate would be put on the district and Chief Electoral Officer websites, searchable by EPIC number, the number on the voter identity card.', { d: D(C.c_lists.date) })) +
        p(L('Under the Commission\'s order of {d}, the registration officer is to put up the list of claims and objections received on the office notice board every working day, and the list is also to go on the Chief Electoral Officer\'s website.', { d: D(C.c_listed_daily.date) })) + ceo,
        ['c_lists', 'c_listed_daily']));
      var off = p(L('The Commission\'s order of {d} lets an elector whose enumeration form was not handed in on time file Form 6, with the declaration that goes with it, during the period for claims and objections.', { d: D(C.c_form6_late.date) }));
      if (decl === 'c_decl_III') off += p(L('For this phase of the revision, the Commission\'s letter of {d} keeps the same declaration, Annexure IV, with Form 6. It lets you link to your own or a relative\'s entry in the roll of the state\'s last intensive revision.', { d: D(C.c_decl_III.date) }));
      if (decl === 'c_decl_II') off += p(L('For this phase of the revision, the Commission\'s letter of {d} set the declaration, Annexure IV. It asks for your own or a relative\'s entry in the roll of the last intensive revision.', { d: D(C.c_decl_II.date) }));
      off += (C.c_form6_clar ? p(L('The Commission\'s letter of {d} says that an elector whose name is not in the draft roll has to seek inclusion afresh during the revision or afterwards, whether or not the elector was enrolled before, and that a Form 6 filed for this is not, by itself, false merely because the elector was enrolled before. It says no registration officer is to start action under section 31 of the Representation of the People Act, 1950 against such an elector only because the elector was on an earlier roll and filed Form 6, provided the elector is not enrolled in any other constituency and the declaration is otherwise in accordance with law.', { d: D(C.c_form6_clar.date) })) : '');
      off += p(L('Get Form 6 from the booth level officer, the registration officer\'s office, voters.eci.gov.in or the ECINet app. Hand it to the booth level officer or the registration officer, or file it online, and keep the reference number.'));
      out.push(sec('left-off-the-draft', L('If you were on the roll before the revision and are not on the draft'), off, ['c_form6_late', 'c_h_form6_sir', decl, 'c_form6_clar', 'c_h_get_form6']));
      if (asdd) out.push(asdd);
      if (pg.bench && C[pg.bench]) {
        out.push('<h3 id="what-the-supreme-court-bench-said">' + L('What the Supreme Court bench said on {d}', { d: D(C[pg.bench].date) }) + '</h3>' +
          p(L('At its hearing of {d} on the petition about Delhi\'s revision, the Supreme Court bench said that an elector left off the draft who had only been away for a time should be allowed to submit the enumeration form, and that one who had moved to another address in Delhi should be allowed Form 8, as The Indian Express reported. These were remarks made at the hearing, and no written order was reported.', { d: D(C[pg.bench].date) })) +
          src([pg.bench]));
      }
      out.push(sec('applying-for-the-first-time', L('If you are applying for the first time'),
        p(L('A person who has never been on the roll applies on Form 6, the application to be added to the roll. During the revision it goes with the same declaration.')), ['c_h_get_form6', decl]));
      out.push(sec('objecting-to-a-name', L('To object to a name on the roll'),
        p(L('Form 7 is the form for objecting to a name on the roll, or to a name proposed to be added. No entry can be deleted from the draft without an inquiry and a fair and reasonable chance for the person to be heard, and the registration officer has to pass a written order with reasons.')), ['c_h_form7']));
      // Delhi: what the Commission's directive of 9 October and the North
      // East Delhi District Election Officer said of Form 7, as The Hindu
      // reported them
      if (pg.form7 && C[pg.form7[0]] && C[pg.form7[1]]) {
        var f7 = C[pg.form7[0]], f7v = C[pg.form7[1]];
        out.push('<h3 id="a-form-7-against-you-or-in-your-name">' + L('If a Form 7 has been filed against your name, or in your name') + '</h3>' +
          p(L('If someone has objected to your name on Form 7, you should get a notice with the date, time and place of the hearing. Take your documents, and ask for the registration officer\'s decision in writing, because an appeal needs it.')) +
          p(L('The Commission\'s directive of 9 October 2026, as The Hindu quoted it on {d}, says that a registration officer who finds a Form 7 complaint false or fabricated shall act under the Representation of the People Act against an applicant who knowingly made a false statement in it. The paper reports that the same directive capped at ten the Form 7 applications one elector may file in the whole period of claims and objections.', { d: D(f7.date) })) +
          p(L('In Mustafabad, the office of the North East Delhi District Election Officer said on {d} that election officers would visit every elector against whom a Form 7 had been filed, to check the claim before any name is deleted, and that it would act under the rules against objectors whose claims were found false or mischievous, as The Hindu reported.', { d: D(f7v.date) })) +
          p(L('The Hindu counted the Form 7 applications in Mustafabad from the Chief Electoral Officer\'s public list of applications. It reported on {d} that 20 people registered with the Commission as the BJP\'s booth level agents were named as objectors in 787 of the 1,021 applications filed there, and that 16 of the 20 said they had not filed or signed any of the forms. One of them said the registration officer\'s office had called him on 3 November about the objections.', { d: D(f7.date) })) +
          src(['c_h_hearing', 'c_h_form7', 'c_h_appeal', pg.form7[0], pg.form7[1]]));
      }
      out.push(sec('correcting-an-entry', L('To correct an entry, or after a move'),
        p(L('Form 8 is for a mistake in your own entry and for a change of address within the state.')) +
        (decl === 'c_decl_III' ? p(L('Under the Commission\'s letter of {d}, anyone moving in from another state files Form 8 with the same declaration.', { d: D(C.c_decl_III.date) })) : ''),
        ['c_h_get_form6', decl === 'c_decl_III' ? decl : null]));
      if (decl) {
        out.push(sec('documents', L('Documents'),
          p(L('Documents are asked for when the registration officer sends a notice because the details in the declaration are missing or do not match.')) +
          p(L('The Commission\'s letter of {d} gives an indicative list of the documents accepted, and says the list is not exhaustive.', { d: D(C[decl].date) })), ['c_decl_II', decl]));
      }
      out.push(sec('the-deadline', L('The deadline'),
        p(L('The last day for claims and objections in {s} is {c}.', { s: s, c: D(r.c1) }) + (r.rep && r.rep.claims_end === r.c1 ? ' ' + L('That date is as {o} reported on {r}.', { o: E(r.rep.outlet) + (/,/.test(r.rep.outlet) ? ',' : ''), r: D(r.rep.date) }) : '')) +
        p(addAfter),
        ['c_h_anytime'], steps(r)));
      short = [L('Claims and objections in {s} are open until {c}.', { s: s, c: D(r.c1) }),
        L('Until that day an elector left off the draft can ask on Form 6 to be put back, an elector can object to a name on Form 7, and an entry can be corrected on Form 8.'),
        pg.bench && C[pg.bench] ? L('On {d} the Supreme Court bench said at a hearing that Delhi electors left off the draft who had only been away for a time should be allowed to submit the enumeration form, and those who had moved within Delhi should be allowed Form 8. No written order was reported.', { d: D(C[pg.bench].date) }) : '',
        pg.asdd && C[pg.asdd] ? L('Under the Commission\'s letter of {d}, an elector left off the draft as absent, shifted, dead or duplicate has one more opportunity to submit the enumeration form.', { d: D(C[pg.asdd].date) }) : '',
        asddWhen,
        L('The voter helpline is {a}, and the free legal aid helpline is {b}.', { a: tel('1950'), b: tel('15100') })];
    } else if (kind === 'closed') {
      if (asdd) out.push(asdd);
      out.push(sec('what-a-notice-is', L('What a notice is'),
        p(L('An elector who is on the draft roll can still be sent a notice to show that the entry is right. Notices go to electors who could not be linked to the roll of the last intensive revision, which is the no-mapping list, and to those whose link showed a discrepancy, which is the logical discrepancy list. An elector can be on both lists.')) +
        (decl === 'c_decl_III' ? p(L('The Commission\'s order of {d} said that the lists of those sent notices were to be published.', { d: D(C.c_notices_III.date) })) : '') +
        p('<a href="' + root + 'about-the-data/#notices">' + L('Notices, in About the data') + '</a>'),
        decl === 'c_decl_III' ? ['c_notices_III', 'c_decl_III'] : []));
      out.push(sec('the-hearing', L('The hearing'),
        p(L('The Commission said on {d} that booth level officers would collect at home the documents of electors sent a notice for no mapping or a discrepancy, and upload them for the registration officer, so that these electors need not come to the office. A hearing would be held only in exceptional cases, as the registration officer decides, preferably online, and a family member the elector authorises could attend.', { d: D(C.c_docs_home.date) })) +
        p(L('If someone has objected to your name on Form 7, you should get a notice with the date, time and place of the hearing. Take your documents, and ask for the registration officer\'s decision in writing, because an appeal needs it.')) +
        p(L('No entry can be deleted from the draft without an inquiry and a fair and reasonable chance for the person to be heard.')),
        ['c_docs_home', 'c_h_hearing', 'c_h_form7']));
      out.push(sec('what-comes-next', L('What comes next'),
        p(L('A decision of the registration officer on your name can be appealed, first to the District Magistrate and then to the state\'s Chief Electoral Officer.')) +
        p(L('Once the revision is over in the state, an elector who is not on the final roll can still apply on Form 6 at any time under continuous updation.')) +
        p('<a href="' + root + 'help/#appeal">' + L('How to appeal, step by step') + '</a>'),
        ['c_h_appeal', 'c_h_anytime'], steps(r)));
      short = [r.c1 && r.c1 < T ? L('Claims and objections in {s} closed on {c}.', { s: s, c: D(r.c1) }) : '',
        r.n1 ? (r.n1 >= T ? L('Notices are being heard and decided until {n}.', { n: D(r.n1) }) : L('Notices were to be heard and decided by {n}.', { n: D(r.n1) })) : '',
        r.f ? (r.rep ? L('The final roll is due on {f}, as {o} reported on {r}.', { f: D(r.f), o: E(r.rep.outlet) + (/,/.test(r.rep.outlet) ? ',' : ''), r: D(r.rep.date) }) : L('The final roll is due on {f}.', { f: D(r.f) })) : '',
        pg.asdd && C[pg.asdd] ? L('Under the Commission\'s letter of {d}, an elector left off the draft as absent, shifted, dead or duplicate has one more opportunity to submit the enumeration form.', { d: D(C[pg.asdd].date) }) : '',
        asddWhen,
        L('Once the revision is over in the state, an elector who is not on the final roll can still apply on Form 6 at any time under continuous updation.')];
    } else if (kind === 'final') {
      var fs = S[name] && S[name].final_source;
      var goa = C.c_h_appeal.items.filter(function (it) { return /^CEO Goa/.test(it.name); })[0];
      out.push(sec('the-final-roll', L('The final roll'),
        (r.k === 'final' && fs && fs.url ? p('<a href="' + E(fs.url) + '" rel="noopener">' + (fs.source === 'press' ? L('The final roll, as the press reported it') : L('The final roll, as published')) + '</a>') : '') + ceo));
      // the special summary revision the Commission ordered on 15 October 2026
      // in 17 states and union territories, and in six more on 4 November,
      // staged by its own dates
      var ssrShort = '';
      if (r.ssr && C.c_ssr) {
        // moved: the state's dates come from a later letter than the order
        var moved = r.ssr !== r.ssrOrder;
        // press: the order itself is known only from the press (its ssr block
        // names the outlet), so nothing is said of it beyond what they report,
        // and its own sources are cited in place of the letter of 15 October
        var press = !!r.ssrOrder.ssr.by;
        var q = r.ssr.ssr, sv = { l: D(r.ssr.date), o: D(r.ssrOrder.date), p: E(q.by || ''), s: s, q: D(q.qualifying), d: D(q.draft), c: D(q.claims_end), x: D(q.decided), f: D(q.final) };
        var dr = SIR.owin.draft(G[name], T);
        // the special campaign days (data/india/raw/ssr_campaign.json), where a source gives them
        var cg = G[name] && G[name].campaign, camp = '';
        if (cg) {
          var dd = cg.days.map(D), dl = dd.length > 1 ? dd.slice(0, -1).join(', ') + L(' and ') + dd[dd.length - 1] : dd[0];
          var cv = { d: dl, o: E(cg.by || ''), x: E(cg.district || '') };
          camp = cg.scope === 'district' ? L('In {x} district, the special campaign days, when booth level officers are to sit at the polling stations to take claims and objections, are {d}, as {o} reported.', cv)
            : cg.press ? L('The special campaign days, when booth level officers are to sit at the polling stations to take claims and objections, are {d}, as {o} reported.', cv)
            : L('The special campaign days, when booth level officers are to sit at the polling stations to take claims and objections, are {d}.', cv);
        }
        // postponed with no new dates: the postponement stands in place of the dates
        var ssrStage = r.post ? 'postponed' : T < q.draft ? 'before' : T <= q.claims_end ? 'open' : T < q.final ? 'closed' : 'after';
        var ssrNow = ssrStage === 'postponed' ? SIR.owin.postponed(r)
          : ssrStage === 'before' ? L('The draft roll is to be published on {d}, claims and objections taken until {c} and decided by {x}, and the final roll published on {f}.', sv)
          : ssrStage === 'open' ? L('The draft roll was to be published on {d}. Claims and objections are open until {c}, to be decided by {x}, and the final roll is to be published on {f}.', sv)
          : ssrStage === 'closed' ? (T <= q.decided ? L('Claims and objections closed on {c}. They are to be decided by {x}, and the final roll is to be published on {f}.', sv)
            : L('Claims and objections closed on {c} and were to be decided by {x}. The final roll is to be published on {f}.', sv))
          : L('The final roll of the summary revision was to be published on {f}.', sv);
        out.push(sec('the-summary-revision', L('The special summary revision'),
          p((moved && !r.post
            ? L('The Commission\'s letter of {l} ordered a special summary revision of the roll in {s}, under section 21 of the Representation of the People Act, 1950, with {q} as the qualifying date.', { l: sv.o, s: s, q: sv.q }) + ' ' +
              (q.undated ? L('The Commission later revised the dates in {s}, as {p} reported on {l}.', sv) : L('A later letter of the Commission, dated {l}, set the dates in {s}, as {p} reported it.', sv))
            : L('The Commission\'s letter of {l} ordered a special summary revision of the roll in {s}, under section 21 of the Representation of the People Act, 1950, with {q} as the qualifying date.', { l: sv.o, s: s, q: sv.q })) + ' ' + ssrNow +
            (press && (!moved || r.post) ? ' ' + L('These dates are as reported by {o}.', { o: E(r.ssrOrder.ssr.by) }) : '')) +
          (dr ? p(dr.p + ' <a href="' + root + 'india/summary-revision/">' + L('The draft roll in every state, with a note on each figure') + '</a>') : '') +
          (camp && (ssrStage === 'before' || ssrStage === 'open') ? p(camp) : '') +
          (ssrStage === 'before' || ssrStage === 'open' ? p(L('Outside the intensive revision, the forms of the Registration of Electors Rules, 1960 are used. Form 6 is the application to be added to the roll, Form 7 the objection to a name and Form 8 the correction of an entry.')) +
            p(moved ? L('The letter of {o} lets claims with 1 April, 1 July or 1 October 2027 as the qualifying date be made in advance.', sv)
              : L('The letter lets claims with 1 April, 1 July or 1 October 2027 as the qualifying date be made in advance.')) : '') +
          (press ? '' : p(moved ? L('Under the letter of {o}, no claim may be refused, and no name deleted, because a person cannot give an Aadhaar number.', sv)
            : L('Under the letter, no claim may be refused, and no name deleted, because a person cannot give an Aadhaar number.'))),
          (press ? [] : ['c_ssr']).concat(ssrStage === 'before' || ssrStage === 'open' ? ['c_h_rules'] : []),
          // a later letter that moved this state's dates is cited beside the
          // order, and an order known from the press is cited by its reports
          (r.post ? r.post.src.map(function (x) { return { name: x.name, url: x.url }; }) : []).concat(!r.post && (moved || press) ? r.ssr.src.map(function (x) { return { name: x.name, url: x.url }; }) : []).concat(dr && G[name].draft ? [{ name: G[name].draft.press ? G[name].draft.site + ', the draft roll' : 'The draft roll, as published', url: G[name].draft.url }] : []).concat(camp ? [{ name: cg.source, url: cg.url }] : [])));
        ssrShort = (ssrStage === 'open' ? L('In the special summary revision, claims and objections in {s} are open until {c}.', sv)
          : L('The Commission has ordered a special summary revision of the roll in {s}.', sv) + ' ' + ssrNow) +
          (q.by && !r.post ? ' ' + L('These dates are as reported by {o}.', { o: E(q.by) }) : '') + (dr ? ' ' + dr.p : '');
      }
      out.push(sec('appealing-a-decision', L('Appealing a decision'),
        p(L('If the registration officer\'s decision on your name goes against you, you can appeal to the District Magistrate under section 24(a) of the Representation of the People Act, 1950, read with rule 27 of the Registration of Electors Rules, 1960. The note of Goa\'s Chief Electoral Officer on that state\'s final roll, of {g}, gives 15 days from the registration officer\'s decision for this first appeal.', { g: D(goa.date) })) +
        p(L('If the District Magistrate\'s order also goes against you, a second appeal lies to the state\'s Chief Electoral Officer under section 24(b), within 30 days of the District Magistrate\'s order, under the Commission\'s order of {d}.', { d: D(C.c_h_appeal_order.date) })) +
        p(L('Under rule 27, the appeal is a memorandum you sign, with a copy of the order appealed from and a fee of five rupees. Keep copies and receipts of everything you hand in.')),
        ['c_h_appeal', 'c_h_appeal_order']));
      // West Bengal: the judicial officers' orders are appealed to tribunals
      if (pg.tribunal && C.c_wb_tribunal && C.c_wb_pending) {
        out.push('<h3 id="the-appellate-tribunals">' + L('Appeals to the tribunals in {s}', { s: s }) + '</h3>' +
          p(L('In West Bengal, the Supreme Court assigned judicial officers to decide the objections in the revision. Its order of {d} says that the orders passed by the judicial officers will not be subjected to appeal before any executive or administrative officer, and it provided for former Chief Justices and judges of the High Court to be notified as appellate tribunals. The appeals it named are those of persons whose claims for inclusion the judicial officers rejected.', { d: D(C.c_wb_tribunal.date) })) +
          p(L('Its order of {d} said that the mere pendency of an appeal before the tribunals does not entitle the person excluded to vote.', { d: D(C.c_wb_pending.date) })) +
          src(['c_wb_tribunal', 'c_wb_pending']));
      }
      out.push(sec('not-on-the-final-roll', L('If you are not on the final roll'),
        p(L('A person who is no longer on the roll applies again on Form 6 as a new elector, as paragraph 14.7.4.1 of the Commission\'s Manual on Electoral Rolls says. Section 23(1) of the Representation of the People Act, 1950 lets anyone whose name is not on the roll apply to be added.')) +
        p(L('An elector who is not on the final roll can still apply on Form 6 at any time under continuous updation.') + ' ' + tenDays + ' ' + s233) +
        (C.c_form6_clar ? p(L('The Commission\'s letter of {d} says that an elector whose name is not in the draft roll has to seek inclusion afresh during the revision or afterwards, whether or not the elector was enrolled before, and that a Form 6 filed for this is not, by itself, false merely because the elector was enrolled before. It says no registration officer is to start action under section 31 of the Representation of the People Act, 1950 against such an elector only because the elector was on an earlier roll and filed Form 6, provided the elector is not enrolled in any other constituency and the declaration is otherwise in accordance with law.', { d: D(C.c_form6_clar.date) })) : '') +
        p(L('In its letter of {d}, the Commission told booth level officers to compare the roll from before the revision with the present one, list the electors missing from it, and help those still eligible fill in Form 6.', { d: D(C.c_h_drive.date) })) +
        p('<a href="' + root + 'help/#form6">' + L('What the ordinary Form 6 asks an applicant to declare') + '</a>'),
        ['c_h_reapply', 'c_h_anytime', 'c_form6_clar', 'c_h_drive', 'c_h_drive_form6']));
      short = [r.k === 'final' ? (r.pub ? L('The final roll was published on {d}.', { d: D(r.pub) }) : L('The final roll has been published.'))
        : L('The final roll was due on {f}. When these dates were last checked, on {a}, it had not been found published.', { f: D(r.f), a: D(P.as_of) }),
        L('A decision on your name can be appealed to the District Magistrate within 15 days, and then to the Chief Electoral Officer within 30 days of the District Magistrate\'s order.'),
        pg.tribunal && C.c_wb_tribunal ? L('In West Bengal, an order of the judicial officers the Supreme Court assigned to the revision is appealed to the appellate tribunals of former judges.') : '',
        L('An elector who is not on the final roll can still apply on Form 6 at any time under continuous updation.'),
        ssrShort];
    } else {
      var rows = '', srcs = [];
      if (sc) {
        var last = function (k) { return sc.steps.slice().reverse().filter(function (st) { return st[k]; })[0]; };
        [['enum', L('House-to-house enumeration')], ['draft', L('Draft roll')], ['claims', L('Claims and objections')], ['notice', L('Notices heard and decided')], ['final', L('Final roll')]].forEach(function (f) {
          var st = last(f[0]);
          if (!st) return;
          var v = st[f[0]];
          rows += '<tr><th scope="row" class="l">' + f[1] + '</th><td class="l">' + (typeof v === 'string' ? D(v) : L('{a} to {b}', { a: D(v[0]), b: D(v[1]) })) + '</td><td class="l" lang="en">' + E(st.label) + '</td></tr>';
          if (st.src && srcs.every(function (x) { return x.url !== st.src; })) srcs.push({ name: st.label, url: st.src });
        });
        // a later draft or final date the press reported, as the box and the
        // line under the kicker take it, marked as reported
        var rep = (P.reported_dates || []).filter(function (x) { return x.state === name; })
          .sort(function (a, b) { return a.date < b.date ? -1 : a.date > b.date ? 1 : 0; }).pop();
        if (rep) {
          [['draft', L('Draft roll')], ['final', L('Final roll')]].forEach(function (f) {
            if (!rep[f[0]]) return;
            rows += '<tr><th scope="row" class="l">' + f[1] + '</th><td class="l">' + L('{d}, as reported', { d: D(rep[f[0]]) }) + '</td><td class="l" lang="en">' + E(rep.outlet) + ', ' + D(rep.date) + '</td></tr>';
          });
          srcs.push({ name: rep.outlet + ', ' + D(rep.date), url: rep.url });
        }
      }
      out.push(sec('the-dates-on-record', L('The dates on record'),
        p(sc ? L('No draft roll of the revision in {s} is on record yet. The latest schedule on record sets these dates.', { s: s }) : L('No schedule for the revision in {s} is on record.', { s: s })) +
        (rows ? '<div class="twrap" tabindex="0" role="region" aria-label="' + E(L('The dates on record')) + '"><table><thead><tr><th scope="col" class="l">' + L('Step') + '</th><th scope="col" class="l">' + L('Date') + '</th><th scope="col" class="l">' + L('Set by') + '</th></tr></thead><tbody>' + rows + '</tbody></table></div>' : ''),
        [], srcs));
      short = [L('No draft roll of the revision in {s} is on record yet.', { s: s })];
    }

    // Goa: the High Court's judgment of 5 November 2026 on Form 8 during a
    // revision, given in one family's case (the disputes page, court-63)
    if (pg.form8 && C[pg.form8]) {
      var g8 = C[pg.form8];
      out.push(sec('if-you-moved-house', L('If you moved house within your constituency'),
        p(L('On {d} the Bombay High Court at Goa held that section 22 of the Representation of the People Act, 1950 and rule 13 of the Registration of Electors Rules, 1960, under which an elector who has moved within a constituency asks on Form 8 for the entry to be shifted, stay in force while a revision of the roll is under way, whether the revision is intensive or summary. It held that a registration officer who receives Form 8 is bound to decide it.', { d: D(g8.date) })) +
        p(L('The court held that an elector who had moved within the same constituency and filed Form 8 was not a new voter, and that the Form 8 could not be rejected on the ground that the elector should file Form 6 as a new voter. It also held that the registration officer had to give the elector a hearing before rejecting the Form 8.')) +
        p(L('This is a judgment of the High Court, given in the case of one family. It binds registration officers in Maharashtra, Goa, and Dadra and Nagar Haveli and Daman and Diu, which the Bombay High Court covers. In other states an elector can cite it, and registration officers there are not bound by it. The Election Commission asked the court to stay it for at least two weeks so that it could challenge the judgment in the Supreme Court, and the court refused.')),
        [pg.form8]));
      short.push(L('On {d} the Bombay High Court at Goa held, in one family\'s case, that a registration officer must decide a Form 8 filed by an elector who moved within the constituency while a revision is under way, and cannot reject it because Form 6 should have been filed.', { d: D(g8.date) }));
    }
    if (pg.form7 && C[pg.form7[0]] && kind === 'open') {
      short.push(L('The Commission\'s directive of 9 October 2026, as The Hindu quotes it, says that a registration officer who finds a Form 7 complaint false or fabricated shall act against the applicant.'));
    }

    // the state's own figures
    var nt = pg.notices, fig = '';
    if (nt) {
      var row = function (label, x, n, date) {
        if (n == null) return '';
        return '<tr><th scope="row" class="l">' + label + '</th><td>' + N(n) + (x && x.rounded ? '*' : '') + '</td><td class="l">' + (date ? D(date) : '') + '</td><td class="l">' +
          (x && x.url ? '<a href="' + E(x.url) + '" rel="noopener">' + (x.kind === 'primary' ? L('Document') : L('Press report')) + '</a>' : '') + '</td></tr>';
      };
      var lists = { url: nt.lists_url, kind: nt.lists_url === nt.url ? nt.kind : 'press' };
      fig += '<div class="twrap" tabindex="0" role="region" aria-label="' + E(L('Notices in {s}', { s: name })) + '"><table><thead><tr><th scope="col" class="l">' + L('Notices in {s}', { s: s }) + '</th><th scope="col">' + L('Count') + '</th><th scope="col" class="l">' + L('As of') + '</th><th scope="col" class="l">' + L('Source') + '</th></tr></thead><tbody>' +
        row(L('Notices sent'), nt, nt.n, nt.date) +
        row(L('On the no-mapping list'), lists, nt.no_mapping, nt.lists_url === nt.url ? nt.date : nt.lists_date) +
        row(L('On the logical discrepancy list'), lists, nt.discrepancy, nt.lists_url === nt.url ? nt.date : nt.lists_date) +
        (nt.hearings ? row(L('Notices heard or verified'), nt.hearings, nt.hearings.n, nt.hearings.date) : '') +
        (nt.deleted ? row(L('Deleted after a notice'), nt.deleted, nt.deleted.n, nt.deleted.date) : '') +
        '</tbody></table></div>' +
        '<p class="note">' + L('An asterisk marks a figure published rounded, or as about or over a number. An elector can be on both lists, so the two lists need not add up to the notices sent.') + '</p>';
    } else {
      fig += p(L('No count of the notices sent in {s} is on record.', { s: s }));
    }
    var extra = [];
    if (pg.split) {
      fig += p(L('The Chief Electoral Officer\'s press note gives the names left off as shifted, absent or other in one figure. The Hindu\'s count of {d}, from the Chief Electoral Officer\'s booth-wise lists of names left off, put {a} lakh of them as permanently shifted and {b} lakh as untraceable or absent.', { d: D(pg.split.date), a: pg.split.shifted, b: pg.split.absent }));
      extra.push({ name: pg.split.name, url: pg.split.url });
    }
    fig += p('<a href="' + root + E(pg.overview) + '">' + L('Every figure for {s}, on its overview', { s: E(pg.label) }) + '</a>');
    out.push(sec('the-figures', L('The figures for {s}', { s: s }), fig, [], extra));

    // where to get help, and the state in the courts
    var help = p(L('The voter helpline is {a}, and the toll-free number {b} answers from 8 am to 8 pm. Complaints are recorded on the National Grievance Service Portal, so note the complaint number.', { a: tel('1950'), b: tel('1800-11-1950') })) +
      p(L('The Book-a-Call with BLO feature of the ECINet app puts you in touch with your booth level officer.')) +
      p(L('Under section 12 of the Legal Services Authorities Act, 1987, free legal help is open to members of Scheduled Castes and Scheduled Tribes, victims of trafficking in human beings or begar, women and children, people with disabilities, people in undeserved want such as victims of a mass disaster, ethnic violence, caste atrocity, flood, drought, earthquake or industrial disaster, industrial workers, people in custody, and people whose annual income is below a limit set by the state government, or by the central government for a case in the Supreme Court.')) +
      p(L('Ask at the District Legal Services Authority at the district court, or call {c}.', { c: tel('15100') }));
    if (pg.orgs) help += p('<a href="' + root + 'help/?state=' + encodeURIComponent(name) + '#organisations-that-have-helped-electors">' +
      (pg.orgs === 1 ? L('One organisation that has helped electors in {s}', { s: s }) : L('{k} organisations that have helped electors in {s}', { k: N(pg.orgs), s: s })) + '</a>');
    help += p('<a href="' + root + 'help/">' + L('Every step, with the law or order it rests on') + '</a>');
    out.push(sec('where-to-get-help', L('Where to get help'), help, ['c_h_helpline', 'c_h_legal']));
    if (pg.courts.length) {
      out.push('<h3 id="in-the-courts">' + L('{s} in the courts', { s: s }) + '</h3>' +
        p(L('The protests and disputes page reports each court matter about {s} with its source. Each link opens the matters before one court.', { s: s })) +
        '<ul class="nowlinks">' + pg.courts.map(function (c) {
          return '<li><a href="' + root + 'india/disputes/?state=' + encodeURIComponent(name) + '&amp;court=' + encodeURIComponent(c[0]) + '#courts" lang="en">' + E(c[0]) + '</a> <span class="nsrc">' + (c[1] === 1 ? L('One item') : L('{n} items', { n: N(c[1]) })) + '</span></li>';
        }).join('') + '</ul>');
    }

    document.getElementById('nowBody').innerHTML = out.join('');
    main.setAttribute('data-now-stage', kind);
    if (SIR.anchors) SIR.anchors();
    return {
      qa: [
        [L('What is the difference between a name left off the draft and a name deleted?'),
          L('A name on the roll before the revision whose enumeration form did not come back was left off the draft. A name taken off the roll by an officer\'s order after the draft, on an objection in Form 7 or on the officer\'s own motion, is deleted, and that order can be appealed. <a href="{u}">Words we use</a> sets out the difference.', { u: root + 'about-the-data/#words-we-use' })],
        [L('Can a name be added after the revision is over?'),
          addAfter],
        [L('Where are the steps set out in full?'),
          L('<a href="{u}">Left off the roll? What to do</a> sets out each step with the law or order it rests on, and lists organisations that have helped electors.', { u: root + 'help/' })]
      ],
      short: { faq: [short, L('These steps are general information drawn from the law and the Election Commission\'s orders, and they are not legal advice on any one case. The registration officer, the Chief Electoral Officer and the District Legal Services Authority can say how a step works in {s}.', { s: s })] }
    };
  }

  SIR.faq('now', 'help/', function () { return ready.then(draw); });
})();
