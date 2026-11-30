// Settings for the documentation reader at /docs/. Docsify reads the
// Markdown in docs/ in the browser, so the guide is the same files the
// repository holds. This file is separate from the page because the site's
// security policy runs no inline script.
(function () {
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
      '/.*/_sidebar.md': '/_sidebar.md'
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
    // the page's language and direction, so Urdu reads right to left and a
    // screen reader uses the right voice
    plugins: [function (hook, vm) {
      hook.doneEach(function () {
        var m = /^\/(hi|ur|bn|ta|te)\//.exec(vm.route.path), lang = m ? m[1] : 'en';
        var sec = document.querySelector('.markdown-section');
        if (sec) { sec.setAttribute('lang', lang); sec.setAttribute('dir', lang === 'ur' ? 'rtl' : 'ltr'); }
        document.documentElement.setAttribute('lang', lang);
      });
    }],
    pagination: { previousText: 'Previous', nextText: 'Next', crossChapter: true, crossChapterText: true }
  };
})();
