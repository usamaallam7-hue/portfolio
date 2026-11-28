/* fx.js — site-wide motion layer (Home + mirrored Framer pages).
   Uses the individual `translate` / `rotate` / `scale` CSS properties so it
   composes with Framer's own transforms instead of overwriting them. */
(function () {
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  var isHome = !!document.querySelector('.hero .copy');
  var lerp = function (a, b, t) { return a + (b - a) * t; };
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };

  /* ---------- 1. Count-up numbers ---------- */
  function countUps() {
    var els = [].slice.call(document.querySelectorAll('.stat b, #main p, #main h2, #main h3')).filter(function (e) {
      return /^\d{1,3}\+?$/.test(e.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) >= 28 && !e.children.length;
    });
    if (!els.length) return;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (!en.isIntersecting) return;
        io.unobserve(en.target);
        var el = en.target, txt = el.textContent.trim(), end = parseInt(txt, 10), suf = txt.replace(/^\d+/, '');
        if (reduce || end < 2) return;
        var t0 = performance.now(), dur = 1400;
        (function step(now) {
          var p = clamp((now - t0) / dur, 0, 1), e = 1 - Math.pow(1 - p, 4);
          el.textContent = Math.round(end * e) + suf;
          if (p < 1) requestAnimationFrame(step); else el.textContent = txt;
        })(t0);
      });
    }, { threshold: 0.6 });
    els.forEach(function (e) { io.observe(e); });
  }

  if (reduce) { addEventListener('load', countUps); return; }

  /* ---------- 2. Smooth wheel scrolling (desktop) ---------- */
  if (fine) (function () {
    var target = scrollY, cur = scrollY, running = false, own = false;
    function max() { return document.documentElement.scrollHeight - innerHeight; }
    function scrollableUnder(el, dy, dx) {
      while (el && el !== document.body && el !== document.documentElement) {
        var cs = getComputedStyle(el);
        if (Math.abs(dx) > Math.abs(dy)) { if (/(auto|scroll)/.test(cs.overflowX) && el.scrollWidth > el.clientWidth) return true; }
        else if (/(auto|scroll)/.test(cs.overflowY) && el.scrollHeight > el.clientHeight + 1) return true;
        el = el.parentElement;
      }
      return false;
    }
    function tick() {
      cur = lerp(cur, target, 0.1);
      if (Math.abs(target - cur) < 0.5) { cur = target; running = false; }
      own = true; window.scrollTo(0, cur);
      if (running) requestAnimationFrame(tick);
    }
    addEventListener('wheel', function (e) {
      if (e.ctrlKey || e.defaultPrevented) return;
      if (scrollableUnder(e.target, e.deltaY, e.deltaX)) return;
      if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
      e.preventDefault();
      var d = e.deltaY * (e.deltaMode === 1 ? 40 : e.deltaMode === 2 ? innerHeight : 1);
      if (!running) { cur = scrollY; target = scrollY; }
      target = clamp(target + d, 0, max());
      if (!running) { running = true; requestAnimationFrame(tick); }
    }, { passive: false });
    addEventListener('scroll', function () {
      if (own) { own = false; return; }
      if (!running) { cur = target = scrollY; }
    }, { passive: true });
    document.documentElement.style.scrollBehavior = 'auto';
  })();

  /* ---------- helpers ---------- */
  function inLoop(el) { return !!el.closest('[data-loop], .ticker, .trow, nav, header, ul, [data-framer-name*="Ticker" i], [data-framer-name*="Marquee" i]'); }

  function setup() {
    countUps();

    /* ---------- 3. Tilt + image zoom on project cards ---------- */
    var cards = [].slice.call(document.querySelectorAll('.pc, [data-framer-name="Project Card"]')).filter(function (c) { return !c.closest('[aria-hidden="true"]'); });
    cards.forEach(function (c) {
      c.style.transition = (c.style.transition ? c.style.transition + ', ' : '') + 'rotate .5s cubic-bezier(.22,1,.36,1)';
      if (c.parentElement) c.parentElement.style.perspective = '1400px';
      var imgs = c.querySelectorAll('img');
      imgs.forEach(function (i) { i.style.transition = 'scale .7s cubic-bezier(.22,1,.36,1)'; i.dataset.fxNoPara = '1'; });
      if (!fine) return;
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        var ang = Math.min(4, Math.hypot(x, y) * 7);
        c.style.rotate = (-y).toFixed(3) + ' ' + x.toFixed(3) + ' 0 ' + ang.toFixed(2) + 'deg';
      });
      c.addEventListener('pointerenter', function () { imgs.forEach(function (i) { i.style.scale = '1.05'; }); });
      c.addEventListener('pointerleave', function () { c.style.rotate = ''; imgs.forEach(function (i) { i.style.scale = ''; }); });
    });

    /* ---------- 4. Stagger for Home experience cards ---------- */
    document.querySelectorAll('.cards .ec').forEach(function (c, i) { c.style.transitionDelay = (i * 0.09) + 's'; setTimeout(function () { c.style.transitionDelay = ''; }, 2500 + i * 90); });

    /* ---------- 5. Magnetic buttons ---------- */
    if (fine) {
      var btns = [].slice.call(document.querySelectorAll('a, button')).filter(function (b) {
        if (inLoop(b) && !b.closest('nav .actions')) return false;
        var r = b.getBoundingClientRect(), cs = getComputedStyle(b);
        return r.height >= 36 && r.height <= 80 && r.width <= 320 && parseFloat(cs.borderTopLeftRadius) >= r.height / 2 - 2;
      });
      btns.forEach(function (b) {
        var tx = 0, ty = 0, cx = 0, cy = 0, raf = 0;
        function loop() {
          cx = lerp(cx, tx, 0.18); cy = lerp(cy, ty, 0.18);
          b.style.translate = cx.toFixed(2) + 'px ' + cy.toFixed(2) + 'px';
          if (Math.abs(cx - tx) > .05 || Math.abs(cy - ty) > .05) raf = requestAnimationFrame(loop); else { raf = 0; if (!tx && !ty) b.style.translate = ''; }
        }
        function go() { if (!raf) raf = requestAnimationFrame(loop); }
        b.addEventListener('pointermove', function (e) {
          var r = b.getBoundingClientRect();
          tx = clamp((e.clientX - r.left - r.width / 2) * 0.25, -10, 10);
          ty = clamp((e.clientY - r.top - r.height / 2) * 0.35, -8, 8); go();
        });
        b.addEventListener('pointerleave', function () { tx = ty = 0; go(); });
      });
    }

    /* ---------- 6. Hero star follows the cursor (Home) ---------- */
    var star = document.querySelector('.hero .copy .star2');
    if (star && fine) {
      var sx = 0, sy = 0, ax = 0, ay = 0;
      addEventListener('pointermove', function (e) { ax = (e.clientX / innerWidth - .5) * 24; ay = (e.clientY / innerHeight - .5) * 18; });
      (function f() { sx = lerp(sx, ax, .06); sy = lerp(sy, ay, .06); star.style.translate = sx.toFixed(2) + 'px ' + sy.toFixed(2) + 'px'; requestAnimationFrame(f); })();
    }

    /* ---------- 7. Parallax on large clipped images ---------- */
    var para = [].slice.call(document.querySelectorAll('img')).filter(function (i) {
      if (i.dataset.fxNoPara || inLoop(i) || i.closest('[aria-hidden="true"], .portrait')) return false;
      var r = i.getBoundingClientRect(); if (r.width < 480 || r.height < 260) return false;
      var p = i.parentElement;
      for (var n = 0; p && n < 4; n++, p = p.parentElement) { var o = getComputedStyle(p).overflow; if (o !== 'visible') { var q = p.getBoundingClientRect(); if (Math.abs(q.width - r.width) < 12 && Math.abs(q.height - r.height) < 12) { i._clip = p; return true; } return false; } }
      return false;
    });
    var portrait = document.querySelector('.portrait');
    var k = fine ? 0.045 : 0.025;
    para.forEach(function (i) { i.style.scale = '1.08'; });
    var pend = false;
    function upd() {
      pend = false; var H = innerHeight;
      para.forEach(function (i) {
        var r = i._clip.getBoundingClientRect(); if (r.bottom < -100 || r.top > H + 100) return;
        var c = (r.top + r.height / 2 - H / 2) / H;
        i.style.translate = '0 ' + (c * -r.height * k).toFixed(1) + 'px';
      });
      if (portrait) { var pr = portrait.getBoundingClientRect(); portrait.style.translate = '0 ' + (((pr.top + pr.height / 2) - H / 2) / H * -30).toFixed(1) + 'px'; }
    }
    addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }

  if (document.readyState === 'complete') setTimeout(setup, 300); else addEventListener('load', function () { setTimeout(setup, 300); });
})();
