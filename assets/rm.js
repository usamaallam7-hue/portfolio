/* Read mode: drag the red tab across the screen to reveal a high-contrast black & white version (before/after slider) */
(function () {
  if (window.__rm) return; window.__rm = 1;
  var css = '#rm-fx{position:fixed;inset:0;z-index:2147483000;pointer-events:none;-webkit-backdrop-filter:grayscale(1) contrast(1.9) brightness(1.05);backdrop-filter:grayscale(1) contrast(1.9) brightness(1.05);clip-path:inset(0 100% 0 0)}' +
    '#rm-h{position:fixed;top:0;bottom:0;left:0;width:0;z-index:2147483001;pointer-events:none}' +
    '#rm-h .ln{position:absolute;top:0;bottom:0;right:-1.5px;width:3px;background:#A50021;opacity:0;transition:opacity .15s}' +
    '#rm-h.on .ln{opacity:1}' +
    '#rm-h button{pointer-events:auto;position:absolute;top:22vh;left:0;width:34px;height:150px;border:0;border-radius:0 12px 12px 0;background:#A50021;color:#fff;font:700 13px/1 "Bricolage Grotesque",system-ui,sans-serif;letter-spacing:.02em;cursor:ew-resize;touch-action:none;display:flex;flex-direction:column;gap:8px;align-items:center;justify-content:center;box-shadow:0 0 0 2px #fff,3px 3px 0 2px #0B0B0B;-webkit-user-select:none;user-select:none}' +
    '#rm-h button span{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap}#rm-live{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}@media(forced-colors:active){#rm-h,#rm-fx{display:none}}' +
    '#rm-h button:focus-visible{outline:3px solid #fff;outline-offset:2px}' +
    '#rm-h.on button{border-radius:12px;left:auto;right:-16px;box-shadow:0 0 0 3px #fff}' +
    '#rm-h.full button{left:auto;right:0;border-radius:12px 0 0 12px;box-shadow:-3px 3px 0 0 #fff}#rm-h.drag button{cursor:grabbing}' +
    '@media(max-width:1199.98px){#rm-h button{width:28px;height:112px;font-size:11px;top:30vh}#rm-h.on button{right:-14px}}';
  css += '\nhtml.rm{color-scheme:dark}\nhtml.rm :where(*:not(#rm-h):not(#rm-h *)){background-color:#0B0B0B!important;background-image:none!important;color:#F5F5F5!important;border-color:#F5F5F5!important;box-shadow:none!important;text-shadow:none!important;caret-color:#F5F5F5!important;animation:none!important;transition:none!important;-webkit-text-fill-color:#F5F5F5!important;opacity:1;outline-color:#fff}\nhtml.rm .noise,html.rm i.noise{display:none!important}\nhtml.rm .ticker svg{fill:#fff!important}\nhtml.rm img,html.rm video,html.rm canvas{filter:grayscale(1) contrast(1.15)!important}\nhtml.rm svg [fill]:not([fill="none"]){fill:#fff!important}\nhtml.rm svg [stroke]:not([stroke="none"]){stroke:#fff!important}\nhtml.rm a,html.rm button,html.rm [role="button"]{border-width:2px;border-style:solid}\nhtml.rm a:not([class]),html.rm p a,html.rm li a{text-decoration:underline!important;text-underline-offset:.18em}\nhtml.rm .hl,html.rm .tc b,html.rm .who b{text-decoration:underline;text-underline-offset:.2em}\nhtml.rm .pill,html.rm .btn,html.rm .circle,html.rm .nb-cv,html.rm .nb-talk,html.rm .tc,html.rm .pc,html.rm .stat,html.rm .chip,html.rm .av{border:2px solid #fff!important}\nhtml.rm .nav .links a.on,html.rm .nav [aria-current]{background-color:#F5F5F5!important;color:#000!important;-webkit-text-fill-color:#000!important;text-decoration:underline!important}\nhtml.rm .dots button{border:2px solid #fff!important;background-color:#000!important}\nhtml.rm .dots button.on{background-color:#F5F5F5!important}\nhtml.rm .ticker{border-block:2px solid #fff}\nhtml.rm :focus-visible{outline:3px solid #fff!important;outline-offset:3px!important}\nhtml.rm ::placeholder{color:#F5F5F5!important;opacity:1}\nhtml.rm *{scroll-behavior:auto!important}\n';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var fx = document.createElement('div'); fx.id = 'rm-fx'; fx.setAttribute('aria-hidden', 'true');
  var h = document.createElement('div'); h.id = 'rm-h';
  h.innerHTML = '<i class="ln"></i><button type="button" role="switch" aria-checked="false" aria-label="High contrast mode" title="High contrast: click to switch, or drag to preview" ><svg aria-hidden="true" viewBox="0 0 24 24" width="16" height="16" style="flex-shrink:0"><circle cx="12" cy="12" r="9" fill="none" stroke="#fff" stroke-width="2.5"/><path d="M12 3a9 9 0 0 1 0 18z" fill="#fff"/></svg><span>High contrast</span></button>';
  var live = document.createElement('div'); live.id = 'rm-live'; live.setAttribute('aria-live', 'polite');
  document.body.append(fx, h, live);
  var was = false; function say(on) { if (on === was) return; was = on; live.textContent = on ? 'High contrast mode on' : 'High contrast mode off'; }
  var b = h.querySelector('button'), x = 0, W = innerWidth;
  function set(v, save) {
    W = innerWidth; x = Math.max(0, Math.min(W, v));
    var full = x >= W - 2;
    fx.style.clipPath = 'inset(0 ' + (W - x) + 'px 0 0)'; fx.style.display = full ? 'none' : ''; document.documentElement.classList.toggle('rm', full);
    h.style.width = x + 'px'; h.classList.toggle('on', x > 4); h.classList.toggle('full', full);
    b.setAttribute('aria-checked', full ? 'true' : 'false');
    if (save) say(full);
    if (save) { try { localStorage.setItem('rm', full ? '1' : '0'); } catch (e) {} }
  }
  var drag = false, sx = 0, moved = false;
  b.addEventListener('pointerdown', function (e) { drag = true; sx = e.clientX; moved = false; h.classList.add('drag'); b.setPointerCapture(e.pointerId); e.preventDefault(); });
  b.addEventListener('pointermove', function (e) { if (!drag) return; if (Math.abs(e.clientX - sx) > 6) moved = true; if (moved) set(e.clientX, false); });
  function end() { if (!drag) return; drag = false; h.classList.remove('drag'); if (!moved) { set(x >= innerWidth - 2 ? 0 : innerWidth, true); return; } set(x > innerWidth * .94 ? innerWidth : x, true); }
  b.addEventListener('pointerup', end); b.addEventListener('pointercancel', end);
  b.addEventListener('keydown', function (e) {
    var s = innerWidth * .1;
    if (e.key === 'ArrowRight') { set(x + s, true); e.preventDefault(); }
    else if (e.key === 'ArrowLeft') { set(x - s, true); e.preventDefault(); }
    else if (e.key === 'Home' || e.key === 'Escape') { set(0, true); e.preventDefault(); }
    else if (e.key === 'Enter' || e.key === ' ') { set(x >= innerWidth - 2 ? 0 : innerWidth, true); e.preventDefault(); }
    else if (e.key === 'End') { set(innerWidth, true); e.preventDefault(); }
  });
  addEventListener('resize', function () { set(x >= W - 2 ? innerWidth : x, false); });
  try { var s = localStorage.getItem('rm'); if (s === '1' || (s === null && matchMedia('(prefers-contrast: more)').matches)) { set(innerWidth, false); was = true; } } catch (e) {}
})();
