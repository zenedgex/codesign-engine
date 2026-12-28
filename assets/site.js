// Header state, mobile menu and reveal-on-scroll for pages built by tools/build_site.py.
(() => {
  const top = document.querySelector('.top');
  if (top) {
    const onScroll = () => top.classList.toggle('scrolled', window.scrollY > 24);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    const btn = top.querySelector('.menu-btn');
    if (btn) btn.addEventListener('click', () => {
      const open = top.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
  }
  const items = document.querySelectorAll('.rv');
  if (!('IntersectionObserver' in window)) { items.forEach(el => el.classList.add('in')); return; }
  const io = new IntersectionObserver(entries => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }, { rootMargin: '0px 0px -8% 0px' });
  items.forEach(el => io.observe(el));
})();
