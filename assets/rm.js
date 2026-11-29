/* High contrast mode — accessible light/dark theme that keeps the brand.
   Surfaces keep their light/dark rhythm (brand-blue & lime surfaces -> white, ink -> near-black),
   text is near-black on white or near-white on black, brand blue/lime stay as accents only where
   they pass AAA, images stay in colour. Drag the tab for a before/after wipe; click/Enter toggles. */
(function () {
  if (window.__rm) return; window.__rm = 1;
  var D = document, R = D.documentElement;
  var css =
    '#rm-h{position:fixed;top:0;left:0;height:100vh;width:1px;z-index:2147483001;pointer-events:none;view-transition-name:rm-h}' +
    '#rm-h .ln{position:absolute;top:0;bottom:0;left:-1.5px;width:3px;background:#A50021;box-shadow:0 0 0 1px #fff;opacity:0}' +
    '#rm-h.drag .ln{opacity:1}' +
    '#rm-h button{pointer-events:auto;position:absolute;top:22vh;left:0;width:34px;height:150px;border:0;border-radius:0 12px 12px 0;background:#A50021;color:#fff;font:700 13px/1 "Bricolage Grotesque",system-ui,sans-serif;letter-spacing:.02em;cursor:pointer;touch-action:none;display:flex;flex-direction:column;gap:8px;align-items:center;justify-content:center;box-shadow:0 0 0 2px #fff,3px 3px 0 2px #0B0B0B;-webkit-user-select:none;user-select:none;-webkit-text-fill-color:#fff}' +
    '#rm-h button span{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap}' +
    '#rm-h.on button{left:-34px;border-radius:12px 0 0 12px;box-shadow:0 0 0 2px #fff,-3px 3px 0 2px #0B0B0B}' +
    '#rm-h.drag button{left:-17px;border-radius:12px;cursor:grabbing}' +
    '#rm-h button:focus-visible{outline:3px solid #fff!important;outline-offset:3px!important;box-shadow:0 0 0 3px #0B0B0B!important}' +
    '#rm-live{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
    '@media(max-width:1199.98px){#rm-h button{width:30px;height:124px;font-size:12px;top:30vh}#rm-h.on button{left:-30px}#rm-h.drag button{left:-15px}}' +
    '@media(forced-colors:active){#rm-h{display:none}}' +
    '::view-transition-old(root),::view-transition-new(root),::view-transition-old(rm-h),::view-transition-new(rm-h),::view-transition-group(rm-h){animation:none;mix-blend-mode:normal}' +
    '::view-transition-new(rm-h){display:none}::view-transition-new(root){animation:rm-hold 600s linear}@keyframes rm-hold{from{opacity:1}to{opacity:1}}' +
    /* ---- theme (only under html.rm): calm monochrome ----
       light: ink #151515 on #F7F7F7 (17:1, APCA ~Lc 101) | dark: #EDEDED on #111 (16:1, APCA ~Lc -98)
       lines: #767676 on light (4.3:1), #8C8C8C on dark (5.7:1) -> >=3:1 for UI boundaries (1.4.11) */
    'html.rm{--hc-fg:#151515;--hc-bg:#F7F7F7;--hc-line:#767676;color-scheme:light}' +
    'html.rm body{background:#F7F7F7!important}' +
    'html.rm [data-hc=l]{--hc-fg:#151515;--hc-bg:#F7F7F7;--hc-line:#767676;background-color:#F7F7F7!important}' +
    'html.rm [data-hc=d]{--hc-fg:#EDEDED;--hc-bg:#111;--hc-line:#8C8C8C;background-color:#111!important}' +
    'html.rm [data-hcg]{background-image:none!important}' +
    'html.rm [data-hcb]{outline:1.5px solid var(--hc-line);outline-offset:-1.5px}' +
    'html.rm :where(body *:not(#rm-h,#rm-h *,svg,svg *,[data-hcs],[data-hcs] *)){color:var(--hc-fg)!important;-webkit-text-fill-color:var(--hc-fg)!important;border-color:var(--hc-line)!important;text-shadow:none!important;box-shadow:none!important}' +
    'html.rm :where(body *:not(#rm-h,#rm-h *)){animation:none!important;transition:none!important}' +
    'html.rm .noise{display:none!important}' +
    'html.rm p a,html.rm li a{text-decoration:underline!important;text-underline-offset:.2em;text-decoration-thickness:1px}' +
    'html.rm .nav .links a.on{text-decoration:underline!important;text-decoration-thickness:2px!important;text-underline-offset:.3em}' +
    'html.rm .nav .links .ind{background:transparent!important;outline:none!important}' +
    /* only UI icons are recoloured; logos and illustrations keep their own colours */
    'html.rm :where(.circle,.arrows,.btn,.nb-cv,.nb-talk,.dr-act,.burger,.ticker,.copy .star2,.tools-h .star2) svg:not([fill=none]){fill:var(--hc-fg)!important}' +
    'html.rm :where(.circle,.arrows,.btn,.nb-cv,.nb-talk,.dr-act,.burger,.ticker,.copy .star2,.tools-h .star2) svg [fill]:not([fill=none]){fill:var(--hc-fg)!important}' +
    'html.rm :where(.circle,.arrows,.btn,.nb-cv,.nb-talk,.dr-act,.burger) svg [stroke]:not([stroke=none]){stroke:var(--hc-fg)!important}' +
    'html.rm .dots button{outline:1.5px solid var(--hc-fg)!important;outline-offset:-1.5px;background:transparent!important}html.rm .dots button.on{background:var(--hc-fg)!important}' +
    'html.rm :focus-visible{outline:3px solid var(--hc-fg)!important;outline-offset:3px!important}';
  var st = D.createElement('style'); st.textContent = css; D.head.appendChild(st);
  var vs = D.createElement('style'); D.head.appendChild(vs);

  var h = D.createElement('div'); h.id = 'rm-h';
  h.innerHTML = '<i class="ln"></i><button type="button" role="switch" aria-checked="false" aria-label="High contrast mode" title="High contrast: click to switch, or drag to compare"><svg aria-hidden="true" viewBox="0 0 24 24" width="16" height="16" style="flex-shrink:0"><circle cx="12" cy="12" r="9" fill="none" stroke="#fff" stroke-width="2.5"/><path d="M12 3a9 9 0 0 1 0 18z" fill="#fff"/></svg><span>High contrast</span></button>';
  var live = D.createElement('div'); live.id = 'rm-live'; live.setAttribute('aria-live', 'polite');
  D.body.append(h, live);
  var b = h.querySelector('button');
  var RM = matchMedia('(prefers-reduced-motion: reduce)');

  /* classify every opaque surface once, from its original colour */
  function rgba(s) { var m = s.match(/[\d.]+/g); return m ? m.map(Number) : null; }
  function lum(c) { var f = function (v) { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }; return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2]); }
  function kind(c) { var mx = Math.max(c[0], c[1], c[2]), mn = Math.min(c[0], c[1], c[2]); var sat = mx ? (mx - mn) / mx : 0; if (sat > .35) return 'l'; return lum(c) < .25 ? 'd' : 'l'; }
  function classify() {
    var vw = innerWidth;
    D.querySelectorAll('body *').forEach(function (e) {
      if (e.hasAttribute('data-hcx') || e.closest('#rm-h') || /^(IMG|VIDEO|CANVAS|SVG|PATH|SOURCE|PICTURE|IFRAME)$/i.test(e.tagName)) return;
      e.setAttribute('data-hcx', '');
      var s = getComputedStyle(e), bg = rgba(s.backgroundColor), gi = s.backgroundImage, k = null;
      if (gi && gi.indexOf('gradient') > -1) { e.setAttribute('data-hcg', ''); var g = rgba(gi); if (g && g.length >= 3) k = kind(g); }
      if (bg && (bg.length < 4 || bg[3] > .5)) k = kind(bg);
      if (!k) return;
      var rc = e.getBoundingClientRect();
      if (rc.width < 200 && rc.height < 200 && !e.textContent.trim() && !e.matches('a,button,[role=button],.dots *')) { e.setAttribute('data-hcs', ''); return; }
      e.setAttribute('data-hc', k);
      var p = e.parentElement, pk = null; while (p && !pk) { pk = p.getAttribute('data-hc'); p = p.parentElement; } pk = pk || 'l';
      if (pk === k && rc.width < vw * .9) e.setAttribute('data-hcb', '');
    });
  }
  var tick = 0;
  function apply(on) {
    if (on) classify();
    R.classList.toggle('rm', on);
    h.classList.toggle('on', on);
    b.setAttribute('aria-checked', on ? 'true' : 'false');
    clearInterval(tick); if (on) tick = setInterval(classify, 1500);
  }
  function isOn() { return R.classList.contains('rm'); }
  function save(on) { live.textContent = on ? 'High contrast mode on' : 'High contrast mode off'; try { localStorage.setItem('rm', on ? '1' : '0'); } catch (e) {} }

  /* before/after wipe with View Transitions (falls back to an instant switch) */
  var vt = null, target = false, x = 0, ready = false;
  function frame() {
    var W = innerWidth, cx = Math.max(0, Math.min(W, x));
    var clip = target ? 'inset(0 ' + (W - cx) + 'px 0 0)' : 'inset(0 0 0 ' + cx + 'px)';
    vs.textContent = '::view-transition-new(root){clip-path:' + clip + '}::view-transition-group(rm-h){transform:translate(' + cx + 'px,0)!important}';
  }
  function begin(t) {
    target = t; ready = false;
    if (!D.startViewTransition || RM.matches) { vt = null; return; }
    if (t) classify();
    h.classList.add('drag');
    vt = D.startViewTransition(function () { apply(t); });
    vt.ready.then(function () { ready = true; frame(); }).catch(function () { vt = null; });
  }
  function finish(keep) {
    var final = keep ? target : !target;
    var cur = vt;
    if (!cur) { apply(final); save(final); h.classList.remove('drag'); vs.textContent = ''; return; }
    var W = innerWidth, goal = final ? W : 0, from = x, t0 = performance.now();
    var run = function () {
      cur.ready.then(function () {
        (function step(now) {
          var k = Math.min(1, (now - t0) / 220); x = from + (goal - from) * (1 - Math.pow(1 - k, 3)); frame();
          if (k < 1) return requestAnimationFrame(step);
          if (final !== target) apply(final);
          h.classList.remove('drag'); cur.skipTransition(); vs.textContent = ''; vt = null; save(final);
        })(performance.now());
      }, function () { apply(final); h.classList.remove('drag'); vs.textContent = ''; vt = null; save(final); });
    };
    run();
  }
  function toggleAnimated() {
    var t = !isOn(); x = t ? 0 : innerWidth; begin(t);
    if (!vt) { apply(t); save(t); return; }
    target = t; var cur = vt;
    cur.ready.then(function () { var W = innerWidth, t0 = performance.now(), from = x, goal = t ? W : 0;
      (function step(now) { var k = Math.min(1, (now - t0) / 450); x = from + (goal - from) * (1 - Math.pow(1 - k, 3)); frame();
        if (k < 1) return requestAnimationFrame(step); h.classList.remove('drag'); cur.skipTransition(); vs.textContent = ''; vt = null; save(t); })(performance.now());
    }, function () { save(t); });
  }

  var down = false, sx = 0, moved = false;
  b.addEventListener('pointerdown', function (e) { down = true; sx = e.clientX; moved = false; b.setPointerCapture(e.pointerId); e.preventDefault(); });
  b.addEventListener('pointermove', function (e) {
    if (!down) return;
    if (!moved && Math.abs(e.clientX - sx) > 6) { moved = true; begin(!isOn()); }
    if (moved) { x = e.clientX; if (vt && ready) frame(); else if (!vt) h.style.transform = 'translateX(' + Math.max(0, Math.min(innerWidth, x)) + 'px)'; }
  });
  function up() {
    if (!down) return; down = false;
    if (!moved) { toggleAnimated(); return; }
    h.style.transform = '';
    var W = innerWidth, keep = target ? x > W / 2 : x < W / 2;
    finish(keep);
  }
  b.addEventListener('pointerup', up); b.addEventListener('pointercancel', up);
  b.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' || e.key === ' ') { toggleAnimated(); e.preventDefault(); }
    else if (e.key === 'ArrowRight' && !isOn()) { toggleAnimated(); e.preventDefault(); }
    else if ((e.key === 'ArrowLeft' || e.key === 'Escape') && isOn()) { toggleAnimated(); e.preventDefault(); }
  });
  /* keep the closed tab at the right edge when on */
  var pos = D.createElement('style'); pos.textContent = 'html.rm #rm-h:not(.drag){left:auto;right:0}'; D.head.appendChild(pos);

  try { var q = /[?&]hc=(1|0)/.exec(location.search); if (q) localStorage.setItem('rm', q[1]); var s = localStorage.getItem('rm'); if (s === '1' || (s === null && matchMedia('(prefers-contrast: more)').matches)) { if (D.readyState === 'complete') apply(true); else addEventListener('load', function () { apply(true); }); apply(true); } } catch (e) {}
})();
