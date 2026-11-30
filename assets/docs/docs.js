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
    alias: { '/.*/_sidebar.md': '/_sidebar.md' },
    relativePath: true,
    subMaxLevel: 2,
    maxLevel: 3,
    auto2top: true,
    homepage: 'README.md',
    externalLinkTarget: '_self',
    search: {
      placeholder: 'Search the documentation',
      noData: 'Nothing found.',
      depth: 3
    },
    pagination: { previousText: 'Previous', nextText: 'Next', crossChapter: true, crossChapterText: true }
  };
})();
