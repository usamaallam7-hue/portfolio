/* High contrast / reader mode.
   Instead of re-skinning the decorative site, it replaces the page with a plain, semantic,
   single-column version of the same content (headings, text, images with alt, links),
   styled to WCAG 2.2 AA+ (most text AAA) with clear hover/focus states and no motion.
   Drag the red tab for a before/after wipe; click / Enter / Space toggles; ?hc=1 opens it. */
(function () {
  if (window.__rm) return; window.__rm = 1;
  var D = document, R = D.documentElement;
  var css =
    '#rm-h{position:fixed;top:0;left:0;height:100vh;width:1px;z-index:2147483001;pointer-events:none;view-transition-name:rm-h}' +
    '#rm-h .ln{position:absolute;top:0;bottom:0;left:-1.5px;width:3px;background:#A50021;box-shadow:0 0 0 1px #fff;opacity:0}' +
    '#rm-h.drag .ln{opacity:1}' +
    '#rm-h button{pointer-events:auto;position:absolute;top:22vh;left:0;width:34px;height:150px;border:0;border-radius:0 12px 12px 0;background:#A50021;color:#fff;font:700 13px/1 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;letter-spacing:.02em;cursor:pointer;touch-action:none;display:flex;flex-direction:column;gap:8px;align-items:center;justify-content:center;box-shadow:0 0 0 2px #fff,3px 3px 0 2px #0B0B0B;-webkit-user-select:none;user-select:none}' +
    '#rm-h button:hover{background:#7E0019}' +
    '#rm-h button span{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap}' +
    'html.rm #rm-h:not(.drag){left:auto;right:0}' +
    '#rm-h.on button{left:-34px;border-radius:12px 0 0 12px;box-shadow:0 0 0 2px #fff,-3px 3px 0 2px #0B0B0B}' +
    '#rm-h.drag button{left:-17px;border-radius:12px;cursor:grabbing}' +
    '#rm-h button:focus-visible{outline:3px solid #fff!important;outline-offset:3px!important;box-shadow:0 0 0 3px #0B0B0B!important}' +
    '#rm-live{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}' +
    '@media(max-width:1199.98px){#rm-h button{width:30px;height:124px;font-size:12px;top:30vh}#rm-h.on button{left:-30px}#rm-h.drag button{left:-15px}}' +
    '@media(forced-colors:active){#rm-h button{forced-color-adjust:auto;border:2px solid ButtonText}}' +
    '::view-transition-old(root),::view-transition-old(rm-h),::view-transition-new(rm-h),::view-transition-group(rm-h){animation:none;mix-blend-mode:normal}' +
    '::view-transition-new(rm-h){display:none}::view-transition-new(root){animation:rm-hold 600s linear;mix-blend-mode:normal}@keyframes rm-hold{from{opacity:1}to{opacity:1}}' +
    /* ---------- reader ---------- */
    'html.rm body>*:not(#rm-r):not(#rm-h):not(#rm-live){display:none!important}' +
    'html.rm,html.rm body{background:#F7F7F7!important;overflow:auto!important;height:auto!important}' +
    '#rm-r{display:none}html.rm #rm-r{display:block}' +
    '#rm-r{--bg:#F7F7F7;--fg:#151515;--mute:#4A4A4A;--line:#767676;--link:#1A0DAB;--hov:#E6E6E6;color-scheme:light;background:var(--bg);color:var(--fg);min-height:100vh;font:400 18px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;letter-spacing:0;word-spacing:.05em;-webkit-font-smoothing:auto}' +
    '@media(prefers-color-scheme:dark){#rm-r{--bg:#121212;--fg:#EDEDED;--mute:#BDBDBD;--line:#8C8C8C;--link:#9EC1FF;--hov:#2A2A2A;color-scheme:dark}html.rm,html.rm body{background:#121212!important}}' +
    '#rm-r *{box-sizing:border-box;animation:none!important;transition:none!important}' +
    '#rm-r .wrap{max-width:68ch;margin:0 auto;padding:0 24px}' +
    '#rm-r .skip{position:absolute;left:16px;top:-80px;background:var(--fg);color:var(--bg);padding:12px 16px;border-radius:8px;font-weight:700;z-index:2}#rm-r .skip:focus{top:16px}' +
    '#rm-r header{border-bottom:1px solid var(--line);padding:16px 0}#rm-r header .wrap{max-width:1100px}' +
    '#rm-r header .wrap{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center}#rm-r header nav{margin-left:auto}' +
    '#rm-r .brand{font-weight:700;font-size:20px;color:var(--fg);text-decoration:none}' +
    '#rm-r nav ul{display:flex;flex-wrap:wrap;gap:4px 8px;list-style:none;margin:0;padding:0}' +
    '#rm-r nav a{display:inline-flex;align-items:center;min-height:44px;padding:0 12px;border-radius:8px}' +
    '#rm-r nav a[aria-current=page]{font-weight:700;text-decoration-thickness:3px}' +
    '#rm-r main{padding:40px 0 64px}' +
    '#rm-r h1,#rm-r h2,#rm-r h3,#rm-r h4{line-height:1.25;font-weight:700;margin:2.2em 0 .6em;color:var(--fg)}' +
    '#rm-r h1{font-size:2.2rem;margin-top:0}#rm-r h2{font-size:1.65rem;padding-top:1.2em;border-top:1px solid var(--line)}#rm-r h3{font-size:1.3rem}#rm-r h4{font-size:1.1rem}' +
    '#rm-r p{margin:0 0 1em;max-width:68ch}' +
    '#rm-r ul.links{list-style:none;padding:0;margin:0 0 1.4em;display:flex;flex-wrap:wrap;gap:8px}' +
    '#rm-r a{color:var(--link);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.2em}' +
    '#rm-r a:hover{text-decoration-thickness:3px;background:var(--hov)}' +
    '#rm-r ul.links a{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:1px solid var(--line);border-radius:8px}' +
    '#rm-r ul.links a:hover{border-color:var(--fg)}' +
    '#rm-r figure{margin:1.6em 0}#rm-r img{display:block;max-width:100%;height:auto;border-radius:8px;border:1px solid var(--line);background:#fff}' +
    '#rm-r figcaption{color:var(--mute);font-size:15px;margin-top:8px}' +
    '#rm-r .exit{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;border-radius:8px;border:2px solid var(--fg);background:var(--fg);color:var(--bg);font:inherit;font-size:16px;font-weight:700;cursor:pointer}' +
    '#rm-r .exit:hover{background:var(--bg);color:var(--fg)}' +
    '#rm-r #rm-main:focus{outline:none!important;box-shadow:none!important}#rm-r :focus-visible{outline:3px solid var(--fg)!important;outline-offset:3px!important;box-shadow:0 0 0 6px var(--bg)!important;border-radius:6px}' +
    '#rm-r footer{border-top:1px solid var(--line);padding:24px 0 48px;color:var(--mute);font-size:16px}' +
    '@media(forced-colors:active){#rm-r a:hover{background:Highlight;color:HighlightText}#rm-r .exit{border-color:ButtonText}}';
  var st = D.createElement('style'); st.textContent = css; D.head.appendChild(st);
  var vs = D.createElement('style'); D.head.appendChild(vs);

  var h = D.createElement('div'); h.id = 'rm-h';
  h.innerHTML = '<i class="ln"></i><button type="button" role="switch" aria-checked="false" aria-label="High contrast reading mode" title="High contrast: click to switch, or drag to compare"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="16" height="16" style="flex-shrink:0"><circle cx="12" cy="12" r="9" fill="none" stroke="#fff" stroke-width="2.5"/><path d="M12 3a9 9 0 0 1 0 18z" fill="#fff"/></svg><span>High contrast</span></button>';
  var live = D.createElement('div'); live.id = 'rm-live'; live.setAttribute('aria-live', 'polite');
  var rd = D.createElement('div'); rd.id = 'rm-r';
  D.body.append(rd, h, live);
  if (window.RM_NO_TAB) h.style.display = 'none';
  var b = h.querySelector('button');
  var RM = matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------- build the reader from the live page ---------- */
  var PAGES = [['/', 'Home'], ['/work', 'Work'], ['/experiments', 'Experiments'], ['/about', 'About me']];
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function clean(s) { return (s || '').replace(/\s+/g, ' ').trim(); }
  function hidden(e) {
    if (e.closest('#rm-r,#rm-h,#rm-live,header.nav,.skip,[aria-hidden="true"],[data-clone],script,style,noscript,template')) return true;
    if (!e.getClientRects().length) return true;
    var s = getComputedStyle(e); return s.visibility === 'hidden' || s.display === 'none';
  }
  function build() {
    var out = [], seen = {}, seenH = {}, imgs = {}, links = [];
    function flush() { if (links.length) { out.push('<ul class="links">' + links.join('') + '</ul>'); links = []; } }
    var cta = null;
    function para(t) { t = clean(t); if (!t || t.length < 2 || !/[A-Za-z0-9\u0600-\u06FF]/.test(t)) return; if (cta && t.split(' ').length <= 3) { cta.label = t; return; } if (t.length < 120) { if (seen[t]) return; seen[t] = 1; } flush(); out.push('<p>' + esc(t) + '</p>'); }
    function inline(e) { /* paragraph keeping its links */
      var html = '', txt = '';
      e.childNodes.forEach(function f(n) {
        if (n.nodeType === 3) { html += esc(n.textContent); txt += n.textContent; }
        else if (n.nodeType === 1 && !hidden(n)) {
          if (n.tagName === 'A' && n.getAttribute('href')) { var t = clean(n.textContent) || n.getAttribute('aria-label') || ''; html += ' <a href="' + esc(n.href) + '">' + esc(t) + '</a> '; txt += t; }
          else if (n.tagName === 'BR') { html += ' '; txt += ' '; }
          else n.childNodes.forEach(f);
        }
      });
      txt = clean(txt); if (!txt || !/[A-Za-z0-9\u0600-\u06FF]/.test(txt)) return; if (txt.length < 120) { if (seen[txt]) return; seen[txt] = 1; }
      flush(); out.push('<p>' + clean(html).replace(/ ([,.;:!?])/g, '$1') + '</p>');
    }
    function lvl(e, t) {
      if (!t || t.length > 90 || !/[A-Za-z\u0600-\u06FF]{3}/.test(t)) return 0;
      var s = getComputedStyle(e), fs = parseFloat(s.fontSize), w = parseInt(s.fontWeight, 10) || 400;
      return fs >= 40 ? 1 : fs >= 28 ? 2 : (fs >= 21 && w >= 600) ? 3 : 0;
    }
    function head(n, t) { if (seenH[t]) return; seenH[t] = 1; seen = {}; flush(); out.push({ h: n, t: t }); }
    var HOST = { 'behance.net': 'Behance', 'linkedin.com': 'LinkedIn', 'medium.com': 'Medium', 'wa.me': 'WhatsApp', 'api.whatsapp.com': 'WhatsApp', 'dribbble.com': 'Dribbble', 'github.com': 'GitHub', 'x.com': 'X', 'twitter.com': 'X', 'instagram.com': 'Instagram' };
    function linkName(a, t) {
      if (/^mailto:/.test(a.href)) return t && !/^behance$/i.test(t) ? t : 'Email';
      var host = ''; try { host = new URL(a.href).hostname.replace(/^www\./, ''); } catch (x) {}
      var nice = HOST[host];
      return nice && (!t || t.length < 3 || seen['@n' + t]) ? nice : (t || nice || host);
    }
    function walk(e) {
      if (e.nodeType !== 1 || hidden(e)) return;
      var tag = e.tagName, m = /^H([1-6])$/.exec(tag);
      if (m) { var t = clean(e.innerText || e.textContent); if (t) head(+m[1], t); return; }
      if (tag === 'IMG') {
        var src = e.currentSrc || e.src, r = e.getBoundingClientRect(), alt = clean(e.getAttribute('alt'));
        if (!src || imgs[src] || r.width < 160 || r.height < 100) return; imgs[src] = 1; flush();
        out.push('<figure><img src="' + esc(src) + '" alt="' + esc(alt) + '" loading="lazy"></figure>'); return;
      }
      if (/^(SVG|VIDEO|CANVAS|IFRAME|BUTTON|INPUT|SELECT|TEXTAREA)$/.test(tag)) return;
      if (tag === 'A' && e.getAttribute('href')) {
        var hd = e.querySelector('h1,h2,h3,h4,h5,h6');
        if (hd && !cta) { /* card link: read its content, then one clear link at the end */
          flush(); cta = { label: '' }; var me = cta, s0 = out.length;
          e.childNodes.forEach(function (n) { if (n.nodeType === 3) para(n.textContent); else walk(n); });
          cta = null; flush();
          for (var hi = s0; hi < out.length; hi++) if (typeof out[hi] !== 'string') { if (hi > s0) out.splice(s0, 0, out.splice(hi, 1)[0]); break; }
          links.push('<li><a href="' + esc(e.href) + '">' + esc((me.label || 'Open') + ': ' + clean(hd.innerText || hd.textContent)) + '</a></li>'); flush();
          return;
        }
        var at = clean(e.innerText || e.textContent);
        if (!e.querySelector('h1,h2,h3,h4,h5,h6,img') && at.length <= 60) {
          var lt = linkName(e, at || e.getAttribute('aria-label') || e.getAttribute('title') || ''); seen['@n' + lt] = 1;
          if (lt && !seen['@' + e.href + lt]) { seen['@' + e.href + lt] = 1; links.push('<li><a href="' + esc(e.href) + '"' + (e.target === '_blank' ? ' target="_blank" rel="noopener"' : '') + '>' + esc(lt) + (e.target === '_blank' ? '<span class="sr"> (opens in a new tab)</span>' : '') + '</a></li>'); }
          return;
        }
      }
      if (/^(P|LI|BLOCKQUOTE|FIGCAPTION|DT|DD)$/.test(tag)) { var pt = clean(e.innerText || ''), pl = tag === 'P' && !e.querySelector('a[href]') ? lvl(e, pt) : 0; if (pl) { head(pl, pt); return; } inline(e); return; }
      /* short self-contained groups (stats, tags, name + role) read as one line */
      var txt = clean(e.innerText || '');
      if (txt && txt.length <= 70 && !e.querySelector('h1,h2,h3,h4,h5,h6,p,img,a[href],li')) { var gl = lvl(e, txt); if (gl) head(gl, txt); else para(txt); return; }
      e.childNodes.forEach(function (n) { if (n.nodeType === 3) para(n.textContent); else walk(n); });
    }
    walk(D.body); flush();
    /* normalise heading levels so they start at 1 and never skip */
    var lv = [], html = '', first = true;
    out.forEach(function (o) {
      if (typeof o === 'string') { html += o; return; }
      while (lv.length && lv[lv.length - 1][0] >= o.h) lv.pop();
      var n = first ? 1 : Math.min(6, Math.max(2, (lv.length ? lv[lv.length - 1][1] : 1) + 1));
      first = false; lv.push([o.h, n]);
      html += '<h' + n + '>' + esc(o.t) + '</h' + n + '>';
    });
    var here = location.pathname.replace(/\/$/, '') || '/';
    var nav = PAGES.map(function (p) { var cur = here === p[0] || (p[0] !== '/' && here.indexOf(p[0] + '/') === 0); return '<li><a href="' + p[0] + '?hc=1"' + (cur ? ' aria-current="page"' : '') + '>' + p[1] + '</a></li>'; }).join('');
    rd.innerHTML = '<a class="skip" href="#rm-main">Skip to content</a>' +
      '<header><div class="wrap"><a class="brand" href="/?hc=1">Usama Allam</a><nav aria-label="Main"><ul>' + nav + '</ul></nav>' +
      '<button type="button" class="exit">Exit high contrast</button></div></header>' +
      '<main id="rm-main" tabindex="-1"><div class="wrap">' + html + '</div></main>' +
      '<footer><div class="wrap"><p>High contrast reading mode. Your choice is remembered on this device.</p></div></footer>';
    rd.querySelector('.exit').addEventListener('click', function () { toggleAnimated(); });
    var sr = D.createElement('style'); sr.textContent = '#rm-r .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}'; rd.appendChild(sr);
  }

  var keepY = 0;
  function apply(on) {
    if (on && !R.classList.contains('rm')) { keepY = scrollY; build(); }
    var was = R.classList.contains('rm');
    R.classList.toggle('rm', on);
    h.classList.toggle('on', on);
    b.setAttribute('aria-checked', on ? 'true' : 'false');
    if (on && !was) scrollTo(0, 0); else if (!on && was) scrollTo(0, keepY);
  }
  function isOn() { return R.classList.contains('rm'); }
  function save(on) {
    live.textContent = on ? 'High contrast reading mode on' : 'High contrast reading mode off';
    try { localStorage.setItem('rm', on ? '1' : '0'); } catch (e) {}
    D.dispatchEvent(new CustomEvent('rm:change', { detail: on }));
    if (on) { var m = D.getElementById('rm-main'); if (m) m.focus({ preventScroll: true }); } else if (!window.RM_NO_TAB) b.focus({ preventScroll: true }); else { var ab = [].find.call(D.querySelectorAll('.a11y-btn'), function (x) { return x.offsetParent; }); if (ab) ab.focus({ preventScroll: true }); }
  }

  /* ---------- before/after wipe (View Transitions; instant fallback) ---------- */
  var vt = null, target = false, x = 0, ready = false;
  function frame() {
    var W = innerWidth, cx = Math.max(0, Math.min(W, x));
    var clip = target ? 'inset(0 ' + (W - cx) + 'px 0 0)' : 'inset(0 0 0 ' + cx + 'px)';
    vs.textContent = '::view-transition-new(root){clip-path:' + clip + '}::view-transition-group(rm-h){transform:translate(' + cx + 'px,0)!important}';
  }
  function begin(t) {
    target = t; ready = false;
    if (!D.startViewTransition || RM.matches) { vt = null; return; }
    h.classList.add('drag');
    vt = D.startViewTransition(function () { apply(t); });
    vt.ready.then(function () { ready = true; frame(); }).catch(function () { vt = null; });
  }
  function end(final, cur) { h.classList.remove('drag'); if (cur) cur.skipTransition(); vs.textContent = ''; vt = null; save(final); }
  function finish(keep) {
    var final = keep ? target : !target, cur = vt;
    if (!cur) { apply(final); end(final, null); return; }
    cur.ready.then(function () {
      var from = x, goal = final ? innerWidth : 0, t0 = performance.now();
      (function step(now) {
        var k = Math.min(1, (now - t0) / 220); x = from + (goal - from) * (1 - Math.pow(1 - k, 3)); frame();
        if (k < 1) return requestAnimationFrame(step);
        if (final !== target) apply(final);
        end(final, cur);
      })(performance.now());
    }, function () { apply(final); end(final, null); });
  }
  function toggleAnimated() {
    var t = !isOn(); x = t ? 0 : innerWidth; begin(t);
    if (!vt) { apply(t); end(t, null); return; }
    var cur = vt;
    cur.ready.then(function () {
      var from = x, goal = t ? innerWidth : 0, t0 = performance.now();
      (function step(now) { var k = Math.min(1, (now - t0) / 450); x = from + (goal - from) * (1 - Math.pow(1 - k, 3)); frame();
        if (k < 1) return requestAnimationFrame(step); end(t, cur); })(performance.now());
    }, function () { end(t, null); });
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
    finish(target ? x > innerWidth / 2 : x < innerWidth / 2);
  }
  b.addEventListener('pointerup', up); b.addEventListener('pointercancel', up);
  b.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' || e.key === ' ') { toggleAnimated(); e.preventDefault(); }
    else if (e.key === 'ArrowRight' && !isOn()) { toggleAnimated(); e.preventDefault(); }
    else if ((e.key === 'ArrowLeft' || e.key === 'Escape') && isOn()) { toggleAnimated(); e.preventDefault(); }
  });
  D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOn() && !e.defaultPrevented && D.activeElement !== b) toggleAnimated(); });

  window.__rmApi = { isOn: isOn, set: function (on) { if (on !== isOn()) toggleAnimated(); } };
  function boot() {
    try {
      var q = /[?&]hc=(1|0)/.exec(location.search); if (q) localStorage.setItem('rm', q[1]);
      var s = localStorage.getItem('rm');
      if (s === '1' || (s === null && matchMedia('(prefers-contrast: more)').matches)) { apply(true); D.dispatchEvent(new CustomEvent('rm:change', { detail: true })); }
    } catch (e) {}
  }
  if (D.readyState === 'complete') setTimeout(boot, 300); else addEventListener('load', function () { setTimeout(boot, 300); });
})();
