(function () {
  var nav = document.querySelector('.nav'); if (!nav) return;
  var burger = nav.querySelector('.burger'), drawer = nav.querySelector('.drawer');
  if (burger) {
    if (drawer) { drawer.id = drawer.id || 'site-menu'; burger.setAttribute('aria-controls', drawer.id); }
    var setOpen = function (on, refocus) {
      nav.classList.toggle('open', on); burger.setAttribute('aria-expanded', on ? 'true' : 'false');
      document.documentElement.classList.toggle('menu-open', on);
      burger.setAttribute('aria-label', on ? 'Close menu' : 'Menu');
      if (on && drawer) { var f = drawer.querySelector('a'); if (f) setTimeout(function () { f.focus(); }, 60); }
      else if (refocus) burger.focus();
    };
    burger.addEventListener('click', function () { setOpen(!nav.classList.contains('open'), false); });
    /* tap on the dimmed backdrop closes the menu */
    document.addEventListener('click', function (e) { if (nav.classList.contains('open') && !nav.contains(e.target) && !e.target.closest('#a11y-panel')) setOpen(false, false); });
    document.addEventListener('keydown', function (e) {
      if (!nav.classList.contains('open')) return;
      if (e.key === 'Escape') { setOpen(false, true); return; }
      if (e.key !== 'Tab' || !drawer) return;
      /* keep Tab inside the open menu: burger + drawer links */
      var items = [burger].concat([].slice.call(drawer.querySelectorAll('a,button')));
      var i = items.indexOf(document.activeElement);
      if (e.shiftKey && (i <= 0)) { items[items.length - 1].focus(); e.preventDefault(); }
      else if (!e.shiftKey && (i === items.length - 1 || i === -1)) { items[0].focus(); e.preventDefault(); }
    });
    if (drawer) drawer.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false, false); });
  }
  /* links that open a new tab say so to screen readers */
  if (!document.getElementById('sr-css')) { var sc = document.createElement('style'); sc.id = 'sr-css'; sc.textContent = '.sr-only{position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;white-space:nowrap!important;margin:-1px!important;padding:0!important;border:0!important}'; document.head.appendChild(sc); }
  var markNew = function () {
    document.querySelectorAll('a[target="_blank"]:not([data-nt])').forEach(function (a) {
      a.setAttribute('data-nt', '');
      var al = a.getAttribute('aria-label');
      if (al) a.setAttribute('aria-label', al + ' (opens in a new tab)');
      else { var s = document.createElement('span'); s.className = 'sr-only'; s.textContent = ' (opens in a new tab)'; a.appendChild(s); }
    });
  };
  markNew(); addEventListener('load', markNew);
  var links = nav.querySelector('.links');
  if (links) {
    var ind = links.querySelector('.ind'), active = links.querySelector('a.on');
    var go = function (a) { ind.style.left = a.offsetLeft + 'px'; ind.style.width = a.offsetWidth + 'px'; links.querySelectorAll('a').forEach(function (x) { x.classList.toggle('on', x === a); }); };
    var t, back = function () { t = setTimeout(function () { if (active) go(active); }, 150); };
    links.querySelectorAll('a').forEach(function (a) { a.addEventListener('mouseenter', function () { clearTimeout(t); go(a); }); });
    links.addEventListener('mouseleave', back);
    var place = function () { if (!active) { ind.style.opacity = 0; return; } ind.style.transition = 'none'; go(active); requestAnimationFrame(function () { requestAnimationFrame(function () { ind.style.transition = ''; }); }); };
    place(); if (document.fonts) document.fonts.ready.then(place); addEventListener('load', place); addEventListener('resize', place);
  }
  var fl = function () { var y = scrollY; if (y > 40) nav.classList.add('float'); else if (y < 10) nav.classList.remove('float'); };
  addEventListener('scroll', fl, { passive: true }); fl();
})();

/* Prefetch site pages so clicks feel instant */
(function () {
  var done = {};
  function pf(h) { if (done[h]) return; done[h] = 1; var l = document.createElement('link'); l.rel = 'prefetch'; l.href = h; l.as = 'document'; document.head.appendChild(l); }
  var urls = ['/work', '/experiments', '/about'];
  (window.requestIdleCallback || function (f) { setTimeout(f, 1500); })(function () { urls.forEach(pf); });
  document.addEventListener('pointerover', function (e) { var a = e.target.closest && e.target.closest('a[href^="/"]'); if (a) pf(a.getAttribute('href')); }, { passive: true });
  document.addEventListener('touchstart', function (e) { var a = e.target.closest && e.target.closest('a[href^="/"]'); if (a) pf(a.getAttribute('href')); }, { passive: true });
})();

/* One click is enough: same-site links load the page straight away,
   before any page script (Framer's router included) can swallow the click. */
(function () {
  addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || (a.target && a.target !== '_self') || a.hasAttribute('download')) return;
    var u; try { u = new URL(a.href, location.href); } catch (x) { return; }
    if (u.origin !== location.origin || !/^https?:$/.test(u.protocol)) return;
    if (u.pathname === location.pathname && u.hash) return;
    e.preventDefault(); e.stopImmediatePropagation();
    location.href = u.href;
  }, true);
})();
