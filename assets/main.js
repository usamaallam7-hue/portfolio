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

// Selected Work ticker (desktop ≥1200px) — ported from the Framer "Projects Ticker" code
(() => {
  const mq = matchMedia('(min-width:1200px)'), track = document.querySelector('#projects');
  if (!track) return;
  let cards = [], clones = [], W = 0, step = 0, off = 0, last = 0, anim = null, on = false;
  const speed = 40, ease = t => 1 - Math.pow(1 - t, 4);
  const setup = () => {
    if (!mq.matches) { stop(); return; }
    if (!cards.length) {
      cards = [...track.children];
      cards.forEach(c => { const k = c.cloneNode(true); k.setAttribute('data-clone', '1'); k.setAttribute('aria-hidden', 'true'); k.querySelectorAll('a').forEach(a => a.tabIndex = -1); k.tabIndex = -1; track.appendChild(k); clones.push(k); });
    }
    step = cards[0].offsetWidth + 32; W = step * cards.length;
    if (!on) { on = true; last = performance.now(); requestAnimationFrame(loop); }
  };
  const stop = () => { on = false; clones.forEach(k => k.remove()); clones = []; cards.forEach(c => c.style.transform = ''); cards = []; off = 0; };
  const nudge = d => { const now = performance.now(); let from = 0; if (anim) { const t = Math.min(1, (now - anim.t) / anim.d); from = anim.dist * (1 - ease(t)); } anim = { t: now, d: 900, dist: d * step + from, done: 0 }; };
  const loop = now => {
    if (!on) return;
    const dt = Math.min(64, now - last); last = now; off -= speed * dt / 1000;
    if (anim) { const t = Math.min(1, (now - anim.t) / anim.d), v = anim.dist * ease(t); off += v - anim.done; anim.done = v; if (t >= 1) anim = null; }
    if (W) off = ((off % W) - W) % W;
    const x = `translate3d(${off.toFixed(2)}px,0,0)`;
    cards.concat(clones).forEach(c => c.style.transform = x);
    requestAnimationFrame(loop);
  };
  document.querySelectorAll('[data-dir]').forEach(b => b.addEventListener('click', () => {
    if (mq.matches) nudge(-+b.dataset.dir);
    else track.scrollBy({ left: (track.querySelector('.pc').offsetWidth + 16) * +b.dataset.dir, behavior: 'smooth' });
  }));
  addEventListener('resize', setup); addEventListener('load', setup); setup();
})();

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
