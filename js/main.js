{
  const $ = id => document.getElementById(id);

  // Menu
  const burger = $('burger'), menu = $('menu');
  const setMenu = open => { menu.hidden = !open; burger.setAttribute('aria-expanded', open); };
  burger.addEventListener('click', () => setMenu(menu.hidden));
  menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) { setMenu(false); burger.focus(); } });
  document.addEventListener('click', e => { if (!e.target.closest('.top')) setMenu(false); });

  // Giải pháp
  const tabs = [...document.querySelectorAll('[role=tab]')];
  const pick = i => tabs.forEach((t, k) => {
    t.setAttribute('aria-selected', k === i);
    t.tabIndex = k === i ? 0 : -1;
    $(t.getAttribute('aria-controls')).hidden = k !== i;
  });
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => pick(i));
    t.addEventListener('keydown', e => {
      const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      if (!d) return;
      e.preventDefault();
      const n = (i + d + tabs.length) % tabs.length;
      pick(n); tabs[n].focus();
    });
  });

  // Yêu cầu báo giá: soạn email, trang không lưu dữ liệu
  const form = $('rfq'), hint = $('hint');
  const text = () => [...form.querySelectorAll('label')]
    .map(l => [l.firstChild.textContent.trim(), l.querySelector('input,select,textarea').value.trim()])
    .filter(r => r[1]).map(r => r.join(': ')).join('\n');
  form.addEventListener('submit', e => {
    e.preventDefault();
    const who = $('f-company').value.trim() || $('f-name').value.trim();
    const subject = form.dataset.subject + ' - ' + $('f-product').value + ' - ' + who;
    hint.textContent = hint.dataset.opened;
    location.href = 'mailto:' + form.dataset.to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(text());
  });
  // Bấm báo giá ở nhóm nào thì form chọn sẵn nhóm đó
  document.querySelectorAll('[data-product]').forEach(a =>
    a.addEventListener('click', () => { $('f-product').value = a.dataset.product; }));
  $('copy').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(text()); hint.textContent = hint.dataset.copied; }
    catch { hint.textContent = hint.dataset.opened; }
  });

  const top = document.querySelector('.totop');
  const onScroll = () => top.classList.toggle('on', scrollY > 700);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}
