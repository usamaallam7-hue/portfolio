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

// Selected Work: vertical scroll drives the cards sideways (desktop), arrows jump one card
const track = document.querySelector('#projects'), pin = document.querySelector('.pin-wrap');
const DESK = matchMedia('(min-width: 810px)');
let dist = 0;
const sizePin = () => {
  if (!pin) return;
  if (!DESK.matches) { pin.style.height = ''; track.style.transform = ''; return; }
  dist = Math.max(0, track.scrollWidth - innerWidth);
  pin.style.height = (innerHeight + dist) + 'px';
  movePin();
};
const movePin = () => {
  if (!pin || !DESK.matches) return;
  const p = Math.min(1, Math.max(0, -pin.getBoundingClientRect().top / (pin.offsetHeight - innerHeight || 1)));
  track.style.transform = `translate3d(${-p * dist}px,0,0)`;
};
addEventListener('scroll', movePin, { passive: true });
addEventListener('resize', sizePin); addEventListener('load', sizePin); sizePin();
document.querySelectorAll('[data-dir]').forEach(b => b.addEventListener('click', () => {
  const step = track.querySelector('.pc').offsetWidth + 32;
  if (DESK.matches) scrollBy({ top: step * +b.dataset.dir, behavior: 'smooth' });
  else track.scrollBy({ left: step * +b.dataset.dir, behavior: 'smooth' });
}));

// Dots for mobile swipe carousels
document.querySelectorAll('[data-dots]').forEach(holder => {
  const t = document.querySelector(holder.dataset.dots);
  const items = [...t.querySelectorAll(holder.dataset.item)].filter(i => !i.hasAttribute('data-clone'));
  holder.innerHTML = items.map(() => '<button aria-label="Slide"></button>').join('');
  const btns = [...holder.children];
  const upd = () => { const i = Math.min(items.length - 1, Math.round(t.scrollLeft / (items[0].offsetWidth + 16))); btns.forEach((b, j) => b.classList.toggle('on', i === j)); };
  btns.forEach((b, i) => b.addEventListener('click', () => t.scrollTo({ left: items[i].offsetLeft - 20, behavior: 'smooth' })));
  t.addEventListener('scroll', upd, { passive: true }); upd();
});

// Testimonials: smooth auto-scroll (desktop), eased stop on hover
const tt = document.querySelector('.ttrack'), tr = document.querySelector('.trow');
if (tt && tr) {
  [...tr.children].forEach(c => { const k = c.cloneNode(true); k.setAttribute('data-clone', ''); k.setAttribute('aria-hidden', 'true'); tr.appendChild(k); });
  const MQ = matchMedia('(min-width: 810px)');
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
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .25 });
document.querySelectorAll('[data-a], .words').forEach(el => io.observe(el));
