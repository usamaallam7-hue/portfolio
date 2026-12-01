/* Accessibility settings — built into the site (not a third-party overlay).
   Stop motion · Readable spacing · Underline links · High contrast reading view. Saved per device. */
(function () {
  if (window.__a11y) return; window.__a11y = 1;
  var D = document, R = D.documentElement, KEY = 'a11y';
  var RM = matchMedia('(prefers-reduced-motion: reduce)');
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { return {}; } }
  var S = load();
  if (S.still === undefined) S.still = RM.matches;
  function store() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

  var css =
    /* stop motion: end every CSS animation/transition, pause media */
    'html.a11y-still *,html.a11y-still *::before,html.a11y-still *::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}' +
    /* readable spacing (WCAG 1.4.12-style), cards grow instead of clipping */
    'html.a11y-space body :where(p,li,span,small,b,a,h1,h2,h3,h4,h5,h6,blockquote,div):not(#a11y-panel *){line-height:1.6!important;letter-spacing:.04em!important;word-spacing:.12em!important}' +
    'html.a11y-space body p:not(#a11y-panel *){margin-bottom:1em}html.a11y-space .tc{height:auto!important;min-height:0!important}' +
    'html.a11y-links body a:not(#a11y-panel *){text-decoration:underline!important;text-underline-offset:.2em!important;text-decoration-thickness:1.5px!important}' +
    /* panel */
    '#a11y-panel{position:fixed;z-index:2147483003;top:84px;right:max(16px,calc((100vw - 1440px)/2 + 16px));width:min(340px,calc(100vw - 32px));max-height:calc(100vh - 100px);overflow:auto;background:#141314;color:#fff;border:1.5px solid rgba(255,255,255,.35);border-radius:20px;padding:20px;font-family:"Bricolage Grotesque",system-ui,sans-serif;box-shadow:0 20px 50px rgba(0,0,0,.45)}' +
    '#a11y-panel[hidden]{display:none}' +
    '#a11y-panel h2{font-size:18px;font-weight:700;line-height:1.3;margin:0 0 4px;color:#fff;letter-spacing:0}' +
    '#a11y-panel .sub{font-size:14px;line-height:1.45;color:#C9C9C9;margin:0 0 14px}' +
    '#a11y-panel .row{display:flex;width:100%;align-items:center;justify-content:space-between;gap:16px;min-height:56px;padding:10px 12px;margin:0 0 8px;border-radius:14px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);color:#fff;font:inherit;text-align:left;cursor:pointer}' +
    '#a11y-panel .row{transition:transform .25s cubic-bezier(.34,1.56,.64,1),background .2s,box-shadow .2s}#a11y-panel .row:hover{background:#D6F24E;border:1px solid #000;box-shadow:4px 4px 0 0 #fff;transform:translate(-2px,-2px);color:#141314}#a11y-panel .row:hover small{color:#2B2B2B}#a11y-panel .row:hover .sw{border-color:#141314}#a11y-panel .row:hover .sw::after{background:#141314}#a11y-panel .row[aria-checked=true]:hover .sw{background:#141314}#a11y-panel .row[aria-checked=true]:hover .sw::after{background:#D6F24E}' +
    '#a11y-panel .row b{display:block;font-size:15px;font-weight:600;line-height:1.3}#a11y-panel .row small{display:block;font-size:13px;line-height:1.35;color:#C9C9C9;margin-top:2px}' +
    '#a11y-panel .sw{flex-shrink:0;width:44px;height:26px;border-radius:99px;border:1.5px solid #9A9A9A;position:relative;background:transparent}' +
    '#a11y-panel .sw::after{content:"";position:absolute;top:3px;left:3px;width:17px;height:17px;border-radius:50%;background:#9A9A9A}' +
    '#a11y-panel [aria-checked=true] .sw{background:#D6F24E;border-color:#D6F24E}#a11y-panel [aria-checked=true] .sw::after{left:21px;background:#141314}' +
    '#a11y-panel .reset{margin-top:6px;min-height:44px;padding:0 16px;border-radius:99px;border:1.5px solid rgba(255,255,255,.6);background:transparent;color:#fff;font:inherit;font-size:14px;font-weight:600;cursor:pointer}' +
    '#a11y-panel .reset{transition:transform .25s cubic-bezier(.34,1.56,.64,1),box-shadow .2s}#a11y-panel .reset:hover{background:#D6F24E;color:#141314;border:2px solid #000;box-shadow:4px 4px 0 0 #fff;transform:translate(-2px,-2px)}' +
    '#a11y-panel :focus-visible{outline:3px solid #D6F24E!important;outline-offset:2px!important;box-shadow:none!important}' +
    '#a11y-panel .note{font-size:12.5px;line-height:1.45;color:#B5B5B5;margin:12px 0 0}' +
    '@media(max-width:1199.98px){#a11y-panel{top:72px;right:16px}}' +
    '@media(forced-colors:active){#a11y-panel .sw{forced-color-adjust:none}}';
  var st = D.createElement('style'); st.textContent = css; D.head.appendChild(st);

  var OPTS = [
    ['still', 'Stop animations', 'Pause moving text, sliders and the hero video.'],
    ['space', 'Readable spacing', 'More space between lines, letters and words.'],
    ['links', 'Underline links', 'Make every link easy to spot.'],
    ['hc', 'High contrast reading view', 'A plain black-on-white version of this page.']
  ];
  var p = D.createElement('div'); p.id = 'a11y-panel'; p.setAttribute('role', 'dialog'); p.setAttribute('aria-labelledby', 'a11y-t'); p.hidden = true;
  p.innerHTML = '<h2 id="a11y-t">Accessibility</h2><p class="sub">Adjust the site to how you read best. Saved on this device.</p>' +
    OPTS.map(function (o) { return '<button type="button" class="row" role="switch" aria-checked="false" data-k="' + o[0] + '"><span><b>' + o[1] + '</b><small>' + o[2] + '</small></span><span class="sw" aria-hidden="true"></span></button>'; }).join('') +
    '<button type="button" class="reset">Reset all</button><p class="note">Tip: your browser zoom (Ctrl/Cmd +) enlarges all text.</p>';
  D.body.appendChild(p);

  /* high contrast reading view lives in rm.js, loaded only when used */
  var rmQ = null;
  function rm(cb) {
    if (window.__rmApi) return cb(window.__rmApi);
    window.RM_NO_TAB = 1;
    if (!rmQ) { rmQ = []; var s = D.createElement('script'); s.src = '/assets/rm.js'; s.onload = function () { var q = rmQ; rmQ = null; var t = setInterval(function () { if (window.__rmApi) { clearInterval(t); q.forEach(function (f) { f(window.__rmApi); }); } }, 30); }; D.head.appendChild(s); }
    rmQ.push(cb);
  }
  D.addEventListener('rm:change', function (e) { S.hc = !!e.detail; store(); paint(); });

  var vid = function () { return D.querySelectorAll('video'); };
  function apply() {
    R.classList.toggle('a11y-still', !!S.still);
    R.classList.toggle('a11y-space', !!S.space);
    R.classList.toggle('a11y-links', !!S.links);
    vid().forEach(function (v) { if (S.still) { v.pause(); } else if (v.autoplay) { var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); } });
  }
  function paint() { p.querySelectorAll('.row').forEach(function (b) { b.setAttribute('aria-checked', S[b.dataset.k] ? 'true' : 'false'); }); }

  p.addEventListener('click', function (e) {
    var b = e.target.closest('.row');
    if (b) {
      var k = b.dataset.k;
      if (k === 'hc') { rm(function (api) { api.set(!api.isOn()); }); close(); return; }
      S[k] = !S[k]; store(); apply(); paint(); if (k === 'still' && window.__FR) location.reload(); return;
    }
    if (e.target.closest('.reset')) {
      var was = S.still; S = { still: false, space: false, links: false, hc: false }; store(); apply(); paint(); if (was && window.__FR) { location.reload(); return; }
      if (window.__rmApi && window.__rmApi.isOn()) window.__rmApi.set(false);
    }
  });

  var btns = function () { return D.querySelectorAll('.a11y-btn'); };
  var opener = null;
  function open(btn) { opener = btn; p.hidden = false; btns().forEach(function (b) { b.setAttribute('aria-expanded', 'true'); }); paint(); p.querySelector('.row').focus(); }
  function close() { if (p.hidden) return; p.hidden = true; btns().forEach(function (b) { b.setAttribute('aria-expanded', 'false'); }); if (opener && opener.isConnected && getComputedStyle(opener).display !== 'none') opener.focus(); }
  D.addEventListener('click', function (e) {
    var b = e.target.closest('.a11y-btn');
    if (b) { e.preventDefault(); p.hidden ? open(b) : close(); return; }
    if (!p.hidden && !e.target.closest('#a11y-panel')) close();
  });
  D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !p.hidden) { e.stopPropagation(); close(); } }, true);

  apply(); paint();
  /* videos that start later (lazy) also obey "stop animations" */
  new MutationObserver(function () { if (S.still) vid().forEach(function (v) { if (!v.paused) v.pause(); }); }).observe(D.body, { childList: true, subtree: true });
  D.addEventListener('play', function (e) { if (S.still && e.target.tagName === 'VIDEO') e.target.pause(); }, true);
  try { if (localStorage.getItem('rm') === '1' || (localStorage.getItem('rm') === null && matchMedia('(prefers-contrast: more)').matches)) rm(function () {}); } catch (e) {}
})();
