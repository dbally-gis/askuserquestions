// Bar tooltips and a filtered, paged ledger for data posts (/caught/, /gaps/). Without this script the page shows every finding.
(() => {
  document.querySelectorAll('figure.chart').forEach((chart) => {
    const tip = chart.querySelector('.tooltip');
    if (!tip) return;
    const show = (row) => {
      tip.textContent = `${row.dataset.label}: ${Number(row.dataset.count).toLocaleString()} ${row.dataset.unit || 'items'}. ${row.dataset.definition}`;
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
  });


  document.querySelectorAll('.steal .copy').forEach((btn) => btn.addEventListener('click', async () => {
    const text = document.getElementById(btn.dataset.copy)?.innerText || '';
    try { await navigator.clipboard.writeText(text); btn.textContent = 'Copied'; }
    catch { const r = document.createRange(); r.selectNodeContents(document.getElementById(btn.dataset.copy)); const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); btn.textContent = 'Selected: press Cmd+C or Ctrl+C'; }
    btn.classList.add('done'); setTimeout(() => { btn.textContent = 'Copy'; btn.classList.remove('done'); }, 1800);
  }));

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
