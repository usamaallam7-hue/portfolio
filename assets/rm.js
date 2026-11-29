/* Read mode: drag the red tab across the screen to reveal a high-contrast black & white version (before/after slider) */
(function () {
  if (window.__rm) return; window.__rm = 1;
  var css = '#rm-fx{position:fixed;inset:0;z-index:2147483000;pointer-events:none;-webkit-backdrop-filter:grayscale(1) contrast(1.9) brightness(1.05);backdrop-filter:grayscale(1) contrast(1.9) brightness(1.05);clip-path:inset(0 100% 0 0)}' +
    '#rm-h{position:fixed;top:0;bottom:0;left:0;width:0;z-index:2147483001;pointer-events:none}' +
    '#rm-h .ln{position:absolute;top:0;bottom:0;right:-1.5px;width:3px;background:#D60F2E;opacity:0;transition:opacity .15s}' +
    '#rm-h.on .ln{opacity:1}' +
    '#rm-h button{pointer-events:auto;position:absolute;top:22vh;left:0;width:44px;height:190px;border:0;border-radius:0 16px 16px 0;background:#D60F2E;color:#fff;font:600 15px/1 "Bricolage Grotesque",system-ui,sans-serif;letter-spacing:.02em;cursor:ew-resize;touch-action:none;display:flex;align-items:center;justify-content:center;box-shadow:3px 3px 0 0 #fff;-webkit-user-select:none;user-select:none}' +
    '#rm-h button span{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap}' +
    '#rm-h button:focus-visible{outline:3px solid #fff;outline-offset:2px}' +
    '#rm-h.on button{border-radius:16px;left:auto;right:-22px;box-shadow:0 0 0 3px #fff}' +
    '#rm-h.full button{left:auto;right:0;border-radius:16px 0 0 16px;box-shadow:-3px 3px 0 0 #fff}#rm-h.drag button{cursor:grabbing}' +
    '@media(max-width:1199.98px){#rm-h button{width:36px;height:150px;font-size:13px;top:30vh}#rm-h.on button{right:-18px}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var fx = document.createElement('div'); fx.id = 'rm-fx'; fx.setAttribute('aria-hidden', 'true');
  var h = document.createElement('div'); h.id = 'rm-h';
  h.innerHTML = '<i class="ln"></i><button type="button" role="slider" aria-label="Read mode: drag right for a high-contrast black and white version" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><span>Read mode</span></button>';
  document.body.append(fx, h);
  var b = h.querySelector('button'), x = 0, W = innerWidth;
  function set(v, save) {
    W = innerWidth; x = Math.max(0, Math.min(W, v));
    var full = x >= W - 2;
    fx.style.clipPath = 'inset(0 ' + (W - x) + 'px 0 0)';
    h.style.width = x + 'px'; h.classList.toggle('on', x > 4); h.classList.toggle('full', full);
    b.setAttribute('aria-valuenow', Math.round(x / W * 100));
    if (save) { try { localStorage.setItem('rm', full ? '1' : '0'); } catch (e) {} }
  }
  var drag = false;
  b.addEventListener('pointerdown', function (e) { drag = true; h.classList.add('drag'); b.setPointerCapture(e.pointerId); e.preventDefault(); });
  b.addEventListener('pointermove', function (e) { if (drag) set(e.clientX, false); });
  function end() { if (!drag) return; drag = false; h.classList.remove('drag'); set(x > innerWidth * .94 ? innerWidth : x, true); }
  b.addEventListener('pointerup', end); b.addEventListener('pointercancel', end);
  b.addEventListener('keydown', function (e) {
    var s = innerWidth * .1;
    if (e.key === 'ArrowRight') { set(x + s, true); e.preventDefault(); }
    else if (e.key === 'ArrowLeft') { set(x - s, true); e.preventDefault(); }
    else if (e.key === 'Home' || e.key === 'Escape') { set(0, true); e.preventDefault(); }
    else if (e.key === 'End') { set(innerWidth, true); e.preventDefault(); }
  });
  addEventListener('resize', function () { set(x >= W - 2 ? innerWidth : x, false); });
  try { if (localStorage.getItem('rm') === '1') set(innerWidth, false); } catch (e) {}
})();
