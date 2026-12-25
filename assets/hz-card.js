/* Work page: adds the Horizon Dahab card (hand-built case study) in front of the Framer cards. */
(function () {
  var T = { 'UX Research': 'Web Design', 'Mobile App': 'UX Audit', 'UI Design': 'Hospitality', 'Hemaya Mobile App': 'Horizon Dahab Hotel Website', 'Hemaya App': 'Horizon Dahab Hotel Website', 'Hemaya App Solution': 'Horizon Dahab Hotel Website',
    'A government reporting app that makes reporting crimes and violations safer and more accessible.': 'A hotel and dive centre in Dahab, redesigned from an 82-page site that hid the hotel behind dive trips into 16 clear pages built around rooms, the reef and booking.',
    'Project Type : Personal': 'Company : ReefStride' };
  function fix(c) { var w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT), n; while ((n = w.nextNode())) { var v = n.nodeValue.trim(); if (T[v]) n.nodeValue = T[v]; } }
  function add() {
    var have = document.querySelector('a[href="./work/horizon"]'); if (have) { fix(have); return true; }
    var src = document.querySelector('a[href="./work/hemaya"][data-framer-name="Project Card"]');
    if (!src) return false;
    var c = src.cloneNode(true);
    c.setAttribute('href', './work/horizon');
    c.style.opacity = '1'; c.style.transform = 'none';
    fix(c);
    c.querySelectorAll('img').forEach(function (im) {
      var logo = (im.closest('[data-framer-name]') || {}).getAttribute && im.closest('[data-framer-name]').getAttribute('data-framer-name') === 'Logo';
      im.removeAttribute('srcset'); im.removeAttribute('sizes');
      im.src = logo ? '/assets/horizon/logo.png' : '/assets/horizon/cover.jpg';
      im.alt = logo ? '' : 'Horizon Dahab Hotel Website';
      im.style.objectFit = 'cover'; im.style.objectPosition = logo ? 'center' : '50% 50%';
      if (logo) im.style.borderRadius = '10px';
    });
    c.querySelectorAll('[style*="opacity:0"],[style*="opacity: 0"]').forEach(function (e) { e.style.opacity = '1'; e.style.transform = 'none'; });
    var first = src.parentElement.querySelector('a[data-framer-name="Project Card"]');
    src.parentElement.insertBefore(c, first);
    return true;
  }
  var tries = 0, t = setInterval(function () { add(); if (++tries > 80) clearInterval(t); }, 250);
})();
