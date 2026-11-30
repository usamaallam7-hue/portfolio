(function () {
  var nav = document.querySelector('.nav'); if (!nav) return;
  var burger = nav.querySelector('.burger'); if (burger) burger.addEventListener('click', function () { burger.setAttribute('aria-expanded', nav.classList.toggle('open') ? 'true' : 'false'); });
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
