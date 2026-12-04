(() => {
  const round = document.querySelector('[data-proto-round]')?.dataset ?? {};
  const title = round.title || 'Prototype';
  const opts = [...document.querySelectorAll('[data-option]')].map(el => ({
    id: el.dataset.option, name: el.dataset.name || '', note: el.dataset.note || '', el,
  }));
  if (!opts.length || document.getElementById('proto-shell')) return;

  const host = document.createElement('div');
  host.id = 'proto-shell';
  document.body.appendChild(host);
  const root = host.attachShadow({ mode: 'open' });

  const css = `
    :host { all: initial; }
    * { box-sizing: border-box; font-family: ui-sans-serif, system-ui, "Segoe UI", sans-serif; }
    button { all: unset; cursor: pointer; }
    .k { font: 11px ui-monospace, monospace; padding: 1px 5px; border: 1px solid #555; border-radius: 4px; color: #bbb; }
    .rec { font-size: 10px; letter-spacing: .04em; text-transform: uppercase; color: #1b1b1b; background: #f5c542; border-radius: 3px; padding: 1px 5px; font-weight: 700; }
    .pill { position: fixed; left: 50%; bottom: 18px; transform: translateX(-50%); z-index: 2147483647;
      background: rgba(22,22,22,.92); color: #eee; border-radius: 999px; padding: 5px; display: flex; gap: 4px; align-items: center;
      box-shadow: 0 6px 24px rgba(0,0,0,.35); backdrop-filter: blur(6px); transition: opacity .25s; font-size: 13px; }
    .pill.idle { opacity: .35; }
    .tab { width: 32px; height: 32px; border-radius: 999px; display: grid; place-items: center; font-weight: 700; color: #bbb; position: relative; }
    .tab:hover { background: #333; }
    .tab.on { background: #fff; color: #111; }
    .tab .dot { position: absolute; top: 3px; right: 3px; width: 7px; height: 7px; border-radius: 9px; background: #f5c542; }
    .name { padding: 0 12px 0 8px; white-space: nowrap; color: #ddd; }
    .info { width: 28px; height: 28px; border-radius: 999px; display: grid; place-items: center; color: #999; border: 1px solid #444; margin-right: 2px; font-size: 12px; }
    .card { position: fixed; left: 50%; bottom: 66px; transform: translateX(-50%); width: min(460px, 92vw); z-index: 2147483647;
      background: #161616; color: #ddd; border-radius: 12px; padding: 14px 16px; font-size: 13px; line-height: 1.45; box-shadow: 0 8px 30px rgba(0,0,0,.4); }
    .card h4 { margin: 0 0 2px; font-size: 14px; color: #fff; }
    .decides { color: #999; margin-bottom: 10px; }
    .row { display: flex; gap: 10px; padding: 4px 0; }
    .row > b { flex: none; width: 14px; color: #fff; }
    .keys { color: #777; margin-top: 10px; display: flex; gap: 4px; align-items: center; flex-wrap: wrap; }
  `;

  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const isRec = id => round.recommended === id;
  const fromHash = () => new URLSearchParams(location.hash.slice(1)).get('option');

  let current = opts.some(o => o.id === fromHash()) ? fromHash() : opts[0].id;
  let hidden = false, infoOpen = false, idleTimer;

  function render() {
    const active = opts.find(o => o.id === current);
    root.innerHTML = `<style>${css}</style>${hidden ? '' : `
      <div class="pill">
        ${opts.map(o => `<button class="tab ${o.id === current ? 'on' : ''}" data-id="${esc(o.id)}" title="${esc(o.name)}">${esc(o.id)}${isRec(o.id) ? '<span class="dot"></span>' : ''}</button>`).join('')}
        <span class="name">${esc(active.name)}</span>
        <button class="info" data-act="info" title="Info (I)">i</button>
      </div>
      ${infoOpen ? `<div class="card">
        <h4>${esc(title)}</h4>
        ${round.decides ? `<div class="decides">decides: ${esc(round.decides)}</div>` : ''}
        ${opts.map(o => `<div class="row"><b>${esc(o.id)}</b><div><strong>${esc(o.name)}</strong>${isRec(o.id) ? ' <span class="rec">recommended</span>' : ''}<br>${esc(o.note)}</div></div>`).join('')}
        <div class="keys"><span class="k">1</span>–<span class="k">${opts.length}</span> or <span class="k">←</span><span class="k">→</span> switch · <span class="k">H</span> hide · <span class="k">I</span> info</div>
      </div>` : ''}`}`;
    wake();
  }

  function wake() {
    const pill = root.querySelector('.pill');
    if (!pill) return;
    pill.classList.remove('idle');
    clearTimeout(idleTimer);
    idleTimer = setTimeout(() => { if (!infoOpen) root.querySelector('.pill')?.classList.add('idle'); }, 2500);
  }

  function select(id) {
    current = id;
    opts.forEach(o => { o.el.hidden = o.id !== id; });
    history.replaceState(history.state, '', '#option=' + encodeURIComponent(id));
    document.title = `${id} · ${title}`;
    render();
  }

  root.addEventListener('click', e => {
    const t = e.target.closest('[data-id],[data-act]');
    if (!t) return;
    if (t.dataset.id) select(t.dataset.id);
    else { infoOpen = !infoOpen; render(); }
  });
  root.addEventListener('mousemove', wake);

  addEventListener('keydown', e => {
    if (e.target.closest?.('input, textarea, select, [contenteditable]') || e.ctrlKey || e.metaKey || e.altKey) return;
    const i = opts.findIndex(o => o.id === current);
    const key = e.key.toLowerCase();
    if (/^[1-9]$/.test(key) && opts[+key - 1]) select(opts[+key - 1].id);
    else if (key === 'arrowright') select(opts[(i + 1) % opts.length].id);
    else if (key === 'arrowleft') select(opts[(i - 1 + opts.length) % opts.length].id);
    else if (key === 'h') { hidden = !hidden; render(); }
    else if (key === 'i') { infoOpen = !infoOpen; render(); }
    else return;
    e.preventDefault();
  });
  addEventListener('hashchange', () => {
    const id = fromHash();
    if (id && id !== current && opts.some(o => o.id === id)) select(id);
  });

  select(current);
})();
