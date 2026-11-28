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
});

// Project arrows
const track = document.querySelector('#projects');
document.querySelectorAll('[data-dir]').forEach(b => b.addEventListener('click', () => {
  track.scrollBy({ left: (track.querySelector('.pc').offsetWidth + 32) * +b.dataset.dir, behavior: 'smooth' });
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

// Reveal on scroll
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
document.querySelectorAll('.head, .exp-head, .ec, .tools, .about-row, .cta-card, .pc').forEach((el, i) => { el.classList.add('reveal'); el.style.transitionDelay = (el.classList.contains('ec') ? (i % 5) * 80 : 0) + 'ms'; io.observe(el); });
