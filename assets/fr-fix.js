/* Pages mirrored from Framer: same names/numbers as the rest of the site, and every
   contact button goes to email. Framer stays untouched; this edits the live page. */
(function () {
  var D = document, MAIL = 'mailto:usamaalllam@gmail.com';
  var RULES = [
    [/\bHemaya App Solution\b/g, 'Hemaya Mobile App', null],
    [/\bHemaya App\b/g, 'Hemaya Mobile App', /Hemaya Mobile App/],
    [/\b(?:BOOKOO|Bookoo)\b/g, 'BOOKOO Store Builder', /BOOKOO Store Builder|Bookoo User/i],
    [/\bEng ?[Tt]echno\b/g, 'EngTechno', null],
    [/\bSaas\b/g, 'SaaS', null]
  ];
  function block(n) { var b = n.parentElement && n.parentElement.closest('p,h1,h2,h3,h4,h5,h6,a,li'); return b ? b.textContent : ''; }
  function fixText() {
    var w = D.createTreeWalker(D.body, NodeFilter.SHOW_TEXT), n, list = [];
    while ((n = w.nextNode())) list.push(n);
    list.forEach(function (t) {
      var p = t.parentElement; if (!p || p.closest('script,style,header.nav,#a11y-panel,#rm-r')) return;
      var v = t.nodeValue, o = v;
      RULES.forEach(function (r) {
        r[0].lastIndex = 0; if (!r[0].test(v)) return;
        if (r[2] && r[2].test(block(t))) return;
        r[0].lastIndex = 0; v = v.replace(r[0], r[1]);
      });
      if (v !== o) t.nodeValue = v;
    });
  }
  var TALK = /Let[’']s\s+talk|Book a meeting|Email me/i;
  function fixLinks() {
    D.querySelectorAll('a[href]').forEach(function (a) {
      if (a.closest('header.nav')) return;
      var h = a.getAttribute('href') || '';
      if (/^mailto:/i.test(h) && h !== MAIL) { a.setAttribute('href', MAIL); return; }
      if (/wa\.me|whatsapp/i.test(h) && TALK.test(a.textContent || '')) { a.setAttribute('href', MAIL); a.removeAttribute('target'); a.removeAttribute('rel'); }
    });
  }
  function noArrows() {
    var w = D.createTreeWalker(D.body, NodeFilter.SHOW_TEXT), n, l = [];
    while ((n = w.nextNode())) if (n.nodeValue.trim() === '→' || n.nodeValue.trim() === '←') l.push(n);
    l.forEach(function (t) { var p = t.parentElement; if (p && p.textContent.trim().length === 1) p.style.display = 'none'; else t.nodeValue = ''; });
  }
  function title() { var t = D.title.replace(/Hemaya App(?: Solution)?\b/, 'Hemaya Mobile App'); if (t !== D.title) D.title = t; }
  var busy = false, q = 0;
  function all() { if (busy) return; busy = true; try { fixText(); fixLinks(); noArrows(); title(); } finally { busy = false; } }
  function start() { all(); new MutationObserver(function () { if (busy) return; clearTimeout(q); q = setTimeout(all, 120); }).observe(D.body, { childList: true, subtree: true, characterData: true }); }
  if (D.readyState === 'complete') setTimeout(start, 300); else addEventListener('load', function () { setTimeout(start, 300); });
})();
