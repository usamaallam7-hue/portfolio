// Mobile menu
const nav = document.querySelector('.nav');

// Liquid nav indicator: slides to hovered link, springs back to the active one
const links = document.querySelector('.links');
if (links) {
  const ind = links.querySelector('.ind'), active = links.querySelector('a.on');
  const go = a => { ind.style.left = a.offsetLeft + 'px'; ind.style.width = a.offsetWidth + 'px'; links.querySelectorAll('a').forEach(x => x.classList.toggle('on', x === a)); };
  let t; const back = () => { t = setTimeout(() => active && go(active), 150); };
  links.querySelectorAll('a').forEach(a => a.addEventListener('mouseenter', () => { clearTimeout(t); go(a); }));
  links.addEventListener('mouseleave', back);
  const place = () => { if (!active) { ind.style.opacity = 0; return; } ind.style.transition = 'none'; go(active); requestAnimationFrame(() => requestAnimationFrame(() => ind.style.transition = '')); };
  place(); document.fonts?.ready.then(place); addEventListener('load', place); addEventListener('resize', place);
}

// Seamless loops: repeat each running strip so it always fills the row
document.querySelectorAll('[data-loop]').forEach(row => {
  const run = row.firstElementChild;
  while (row.scrollWidth < innerWidth * 2.2) row.appendChild(run.cloneNode(true));
  const speed = row.classList.contains('ticker') ? 60 : 35; // px per second, as set in Framer
  row.querySelectorAll(':scope > *').forEach(r => r.style.animationDuration = (run.offsetWidth / speed) + 's');
});

// Selected Work: arrows step one card
(() => {
  const track = document.querySelector('#projects');
  if (!track) return;
  const step = dir => {
    const gap = parseFloat(getComputedStyle(track).columnGap) || 32;
    track.scrollBy({ left: dir * (track.children[0].offsetWidth + gap), behavior: 'smooth' });
  };
  const atEnd = () => track.scrollLeft + track.clientWidth >= track.scrollWidth - 8;
  const atStart = () => track.scrollLeft <= 8;
  const go = dir => {
    if (dir > 0 && atEnd()) track.scrollTo({ left: 0, behavior: 'smooth' });
    else if (dir < 0 && atStart()) track.scrollTo({ left: track.scrollWidth, behavior: 'smooth' });
    else step(dir);
  };
  /* plays by itself, card by card; arrows still work; pauses while you hover, touch or focus it */
  const still = () => document.documentElement.classList.contains('a11y-still') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  let timer = 0, paused = false, seen = false;
  const plan = () => { clearTimeout(timer); if (!seen || paused || still() || document.hidden) return; timer = setTimeout(() => { go(1); plan(); }, 4000); };
  document.querySelector('.arrows .prev')?.addEventListener('click', () => { go(-1); plan(); });
  document.querySelector('.arrows .next')?.addEventListener('click', () => { go(1); plan(); });
  track.addEventListener('mouseenter', () => { paused = true; plan(); });
  track.addEventListener('mouseleave', () => { paused = false; plan(); });
  track.addEventListener('focusin', () => { paused = true; plan(); });
  track.addEventListener('focusout', () => { paused = false; plan(); });
  track.addEventListener('touchstart', () => { paused = true; plan(); }, { passive: true });
  track.addEventListener('touchend', () => { setTimeout(() => { paused = false; plan(); }, 2500); }, { passive: true });
  document.addEventListener('visibilitychange', plan);
  new IntersectionObserver(es => { seen = es[0].isIntersecting; plan(); }, { threshold: .3 }).observe(track);
})();

// Dots for mobile swipe carousels
document.querySelectorAll('[data-dots]').forEach(holder => {
  const t = document.querySelector(holder.dataset.dots);
  const items = [...t.querySelectorAll(holder.dataset.item)].filter(i => !i.hasAttribute('data-clone'));
  holder.setAttribute('aria-hidden', 'true');
  holder.innerHTML = items.map(() => '<button tabindex="-1"></button>').join('');
  /* the track itself is the accessible control: focusable, scrollable with arrow keys */
  t.setAttribute('tabindex', '0'); t.setAttribute('role', 'region'); if (!t.hasAttribute('aria-label')) t.setAttribute('aria-label', holder.dataset.dots === '#testi' ? 'Testimonials, scroll sideways' : 'Projects, scroll sideways');
  const btns = [...holder.children];
  const upd = () => { const i = Math.round(t.scrollLeft / (items[0].offsetWidth + 16)) % items.length; btns.forEach((b, j) => b.classList.toggle('on', i === j)); };
  btns.forEach((b, i) => b.addEventListener('click', () => { const so = [...items].sort((a, c) => a.offsetLeft - c.offsetLeft); t.scrollTo({ left: so[i].offsetLeft - 20, behavior: 'smooth' }); }));
  t.addEventListener('scroll', upd, { passive: true }); upd();
});

// Testimonials: smooth auto-scroll (desktop), eased stop on hover
const tt = document.querySelector('.ttrack'), tr = document.querySelector('.trow');
if (tt && tr) {
  [...tr.children].forEach(c => { const k = c.cloneNode(true); k.setAttribute('data-clone', ''); k.setAttribute('aria-hidden', 'true'); tr.appendChild(k); });
  const MQ = matchMedia('(min-width:1200px)');
  const SPEED = 70;
  let x = 0, v = 0, target = SPEED, last = performance.now(), lastY = scrollY;
  const wrap = () => { const half = tr.scrollWidth / 2; if (half > 0) { while (-x >= half) x += half; while (x > 0) x -= half; } };
  tt.addEventListener('mouseenter', () => target = 0);
  tt.addEventListener('mouseleave', () => target = SPEED);
  let pend = 0;
  const stepT = dir => { const c = tr.children[0]; pend += dir * (c.offsetWidth + (parseFloat(getComputedStyle(tr).columnGap) || 24)); };
  document.querySelector('.testi .arrows .prev')?.addEventListener('click', () => stepT(-1));
  document.querySelector('.testi .arrows .next')?.addEventListener('click', () => stepT(1));
  const loop = now => {
    const dt = Math.min(64, now - last) / 1000; last = now;
    if (MQ.matches) { const stop = document.documentElement.classList.contains('rm') || document.documentElement.classList.contains('a11y-still'); v += ((stop ? 0 : target) - v) * (target === 0 || stop ? 0.35 : 0.08); x -= v * dt; if (Math.abs(pend) > .5) { const s = pend * .14; pend -= s; x -= s; } wrap(); tr.style.transform = `translate3d(${x}px,0,0)`; }
    requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
  // Phone: auto-scroll the native swipe track; pause while touching, resume shortly after
  let hold = 0, acc = 0, prev = performance.now();
  const resume = () => { hold = performance.now() + 2500; };
  tt.addEventListener('touchstart', () => { hold = Infinity; }, { passive: true });
  tt.addEventListener('touchend', resume, { passive: true });
  tt.addEventListener('touchcancel', resume, { passive: true });
  const mob = now => {
    const dt = Math.min(64, now - prev) / 1000; prev = now;
    if (!MQ.matches && now > hold && !document.documentElement.classList.contains('a11y-still')) {
      acc += 40 * dt; const step = Math.floor(acc); if (step) { acc -= step; tt.scrollLeft += step; }
    }
    if (!MQ.matches) { const c = tr.querySelector('[data-clone]'), half = c ? c.offsetLeft - tr.children[0].offsetLeft : 0; if (half > 0 && tt.scrollLeft >= half) tt.scrollLeft -= half; }
    requestAnimationFrame(mob);
  };
  requestAnimationFrame(mob);
}

// Floating nav on scroll (desktop)
const fl = () => { const y = scrollY; if (y > 40) nav.classList.add('float'); else if (y < 10) nav.classList.remove('float'); };
addEventListener('scroll', fl, { passive: true }); fl();

// Appear effects (Framer: trigger on view, no replay)
document.querySelectorAll('.words').forEach(h => {
  const walk = n => [...n.childNodes].forEach(c => {
    if (c.nodeType === 3) { const f = document.createDocumentFragment(); c.textContent.split(/(\s+)/).forEach(p => { if (!p) return; if (/^\s+$/.test(p)) f.append(p); else { const s = document.createElement('span'); s.className = 'w'; s.textContent = p; f.append(s); } }); c.replaceWith(f); }
    else if (c.nodeType === 1 && c.tagName !== 'BR') walk(c);
  });
  walk(h); h.querySelectorAll('.w').forEach((w, i) => w.style.transitionDelay = i * 0.06 + 's');
});
(function(){var q=[].slice.call(document.querySelectorAll('[data-a], .words'));var tk=0;
function chk(){tk=0;var H=innerHeight;q=q.filter(function(el){var r=el.getBoundingClientRect();if(r.top<H*0.88&&(r.bottom>0||r.top<0)){el.classList.add('in');return false}return true});if(!q.length)removeEventListener('scroll',on)}
function on(){chk()}addEventListener('scroll',on,{passive:true});addEventListener('resize',on);addEventListener('load',chk);chk()})();
(function(){
var els=document.querySelectorAll('.noise');if(!els.length)return;var F=[],c=document.createElement('canvas');c.width=c.height=250;var x=c.getContext('2d');
for(var f=0;f<6;f++){var d=x.createImageData(250,250),a=d.data;for(var i=0;i<a.length;i+=4){var g=Math.random()*255|0;a[i]=a[i+1]=a[i+2]=g;a[i+3]=18}x.putImageData(d,0,0);F.push('url('+c.toDataURL()+')')}
var k=0;function t(){k=(k+1)%6;els.forEach(function(e){e.style.backgroundImage=F[k]})}t();
if(!document.documentElement.classList.contains('a11y-still'))setInterval(t,66)})();
(function(){var C=null;function ctx(){if(!C){var A=window.AudioContext||window.webkitAudioContext;if(!A)return null;C=new A();}if(C.state==="suspended")C.resume();return C;}function play(){var c=ctx();if(!c)return;var t=c.currentTime,o=c.createOscillator(),g=c.createGain();o.type="sine";o.frequency.setValueAtTime(180,t);o.frequency.exponentialRampToValueAtTime(90,t+0.08);g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(0.3,t+0.003);g.gain.exponentialRampToValueAtTime(0.0001,t+0.12);o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+0.13);}
document.addEventListener("click",function(e){var t=e.target;if(!t||!t.closest)return;var el=t.closest('a,button,[role="button"],input[type="submit"]');if(!el){var p=t,d=0;while(p&&p!==document.body&&d<8){if(getComputedStyle(p).cursor==="pointer"){el=p;break;}p=p.parentElement;d++;}}if(!el)return;play();
var a=t.closest('a[href]');if(!a||a.target==='_blank'||e.metaKey||e.ctrlKey||e.shiftKey||e.defaultPrevented)return;var u=new URL(a.href,location.href);if(u.origin!==location.origin||(u.pathname===location.pathname&&u.hash))return;e.preventDefault();setTimeout(function(){location.href=u.href},70);},true);})();

/* Prefetch site pages so clicks feel instant */
(function () {
  var done = {};
  function pf(h) { if (done[h]) return; done[h] = 1; var l = document.createElement('link'); l.rel = 'prefetch'; l.href = h; l.as = 'document'; document.head.appendChild(l); }
  var urls = ['/work', '/experiments', '/about'];
  (window.requestIdleCallback || function (f) { setTimeout(f, 1500); })(function () { urls.forEach(pf); });
  document.addEventListener('pointerover', function (e) { var a = e.target.closest && e.target.closest('a[href^="/"]'); if (a) pf(a.getAttribute('href')); }, { passive: true });
  document.addEventListener('touchstart', function (e) { var a = e.target.closest && e.target.closest('a[href^="/"]'); if (a) pf(a.getAttribute('href')); }, { passive: true });
})();
