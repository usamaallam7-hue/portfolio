/* Screen-reader structure for pages mirrored from Framer (attributes only \u2014 no visual change).
   - text styled as headings gets role="heading" + aria-level (Framer exports them as <p>)
   - content images with an empty alt get a description from the page and section they sit in */
(function () {
  var D = document, done = false;
  var SKIP = /navbar|footer|ticker|marquee|nda|loader/i;
  function skip(e) {
    for (var p = e; p && p !== D.body; p = p.parentElement) {
      if (p.matches('header.nav,#rm-r,#a11y-panel,[aria-hidden="true"]')) return true;
      var n = p.getAttribute && p.getAttribute('data-framer-name'); if (n && SKIP.test(n)) return true;
    }
    return false;
  }
  function txt(e) { return (e.innerText || e.textContent || '').replace(/\s+/g, ' ').trim(); }
  function run() {
    if (done) return; done = true;
    var hasH1 = !!D.querySelector('h1:not(header.nav h1)');
    var heads = [];
    D.querySelectorAll('p.framer-text, div.framer-text').forEach(function (e) {
      if (!e.getClientRects().length || e.closest('h1,h2,h3,h4,h5,h6,[role=heading]') || skip(e)) return;
      var t = txt(e); if (!t || t.length > 90 || !/[A-Za-z\u0600-\u06FF]{3}/.test(t)) return;
      var s = getComputedStyle(e), fs = parseFloat(s.fontSize), w = parseInt(s.fontWeight, 10) || 400;
      var lv = fs >= 40 ? 1 : fs >= 28 ? 2 : (fs >= 21 && w >= 600) ? 3 : 0;
      if (!lv) return;
      if (lv === 1) { if (hasH1) lv = 2; else hasH1 = true; }
      e.setAttribute('role', 'heading'); e.setAttribute('aria-level', String(lv));
      heads.push({ el: e, t: t, lv: lv });
    });
    var title = (heads.find(function (h) { return h.lv === 1; }) || {}).t || (D.title || '').split(/[|\u2013\u2014-]/)[0].trim();
    var all = [].slice.call(D.querySelectorAll('[role=heading],h1,h2,h3'));
    var n = {};
    D.querySelectorAll('img').forEach(function (img) {
      var a = img.getAttribute('alt');
      if (a && a.trim()) return;
      if (skip(img)) return;
      var r = img.getBoundingClientRect(); if (r.width < 240 || r.height < 120) return; /* small = logos/decor, keep empty */
      var sec = '';
      for (var i = all.length - 1; i >= 0; i--) { if (all[i].compareDocumentPosition(img) & Node.DOCUMENT_POSITION_FOLLOWING) { sec = txt(all[i]); break; } }
      var base = title && sec && sec !== title ? title + ' \u2014 ' + sec : (title || sec || 'Project');
      n[base] = (n[base] || 0) + 1;
      img.setAttribute('alt', 'Screens from ' + base + (n[base] > 1 ? ' (' + n[base] + ')' : ''));
    });
  }
  if (D.readyState === 'complete') setTimeout(run, 600); else addEventListener('load', function () { setTimeout(run, 600); });
})();
