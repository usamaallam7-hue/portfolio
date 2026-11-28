// Mobile drawer
const burger = document.querySelector('.burger');
const drawer = document.querySelector('.drawer');
burger?.addEventListener('click', () => drawer.classList.toggle('open'));

// Duplicate ticker content so the marquee loops seamlessly
document.querySelectorAll('[data-loop]').forEach(el => { el.innerHTML += el.innerHTML; });

// Project arrows (desktop)
const pTrack = document.querySelector('#projects');
document.querySelectorAll('[data-scroll]').forEach(b => b.addEventListener('click', () => {
  const card = pTrack.querySelector('.p-card');
  pTrack.scrollBy({ left: (card.offsetWidth + 24) * +b.dataset.scroll, behavior: 'smooth' });
}));

// Dots for swipe carousels (mobile)
function dots(track, itemSel, holder) {
  const items = [...track.querySelectorAll(itemSel)].filter(i => !i.hasAttribute('data-clone'));
  holder.innerHTML = items.map(() => '<button aria-label="Go to slide"></button>').join('');
  const btns = [...holder.children];
  const update = () => {
    const x = track.scrollLeft, w = items[0].offsetWidth + 24;
    const i = Math.min(items.length - 1, Math.round(x / w));
    btns.forEach((b, j) => b.classList.toggle('on', j === i));
  };
  btns.forEach((b, i) => b.addEventListener('click', () => track.scrollTo({ left: items[i].offsetLeft - 20, behavior: 'smooth' })));
  track.addEventListener('scroll', update, { passive: true });
  update();
}
document.querySelectorAll('[data-dots]').forEach(h => dots(document.querySelector(h.dataset.dots), h.dataset.item, h));

// Testimonials: smooth auto-scroll on desktop, eased stop on hover
const tWrap = document.querySelector('.t-track');
const tRow = document.querySelector('.t-row');
if (tWrap && tRow) {
  [...tRow.children].forEach(c => { const k = c.cloneNode(true); k.setAttribute('data-clone', ''); tRow.appendChild(k); });
  const MQ = matchMedia('(min-width: 810px)');
  let x = 0, v = 0, target = 28, last = performance.now();
  tWrap.addEventListener('mouseenter', () => target = 0);
  tWrap.addEventListener('mouseleave', () => target = 28);
  (function loop(t) {
    const dt = Math.min(64, t - last) / 1000; last = t;
    if (MQ.matches) {
      v += (target - v) * 0.06;
      x -= v * dt;
      const half = tRow.scrollWidth / 2;
      if (-x >= half) x += half;
      tRow.style.transform = `translate3d(${x}px,0,0)`;
    }
    requestAnimationFrame(loop);
  })(last);
}
