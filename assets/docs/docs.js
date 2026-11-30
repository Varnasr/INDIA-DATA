// Settings for the documentation reader at /docs/. Docsify reads the
// Markdown in docs/ in the browser, so the guide is the same files the
// repository holds. This file is separate from the page because the site's
// security policy runs no inline script.
(function () {
  // House of the People's notice for an unread translation, with its sentence
  // on the Constitution, which these pages do not quote, left out
  var NOTICE = {
    hi: 'इस पेज का अंग्रेज़ी से मशीन द्वारा अनुवाद किया गया है, और अभी तक किसी हिंदीभाषी पाठक ने इसे नहीं पढ़ा है। आँकड़े हर भाषा में एक जैसे हैं। उद्धरण अपनी मूल भाषा में ही रखे गए हैं। अगर कोई वाक्य ठीक न लगे, तो अंग्रेज़ी पेज को आधार मानें।',
    ur: 'یہ صفحہ انگریزی سے مشین کے ذریعے ترجمہ کیا گیا ہے، اور ابھی تک کسی اردو داں قاری نے اسے نہیں پڑھا ہے۔ اعداد و شمار ہر زبان میں ایک جیسے ہیں۔ اقتباسات اپنی اصل زبان میں ہی رکھے گئے ہیں۔ اگر کوئی جملہ غلط لگے تو انگریزی صفحے کو معیار مانیں۔',
    bn: 'এই পাতাটি ইংরেজি থেকে যন্ত্রের মাধ্যমে অনুবাদ করা হয়েছে, এবং এখনও কোনও বাংলাভাষী পাঠক এটি পড়েননি। সংখ্যাগুলি সব ভাষায় একই। উদ্ধৃতিগুলি যে ভাষায় লেখা, সেই ভাষাতেই রাখা হয়েছে। কোনও বাক্য ভুল মনে হলে ইংরেজি পাতাটিকেই মানদণ্ড ধরুন।',
    ta: 'இந்தப் பக்கம் ஆங்கிலத்திலிருந்து இயந்திரம் மூலம் மொழிபெயர்க்கப்பட்டது. தமிழைத் தாய்மொழியாகக் கொண்ட எவரும் இதை இன்னும் படித்துப் பார்க்கவில்லை. எல்லா மொழிகளிலும் எண்ணிக்கைகள் ஒன்றே. மேற்கோள்கள் அவை எழுதப்பட்ட மொழியிலேயே உள்ளன. ஏதேனும் ஒரு வாக்கியம் தவறாகத் தோன்றினால், ஆங்கிலப் பக்கமே அடிப்படை.',
    te: 'ఈ పేజీని యంత్రం ఇంగ్లీష్ నుంచి అనువదించింది, తెలుగు మాతృభాషగా ఉన్న ఎవరూ దీనిని ఇంకా చదవలేదు. అంకెలు అన్ని భాషల్లోనూ ఒకటే. ఉల్లేఖనలు అవి రాసిన భాషలోనే ఉంటాయి. ఏదైనా వాక్యం తప్పుగా అనిపిస్తే, ఇంగ్లీష్ పేజీనే ప్రామాణికంగా చూడండి.'
  };
  var READ_EN = { hi: 'यह पेज अंग्रेज़ी में', ur: 'یہ صفحہ انگریزی میں', bn: 'এই পাতাটি ইংরেজিতে', ta: 'இந்தப் பக்கம் ஆங்கிலத்தில்', te: 'ఈ పేజీ ఇంగ్లీష్‌లో' };
  // the theme the reader chose on the rest of the site
  try {
    var t = localStorage.getItem('sir-theme');
    if (t) document.documentElement.setAttribute('data-theme', t);
  } catch (e) {}
  window.$docsify = {
    name: 'Off the Roll documentation',
    nameLink: '#/',
    loadSidebar: true,
    // each language keeps its own table of contents; the English one serves
    // everything else, the maintainers' pages included
    alias: {
      '/hi/.*/_sidebar.md': '/hi/_sidebar.md',
      '/ur/.*/_sidebar.md': '/ur/_sidebar.md',
      '/bn/.*/_sidebar.md': '/bn/_sidebar.md',
      '/ta/.*/_sidebar.md': '/ta/_sidebar.md',
      '/te/.*/_sidebar.md': '/te/_sidebar.md',
      // Docsify applies aliases again to their own result, so the English
      // rule must not match a language's table of contents
      '/(?!(hi|ur|bn|ta|te)/).*/_sidebar.md': '/_sidebar.md'
    },
    relativePath: true,
    subMaxLevel: 2,
    maxLevel: 3,
    auto2top: true,
    homepage: 'README.md',
    externalLinkTarget: '_self',
    search: {
      placeholder: 'Search the documentation',
      noData: 'Nothing found.',
      depth: 3,
      pathNamespaces: ['/hi', '/ur', '/bn', '/ta', '/te']
    },
    // the page's language and direction, the language bar pointing at this
    // same page in every language, and on a translated page the notice that
    // it was translated by machine, as on House of the People
    plugins: [function (hook, vm) {
      function parts() {
        var m = /^\/(hi|ur|bn|ta|te)(\/.*)$/.exec(vm.route.path);
        return m ? { lang: m[1], rest: m[2] } : { lang: 'en', rest: vm.route.path };
      }
      hook.afterEach(function (html) {
        var p = parts();
        if (p.lang === 'en') return html;
        var rest = p.rest === '/' ? '/README' : p.rest;
        return '<p class="docs-notice" role="note">' + NOTICE[p.lang] + ' <a href="#' + rest + '" hreflang="en" lang="en">' + READ_EN[p.lang] + '</a></p>' + html;
      });
      hook.doneEach(function () {
        var p = parts(), rest = p.rest === '/' ? '/README' : p.rest;
        var sec = document.querySelector('.markdown-section');
        if (sec) { sec.setAttribute('lang', p.lang); sec.setAttribute('dir', p.lang === 'ur' ? 'rtl' : 'ltr'); }
        document.documentElement.setAttribute('lang', p.lang);
        [].forEach.call(document.querySelectorAll('.docs-langs a'), function (a) {
          var l = a.getAttribute('hreflang');
          a.setAttribute('href', '#' + (l === 'en' ? '' : '/' + l) + rest);
          if (l === p.lang) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
        });
      });
    }],
    pagination: { previousText: 'Previous', nextText: 'Next', crossChapter: true, crossChapterText: true }
  };
})();
