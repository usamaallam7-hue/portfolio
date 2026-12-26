/* Work page: adds the JOIN Solutions card (hand-built case study) after Horizon; case pages: adds JOIN to "Keep Exploring". */
(function () {
  var TITLE = 'JOIN Solutions Website';
  var TITLE = 'JOIN Solutions Website';
  var T = {"UX Research": "Web Design", "Mobile App": "UI Direction", "UI Design": "Bilingual", "Hemaya Mobile App": "JOIN Solutions Website", "Hemaya App": "JOIN Solutions Website", "Hemaya App Solution": "JOIN Solutions Website", "A government reporting app that makes reporting crimes and violations safer and more accessible.": "JOIN connects talent, marketing and technology across Saudi Arabia, the Gulf and MENA. I set the UI direction for its new bilingual website, live on join.sa.", "Project Type : Personal": "Company : Tremoloo"};
  function fix(c) { var w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT), n; while ((n = w.nextNode())) { var v = n.nodeValue.trim(); if (T[v]) n.nodeValue = T[v]; } }
  function add() {
    var have = document.querySelector('a[href="./work/join"]'); if (have) { fix(have); return true; }
    var src = document.querySelector('a[href="./work/hemaya"][data-framer-name="Project Card"]');
    var after = document.querySelector('a[href="./work/horizon"]');
    if (!src || !after) return false;
    var c = src.cloneNode(true);
    c.setAttribute('href', './work/join'); c.removeAttribute('aria-label');
    c.style.opacity = '1'; c.style.transform = 'none';
    fix(c);
    c.querySelectorAll('img').forEach(function (im) {
      var nm = (im.closest('[data-framer-name]') || { getAttribute: function () { return ''; } }).getAttribute('data-framer-name');
      var logo = nm === 'Brand' || nm === 'Logo';
      im.removeAttribute('srcset'); im.removeAttribute('sizes');
      im.src = logo ? '/assets/join/card-logo.png' : '/assets/join/card.jpg';
      im.alt = logo ? '' : TITLE;
      if (logo) { im.style.filter = 'brightness(0)'; var bx = im.closest('[data-framer-name="Logo"],[data-framer-name="Brand"]'); if (bx) { bx.style.width = '257px'; bx.style.height = '56px'; bx.style.aspectRatio = 'auto'; } }
      im.style.objectFit = logo ? 'contain' : 'cover'; im.style.objectPosition = logo ? 'left center' : '50% 0%';
    });
    c.querySelectorAll('[style*="opacity:0"],[style*="opacity: 0"]').forEach(function (e) { e.style.opacity = '1'; e.style.transform = 'none'; });
    after.parentElement.insertBefore(c, after.nextSibling);
    return true;
  }
  function explore() {
    if (/\/work\/join\/?$/.test(location.pathname) || document.querySelector('a[href="./join"]')) return;
    var a = [].slice.call(document.querySelectorAll('a[href="./first-step"],a[href="./ain"],a[href="./bookoo"],a[href="./dento-lab"]')).filter(function (x) { return x.closest('li'); })[0];
    if (!a) return;
    var li = a.closest('li'), c = li.cloneNode(true), l = c.querySelector('a');
    l.setAttribute('href', './join');
    var w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT), n;
    while ((n = w.nextNode())) { var v = n.nodeValue.trim(); if (v && v !== '→' && v !== '🔒') n.nodeValue = TITLE; else if (v === '🔒') n.nodeValue = ''; }
    c.querySelectorAll('img').forEach(function (im) { im.removeAttribute('srcset'); im.removeAttribute('sizes'); im.src = '/assets/join/explore.jpg'; im.alt = TITLE; });
    var hz = li.parentElement.querySelector('a[href="./horizon"]');
    var ref = hz ? hz.closest('li').nextSibling : li.parentElement.firstChild;
    li.parentElement.insertBefore(c, ref);
  }
  /* Work page: same order as Home, colours alternate, cover images move on hover like Home */
  var ORDER = ['horizon', 'join', 'dento-lab', 'hemaya', 'bookoo', 'ain', 'first-step'];
  function order() {
    var cards = ORDER.map(function (s) { return document.querySelector('a[href="./work/' + s + '"][data-framer-name="Project Card"]') || document.querySelector('a[href="./work/' + s + '"]'); });
    if (cards.some(function (c) { return !c; })) return;
    var par = cards[0].parentElement; if (cards.some(function (c) { return c.parentElement !== par; })) return;
    var ok = true, kids = [].filter.call(par.children, function (k) { return cards.indexOf(k) > -1; });
    cards.forEach(function (c, i) { if (kids[i] !== c) ok = false; });
    if (ok) return;
    var mark = document.createComment('order'); par.insertBefore(mark, kids[0]); cards.forEach(function (c) { par.insertBefore(c, mark); }); mark.remove();
  }
  function hover() {
    if (document.getElementById('wk-hover')) return;
    var st = document.createElement('style'); st.id = 'wk-hover';
    st.textContent = 'a[data-framer-name="Project Card"] img.wk-cov{transition:transform .5s cubic-bezier(.2,.7,.2,1)!important}a[data-framer-name="Project Card"]:hover img.wk-cov{transform:scale(1.04)!important}@media (prefers-reduced-motion:reduce){a[data-framer-name="Project Card"]:hover img.wk-cov{transform:none!important}}html.a11y-still a[data-framer-name="Project Card"]:hover img.wk-cov{transform:none!important}';
    document.head.appendChild(st);
  }
  function tagCovers() {
    document.querySelectorAll('a[data-framer-name="Project Card"] img').forEach(function (im) {
      var nm = (im.closest('[data-framer-name]') || { getAttribute: function () { return ''; } }).getAttribute('data-framer-name');
      if (nm !== 'Brand' && nm !== 'Logo') { im.classList.add('wk-cov'); var p = im.parentElement; if (p) p.style.overflow = 'hidden'; }
    });
  }
  var onWork = /\/work\/?$/.test(location.pathname);
  var tries = 0, t = setInterval(function () { if (onWork) { add(); order(); hover(); tagCovers(); } else explore(); if (++tries > 80) clearInterval(t); }, 300);
})();
