// Mobile menu
const nav = document.querySelector('.nav');
document.querySelector('.burger')?.addEventListener('click', () => nav.classList.toggle('open'));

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

// Selected Work: vertical scroll moves the cards sideways (desktop)
(() => {
  const pin = document.querySelector('.pin-wrap'), track = document.querySelector('#projects');
  if (!pin || !track) return;
  const DESK = matchMedia('(min-width:1200px)');
  let dist = 0, hold = 0;
  const move = () => {
    if (!DESK.matches) return;
    const p = Math.min(1, Math.max(0, -pin.getBoundingClientRect().top / Math.max(1, dist)));
    track.style.transform = `translate3d(${(-p * dist).toFixed(1)}px,0,0)`;
  };
  const size = () => {
    if (!DESK.matches) { pin.style.height = ''; track.style.transform = ''; return; }
    const last = track.lastElementChild, padR = parseFloat(getComputedStyle(track).paddingLeft) || 120;
    dist = Math.max(0, last.offsetLeft + last.offsetWidth + padR - innerWidth);
    hold = Math.round(innerHeight * 0.3);
    pin.style.height = (innerHeight + dist + hold) + 'px';
    move();
  };
  addEventListener('scroll', move, { passive: true });
  addEventListener('resize', size); addEventListener('load', size); size();
  // Arrows: step one card per click
  const step = dir => {
    const cards = [...track.children], gap = parseFloat(getComputedStyle(track).columnGap) || 32;
    const w = cards[0].offsetWidth + gap;
    if (DESK.matches) {
      const top = pin.getBoundingClientRect().top + scrollY, cur = Math.min(dist, Math.max(0, scrollY - top));
      let i = Math.round(cur / w) + dir; i = Math.max(0, Math.min(cards.length - 1, i));
      scrollTo({ top: top + Math.min(dist, i * w), behavior: 'smooth' });
    } else track.scrollBy({ left: dir * w, behavior: 'smooth' });
  };
  document.querySelector('.arrows .prev')?.addEventListener('click', () => step(-1));
  document.querySelector('.arrows .next')?.addEventListener('click', () => step(1));
})();

// Dots for mobile swipe carousels
document.querySelectorAll('[data-dots]').forEach(holder => {
  const t = document.querySelector(holder.dataset.dots);
  const items = [...t.querySelectorAll(holder.dataset.item)].filter(i => !i.hasAttribute('data-clone'));
  holder.innerHTML = items.map(() => '<button aria-label="Slide"></button>').join('');
  const btns = [...holder.children];
  const upd = () => { const i = Math.min(items.length - 1, Math.round(t.scrollLeft / (items[0].offsetWidth + 16))); btns.forEach((b, j) => b.classList.toggle('on', i === j)); };
  btns.forEach((b, i) => b.addEventListener('click', () => { const so = [...items].sort((a, c) => a.offsetLeft - c.offsetLeft); t.scrollTo({ left: so[i].offsetLeft - 20, behavior: 'smooth' }); }));
  t.addEventListener('scroll', upd, { passive: true }); upd();
});

// Testimonials: smooth auto-scroll (desktop), eased stop on hover
const tt = document.querySelector('.ttrack'), tr = document.querySelector('.trow');
if (tt && tr) {
  [...tr.children].forEach(c => { const k = c.cloneNode(true); k.setAttribute('data-clone', ''); k.setAttribute('aria-hidden', 'true'); tr.appendChild(k); });
  const MQ = matchMedia('(min-width:1200px)');
  let x = 0, v = 0, target = 28, last = performance.now();
  tt.addEventListener('mouseenter', () => target = 0);
  tt.addEventListener('mouseleave', () => target = 28);
  const loop = now => {
    const dt = Math.min(64, now - last) / 1000; last = now;
    if (MQ.matches) { v += (target - v) * 0.06; x -= v * dt; const half = tr.scrollWidth / 2; if (-x >= half) x += half; tr.style.transform = `translate3d(${x}px,0,0)`; }
    requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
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
if(!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(t,66)})();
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
