// Bar tooltips and a filtered, paged ledger for /caught/. Without this script the page shows every finding.
(() => {
  const chart = document.querySelector('#categories');
  if (chart) {
    const tip = chart.querySelector('.tooltip');
    const show = (row) => {
      tip.textContent = `${row.dataset.label}: ${row.dataset.count} findings. ${row.dataset.definition}`;
      const c = chart.getBoundingClientRect(), r = row.getBoundingClientRect();
      tip.style.left = `${Math.max(0, Math.min(r.left - c.left + 12, c.width - 290))}px`;
      tip.style.top = `${r.bottom - c.top + 6}px`;
      tip.classList.add('on');
    };
    const hide = () => tip.classList.remove('on');
    chart.querySelectorAll('.bar-row').forEach((row) => {
      row.addEventListener('mouseenter', () => show(row));
      row.addEventListener('focus', () => show(row));
      row.addEventListener('mouseleave', hide);
      row.addEventListener('blur', hide);
    });
  }

  const ledger = document.querySelector('#ledger');
  if (!ledger) return;
  const PAGE = 30;
  const buttons = document.querySelectorAll('.filters button');
  const items = [...ledger.querySelectorAll('li')];
  const more = document.createElement('button');
  more.type = 'button';
  more.className = 'more';
  ledger.after(more);
  let filter = 'all', limit = PAGE;
  const render = () => {
    const matching = items.filter((li) => filter === 'all' || li.dataset.category === filter);
    items.forEach((li) => { li.hidden = true; });
    matching.slice(0, limit).forEach((li) => { li.hidden = false; });
    const left = matching.length - Math.min(limit, matching.length);
    more.hidden = left === 0;
    more.textContent = `Show ${Math.min(PAGE, left)} more · ${left} left`;
  };
  more.addEventListener('click', () => { limit += PAGE; render(); });
  buttons.forEach((button) => button.addEventListener('click', () => {
    filter = button.dataset.filter;
    limit = PAGE;
    buttons.forEach((b) => b.setAttribute('aria-pressed', String(b === button)));
    render();
  }));
  render();
})();
