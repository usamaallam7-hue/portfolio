/* Work page: adds the Horizon Dahab card (hand-built case study) in front of the Framer cards. */
(function () {
  var T = {"SaaS": "Web Design", "Workflow Management": "UX Audit", "B2B": "Hospitality", "Dento Lab System": "Horizon Dahab Hotel Website", "Dento Lab is a digital platform that connects dentists with dental laboratories, bringing their collaboration into one streamlined workflow. It helps simplify communication, manage cases, and coordinate dental lab processes in one place.": "Horizon Dahab is a hotel and dive centre on the Red Sea. I audited its old website and redesigned it into a clear, booking-focused site that puts the rooms and the stay first.", "Company : EngTechno": "Company : ReefStride"};
  function fix(c) { var w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT), n; while ((n = w.nextNode())) { var v = n.nodeValue.trim(); if (T[v]) n.nodeValue = T[v]; } }
  function add() {
    var have = document.querySelector('a[href="./work/horizon"]'); if (have) { fix(have); return true; }
    var src = document.querySelector('a[href="./work/dento-lab"][data-framer-name="Project Card"]');
    if (!src) return false;
    var c = src.cloneNode(true);
    c.setAttribute('href', './work/horizon');
    c.style.opacity = '1'; c.style.transform = 'none';
    fix(c);
    c.querySelectorAll('img').forEach(function (im) {
      var logo = (im.closest('[data-framer-name]') || {}).getAttribute && /^(Logo|Brand)$/.test(im.closest('[data-framer-name]').getAttribute('data-framer-name'));
      im.removeAttribute('srcset'); im.removeAttribute('sizes');
      im.src = logo ? '/assets/horizon/card-logo.png' : '/assets/horizon/card.jpg';
      if (logo) { var box = im.closest('[data-framer-name="Logo"],[data-framer-name="Brand"]'); im.style.filter = 'brightness(0) invert(1)'; if (box) { box.style.width = '257px'; box.style.height = '56px'; box.style.aspectRatio = 'auto'; } }
      im.alt = logo ? '' : 'Horizon Dahab Hotel Website';
      im.style.objectFit = logo ? 'contain' : 'cover'; im.style.objectPosition = logo ? 'left center' : '50% 50%';
    });
    c.querySelectorAll('[style*="opacity:0"],[style*="opacity: 0"]').forEach(function (e) { e.style.opacity = '1'; e.style.transform = 'none'; });
    var first = src.parentElement.querySelector('a[data-framer-name="Project Card"]');
    src.parentElement.insertBefore(c, first);
    return true;
  }
  // case study pages: add Horizon to the "Keep Exploring" row
  function explore() {
    if (document.querySelector('a[href="./horizon"]')) return;
    var a = [].slice.call(document.querySelectorAll('a[href="./first-step"],a[href="./ain"],a[href="./bookoo"],a[href="./dento-lab"]')).filter(function (x) { return x.closest('li'); })[0];
    if (!a) return;
    var li = a.closest('li'), c = li.cloneNode(true), l = c.querySelector('a');
    l.setAttribute('href', './horizon');
    var w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT), n;
    while ((n = w.nextNode())) { var v = n.nodeValue.trim(); if (v && v !== '→' && v !== '🔒') n.nodeValue = 'Horizon Dahab Hotel Website'; else if (v === '🔒') n.nodeValue = ''; }
    c.querySelectorAll('img').forEach(function (im) { im.removeAttribute('srcset'); im.removeAttribute('sizes'); im.src = '/assets/horizon/explore.jpg'; im.alt = 'Horizon Dahab Hotel Website'; });
    li.parentElement.insertBefore(c, li.parentElement.firstChild);
  }
  var onWork = /\/work\/?$/.test(location.pathname);
  var tries = 0, t = setInterval(function () { if (onWork) add(); else explore(); if (++tries > 80) clearInterval(t); }, 250);
})();
