/* Runtime fixes for pages mirrored from Framer. Framer stays untouched; everything here
   edits the live page after it loads, and keeps re-applying when Framer re-renders. */
(function () {
  var D = document;
  var EMAIL = 'usamaalllam@gmail.com', MAIL = 'mailto:' + EMAIL;

  /* ---- 1. one name per thing ---- */
  var RULES = [
    [/\bHemaya App Solution\b/g, 'Hemaya Mobile App', null],
    [/\bHemaya App\b/g, 'Hemaya Mobile App', /Hemaya Mobile App/],
    [/\b(?:BOOKOO|Bookoo)\b/g, 'BOOKOO Store Builder', /BOOKOO Store Builder|Bookoo User/i],
    [/\bEng ?[Tt]echno\b/g, 'EngTechno', null],
    [/\bSaas\b/g, 'SaaS', null],
    [/Meeting Access Only/g, 'View Case Study', null],
    [/\bMeeting only\b/g, 'Full screens on request', null],
    [/Book a meeting/g, 'Request access by email', null]
  ];
  function block(n) { var b = n.parentElement && n.parentElement.closest('p,h1,h2,h3,h4,h5,h6,a,li'); return b ? b.textContent : (n.parentElement ? n.parentElement.textContent : ''); }
  function fixText(root) {
    var w = D.createTreeWalker(root, NodeFilter.SHOW_TEXT), n, list = [];
    while ((n = w.nextNode())) list.push(n);
    list.forEach(function (t) {
      if (!t.parentElement || t.parentElement.closest('script,style,header.nav,#a11y-panel,#rm-r')) return;
      var v = t.nodeValue, o = v;
      RULES.forEach(function (r) { r[0].lastIndex = 0; if (r[0].test(v) && !(r[2] && r[2].test(block(t)))) { r[0].lastIndex = 0; v = v.replace(r[0], r[1]); } });
      if (v !== o) t.nodeValue = v;
    });
  }

  /* ---- 2. contact: email first, WhatsApp second ---- */
  var TALK = /^\s*Let[\u2019']s\s+talk(\s+together)?\s*$/i;
  function fixLinks(root) {
    root.querySelectorAll('a[href]').forEach(function (a) {
      if (a.closest('header.nav')) return;
      var h = a.getAttribute('href');
      if (/^mailto:/i.test(h) && h.indexOf(EMAIL) < 0) a.setAttribute('href', MAIL);
      var label = (a.textContent || '').trim(), tw = D.createTreeWalker(a, NodeFilter.SHOW_TEXT), tn, talk = false;
      while ((tn = tw.nextNode())) if (TALK.test(tn.nodeValue)) talk = true;
      if (talk) {
        a.setAttribute('href', MAIL); a.removeAttribute('target'); a.removeAttribute('rel');
        var w = D.createTreeWalker(a, NodeFilter.SHOW_TEXT), t; while ((t = w.nextNode())) if (TALK.test(t.nodeValue)) t.nodeValue = 'Email me';
      }
      if (/Request access by email/.test(label)) { a.setAttribute('href', MAIL + '?subject=Dento%20Lab%20case%20study%20%E2%80%94%20access%20request'); a.removeAttribute('target'); }
      /* Experiments has no content yet: hide it from menus, keep the page */
      if (/\/experiments\/?$/.test(h) && !/\/experiments\/?$/.test(location.pathname) && a.closest('[data-framer-name*="Footer"],[data-framer-name="Links"],[data-framer-name="Drawer"]')) a.style.display = 'none';
    });
  }

  /* ---- 3. visible email address (CTA + footer) ---- */
  function addEmail() {
    if (D.querySelector('.fr-email')) return;
    var ps = [].filter.call(D.querySelectorAll('p.framer-text'), function (p) { return /inbox is always open/.test(p.textContent) && p.getClientRects().length; });
    ps.forEach(function (p) {
      var box = p.closest('[data-framer-component-type="RichTextContainer"]') || p;
      var wrap = D.createElement('div'); wrap.className = 'fr-email-wrap';
      wrap.innerHTML = '<a class="fr-email" href="' + MAIL + '">' + EMAIL + '</a>';
      box.parentNode.insertBefore(wrap, box.nextSibling);
    });
    D.querySelectorAll('[data-framer-name="Follow"]').forEach(function (f) {
      if (!f.getClientRects().length || f.querySelector('.fr-email')) return;
      var a = D.createElement('a'); a.className = 'fr-email'; a.href = MAIL; a.textContent = EMAIL; a.style.color = '#fff'; f.appendChild(a);
    });
  }

  /* ---- 4. real headings (h1/h2/h3) without touching the design ----
     The heading element is placed inside Framer's text node with display:contents
     and all styles inherited, so the layout is pixel-identical. */
  function wrapHeading(p, level) {
    if (p.querySelector(':scope > h1,:scope > h2,:scope > h3') || p.closest('h1,h2,h3,h4,h5,h6')) return;
    var h = D.createElement('h' + level);
    h.setAttribute('style', 'all:unset;display:contents');
    while (p.firstChild) h.appendChild(p.firstChild);
    p.appendChild(h);
    p.removeAttribute('role'); p.removeAttribute('aria-level');
  }
  function txt(e) { return (e.textContent || '').replace(/\s+/g, ' ').trim(); }
  function skip(e) {
    for (var p = e; p && p !== D.body; p = p.parentElement) {
      if (p.matches && p.matches('header.nav,#rm-r,#a11y-panel,[aria-hidden="true"]')) return true;
      var n = p.getAttribute && p.getAttribute('data-framer-name');
      if (n && /navbar|ticker|caution|tape|wordmark|bottom bar/i.test(n)) return true;
    }
    return false;
  }
  function headings() {
    var page = location.pathname.replace(/\/$/, '');
    var hasH1 = [].some.call(D.querySelectorAll('h1'), function (h) { return h.getClientRects().length && !h.closest('header.nav'); });
    var cands = [].filter.call(D.querySelectorAll('p.framer-text'), function (p) {
      if (!p.getClientRects().length || skip(p) || p.querySelector('h1,h2,h3')) return false;
      var t = txt(p); return t.length > 1 && t.length <= 90 && /[A-Za-z]{2}/.test(t);
    });
    var info = cands.map(function (p) { var s = getComputedStyle(p.querySelector('.framer-text') || p); return { p: p, t: txt(p), fs: parseFloat(s.fontSize), w: parseInt(s.fontWeight, 10) || 400 }; });
    if (!hasH1) {
      var h1 = null;
      if (page === '/work') h1 = info.find(function (i) { return /^Selected Work$/i.test(i.t); });
      if (!h1) { var hero = info.filter(function (i) { return i.p.closest('[data-framer-name="Hero"]'); }); h1 = hero.sort(function (a, b) { return b.fs - a.fs; })[0]; }
      if (!h1) h1 = info.slice().sort(function (a, b) { return b.fs - a.fs; })[0];
      if (h1) { wrapHeading(h1.p, 1); h1.done = 1; }
    }
    info.forEach(function (i) {
      if (i.done) return;
      var lv = i.fs >= 28 ? 2 : (i.fs >= 20 && i.w >= 600) ? 3 : 0;
      if (/^Looking for a product designer$/i.test(i.t)) lv = 2;
      if (lv) wrapHeading(i.p, lv);
    });
    /* Work page: project-card titles sit directly under the H1 */
    if (page === '/work') D.querySelectorAll('h3').forEach(function (h) { if (h.closest('a')) h.setAttribute('aria-level', '2'); });
  }

  /* ---- 5. image descriptions (decorative images keep alt="") ---- */
  var ALT = {
    'WRN7cb7rnCINbssMw1iqj4IwjQ': 'Hemaya posters: a silver eagle and the Arabic line \u201cTake part in protecting your country\u201d',
    'laGk0S1372I4n346HMJuFmDsKuc': 'Three Hemaya app screens: live camera report, home with report counts, and the 620-point trust score',
    'kryUEbDxEicukG0x6OShKev8': 'Hemaya billboard in a subway tunnel: \u201cSee it and report it in the moment\u201d in Arabic',
    'vGWBC242BZcVajRR89MenDrbO1A': 'Hemaya App Store listing with a 4.9 rating and Editors\u2019 Choice badge',
    'mJZZ0BmW4luOQT1P4FfWDiHws': 'Hemaya style guide: blue and neutral colour palette, Lyon Arabic Display font, and app icons',
    'tXNH7nSHwFrioVwPY9F9Tr6ps': 'Hemaya create-account screen: national ID, phone, password and ID card photo upload',
    'FOldGQD0SW3vnPx9ny5hX7XTtiM': 'Hemaya permission prompts asking for camera and location access',
    'wzTueaq22TqIb5opRrkgYn836w': 'Hemaya points screen: 620 points and a 98% trust score',
    '2x334icZONSwvsUU7uDb5lX0Ak': 'Hemaya emergency guide listing hotline numbers for police, ambulance, fire and utilities',
    'vPplgS7qK5t6GzElQWKZscvoQ': 'Hemaya report details: a traffic violation with its status timeline from submitted to under review',
    'KJYLLwHYSwhGanIT68p0V59Wk': 'Six Hemaya screens side by side: home, emergency guide, camera, report details, points and report form',
    '2Pqrt9SVsWIobthXkaQMun6As': 'Dento Lab dashboard with revenue, orders overview and work distribution, next to the Dento Labs logo and a case photo panel',
    '74zO5tP7z5tpar5FF8TvjA7F49o': 'Dento Lab style guide: logo, typography scale, shadows and colour palettes',
    '7n3gAyqCouoeD22icx1MK6ygaU': 'Dento Lab components: buttons, date picker, tooltips, input field states, navigation, toasts and case cards',
    '8MtNit8bIj0n1KIL2L5i89BZg8': 'Dento Lab case details screen with teeth photos and comments, a QR case card, and the cases list',
    'qsp58mAanlQekfZZrWduW8GFZCc': 'Dento Lab sign-in screen and the cases list with status tags',
    'qj45jjrdHnFrwpDPszssH3P6FMQ': 'First Step landing page hero in Arabic: a robot hand and \u201cCreate your own app now\u201d',
    'TvQ18ZF3JigDxaAFIdaQ7tqNIjc': 'First Step landing page sections: hero, reasons to choose them, testimonials and pricing plans',
    'iONoDGD14WH3259AyzaNVsxw3M': 'First Step green landing page variant with a robot mascot, features, partners and contact sections',
    'YxSpoErhU6tCZeWtWIOMnHXhM': 'BOOKOO Store Builder screens: product page, sales dashboard and a mobile product view, with the line \u201cEverything you need to build your online store made simple\u201d',
    'vtLnuDSxfa3Zr9TLW5b7NeatAwY': 'Quote from Ahmed Sayed, a BOOKOO user: \u201cI don\u2019t have time to learn complicated systems, just want to upload my products, run some offers and focus on selling\u201d',
    'gG1lXcOqFIrAPF72i8EhXFYyQ': 'BOOKOO Store Builder dashboards: store settings, analytics with charts, and orders list',
    '9LCGHZ0aPO2vXsD63RBdOdsGmM': 'BOOKOO storefront screens: home page with categories, order tracking and a product page on mobile',
    'NV9kNhvWoQXK77rSKJ03CNSkufE': 'BOOKOO Store Builder screens: product page, points and rewards, and reports with charts',
    '5YzdJssXfIzMO9sXmgqu8ghcYM': 'Ain app screens: live vehicle location on a map, the cars dashboard, and the reports list',
    'PHCEmcQp5LmKH6eKWnfLhe4lY': 'Ain category screens with active and stopped cars, and a device with its geographic zone on the map',
    'jgiako2BeiTOqAgBXJtRXI7Rw': 'Ain logo inspiration: black-and-white photos of owls in flight',
    'jPZyhWs4XPXIc7y1yC3FRkhXuJc': 'Ain Tracking System owl logo on construction grids, on dark and light backgrounds',
    '5iPsKJiUjGMCyaN1qhn3q8kzN5A': 'Ain visual identity: the owl logo, six status colours and app icons',
    'OiJvzKGUJsQePFh9P8e8QzGwmNg': 'Ain home page: dashboard of active and stopped cars by zone, and the add-new-device form',
    't6SAcxx6pL9hEwWABANFGB7Lo': 'Ain device profile and live location: a car inside its geographic zone with speed and zone alerts',
    '41S4kZuqSmzg5NStke7pCdnss': 'Ain reports: list of cars with speed and zone alerts, plus filters by date, zone and status'
  };
  function fixImages(root) {
    root.querySelectorAll('img').forEach(function (img) {
      if (img.hasAttribute('data-alt-fixed')) return;
      var src = img.getAttribute('src') || '', m = /images\/([A-Za-z0-9]+)\.(?:png|jpe?g|webp|gif|svg)/.exec(src + ' ' + (img.getAttribute('srcset') || ''));
      if (m && ALT[m[1]]) { img.setAttribute('alt', ALT[m[1]]); img.setAttribute('data-alt-fixed', ''); }
    });
  }

  /* ---- 6. no text smaller than 14px ---- */
  function minFont(root) {
    root.querySelectorAll('.framer-text').forEach(function (e) {
      if (e.hasAttribute('data-fs') || !e.getClientRects().length) return;
      if (parseFloat(getComputedStyle(e).fontSize) < 14) { e.style.setProperty('font-size', '14px', 'important'); e.setAttribute('data-fs', ''); }
    });
  }

  /* ---- 7. full page loads for internal links (keeps the fixes above stable) ---- */
  addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target === '_blank') return;
    var u; try { u = new URL(a.href, location.href); } catch (x) { return; }
    if (u.origin !== location.origin || (u.pathname === location.pathname && u.hash)) return;
    e.preventDefault(); e.stopPropagation(); location.href = u.href;
  }, true);

  function title() { var t = D.title, o = t; RULES.forEach(function (r) { r[0].lastIndex = 0; if (!(r[2] && r[2].test(t))) t = t.replace(r[0], r[1]); }); if (t !== o) D.title = t; }
  var busy = false;
  function all() {
    if (busy) return; busy = true;
    try { fixText(D.body); fixLinks(D); addEmail(); fixImages(D); minFont(D); headings(); title(); } finally { busy = false; }
  }
  /* start after Framer has hydrated the page, then keep watching */
  var q = 0;
  function start() { all(); new MutationObserver(function () { if (busy) return; clearTimeout(q); q = setTimeout(all, 120); }).observe(D.body, { childList: true, subtree: true, characterData: true }); }
  if (D.readyState === 'complete') setTimeout(start, 400); else addEventListener('load', function () { setTimeout(start, 400); });
  var rz = 0; addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(all, 250); });
})();
