var SRC = 'https://smehdid.github.io/gas/';
var PAGES = { home: 'home.html', downloads: 'downloads.html' };

function doGet(e) {
  var p = (e && e.parameter && e.parameter.p) || 'home';
  var file = PAGES[p] || PAGES.home;
  var html = UrlFetchApp.fetch(SRC + file + '?t=' + Date.now(), { muteHttpExceptions: true }).getContentText('UTF-8');
  var m = html.match(/<title>([^<]*)<\/title>/);
  return HtmlService.createHtmlOutput(html)
    .setTitle(m ? m[1].replace(/&zwnj;/g, '\u200c') : 'سیدمهدی دکه‌ای')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1, viewport-fit=cover')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}
