/* ── Toast init ─────────────────────────────────────────────────────────── */
document.querySelectorAll('.sc-toast').forEach(function (el) {
  new bootstrap.Toast(el).show();
});

/* ── Theme toggle ───────────────────────────────────────────────────────── */
(function () {
  var icon = document.getElementById('themeIcon');
  function applyTheme(t) {
    document.documentElement.setAttribute('data-bs-theme', t);
    if (icon) icon.className = t === 'dark' ? 'bi bi-sun-fill' : 'bi bi-moon-fill';
  }
  applyTheme(localStorage.getItem('sc-theme') || 'dark');
  var btn = document.getElementById('themeToggle');
  if (btn) btn.addEventListener('click', function () {
    var next = document.documentElement.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark';
    localStorage.setItem('sc-theme', next);
    applyTheme(next);
  });
})();

/* ── Safe confirm dialogs (data-sc-confirm) ─────────────────────────────── */
/* Replaces onsubmit="return confirm('...')" — avoids XSS via JS string injection. */
document.addEventListener('submit', function (e) {
  var msg = e.target.dataset && e.target.dataset.scConfirm;
  if (msg && !confirm(msg)) e.preventDefault();
}, true);

/* ── Bootstrap tooltips (global) ─────────────────────────────────────── */
document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
  new bootstrap.Tooltip(el);
});

/* ── Field help popovers (.sc-help, templates/_help.html) ──────────────── */
/* One open at a time; click/tap toggles; outside tap, Esc and focus leaving close it.
   The popover is appended next to its button, so Tab reaches the "learn more" link. */
(function () {
  var open = null;
  function tip() {
    return open && document.getElementById(open.getAttribute('aria-describedby'));
  }
  function inside(node) {
    var t = tip();
    return open.contains(node) || (t && t.contains(node));
  }
  function close(refocus) {
    if (!open) return;
    var btn = open;
    open = null;
    bootstrap.Popover.getInstance(btn).hide();
    btn.setAttribute('aria-expanded', 'false');
    if (refocus) btn.focus();
  }
  document.querySelectorAll('button.sc-help').forEach(function (btn) {
    var pop = new bootstrap.Popover(btn, {
      trigger: 'manual', animation: false, html: true, placement: btn.hasAttribute('data-sc-help-up') ? 'top' : 'bottom',
      fallbackPlacements: ['top', 'bottom'], customClass: 'sc-help-popover', container: btn.parentElement,
      popperConfig: function (cfg) {   // keep a margin to the screen edge
        cfg.modifiers.push({ name: 'preventOverflow', options: { padding: 8 } });
        return cfg;
      },
      // A DOM node built with textContent: nothing here is parsed as HTML.
      content: function () {
        var box = document.createElement('div');
        box.textContent = btn.dataset.bsContent;
        if (btn.dataset.scHelpHref) {
          var a = document.createElement('a');
          a.href = btn.dataset.scHelpHref;
          a.target = '_blank';
          a.rel = 'noopener';
          a.className = 'd-inline-block mt-2';
          a.textContent = btn.dataset.scHelpMore;
          var line = document.createElement('div');
          line.appendChild(a);
          box.appendChild(line);
        }
        return box;
      }
    });
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      if (open === btn) { close(false); return; }
      close(false);
      open = btn;
      pop.show();
      btn.setAttribute('aria-expanded', 'true');
    });
  });
  // pointerdown, not click: iOS Safari does not fire click on non-interactive areas.
  document.addEventListener('pointerdown', function (e) { if (open && !inside(e.target)) close(false); });
  document.addEventListener('focusin', function (e) { if (open && !inside(e.target)) close(false); });
  // Capture phase, so Esc closes the popover and not the modal around it.
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || !open) return;
    e.preventDefault();
    e.stopPropagation();
    close(true);
  }, true);
  document.addEventListener('hide.bs.modal', function () { close(false); });
})();

/* ── Client-side table filter ─────────────────────────────────────────── */
document.querySelectorAll('[data-filter-for]').forEach(input => {
  const table = document.querySelector(input.dataset.filterFor);
  if (!table) return;
  const noResult = table.querySelector('[data-no-result]');
  input.addEventListener('input', () => {
    const q = input.value.toLowerCase();
    let visible = 0;
    if (table.hasAttribute('data-grouped')) {
      // Modo agrupado: cada <tbody> é uma unidade (grupo + filhos); casa se qualquer linha casar.
      table.querySelectorAll('tbody.sc-group').forEach(tb => {
        const match = tb.textContent.toLowerCase().includes(q);
        tb.style.display = match ? '' : 'none';
        if (match) visible++;
      });
      if (noResult) noResult.closest('tbody').style.display = visible === 0 ? '' : 'none';
      return;
    }
    table.querySelectorAll('tbody tr:not([data-no-result])').forEach(row => {
      const match = row.textContent.toLowerCase().includes(q);
      row.style.display = match ? '' : 'none';
      if (match) visible++;
    });
    if (noResult) noResult.style.display = visible === 0 ? '' : 'none';
  });
});

/* ── Sortable table columns ───────────────────────────────────────────── */
// Valor de ordenação de uma célula: data-sort-value quando existe, senão o texto.
const cellKey = c => (c?.dataset.sortValue ?? c?.textContent ?? '').trim();
document.querySelectorAll('table[data-sortable]').forEach(table => {
  let currentTh = null, asc = true;

  table.querySelectorAll('thead th[data-sort]').forEach(th => {
    th.style.cursor = 'pointer';
    th.style.userSelect = 'none';
    th.insertAdjacentHTML('beforeend', '<span class="sort-icon ms-1" style="font-size:.75em;opacity:.4;color:inherit">⇅</span>');

    th.addEventListener('click', () => {
      asc = currentTh === th ? !asc : true;
      currentTh = th;

      // reset all icons
      table.querySelectorAll('thead th .sort-icon').forEach(s => {
        s.textContent = '⇅'; s.style.opacity = '.4';
      });
      const icon = th.querySelector('.sort-icon');
      icon.textContent = asc ? '↑' : '↓';
      icon.style.opacity = '1';

      const colIndex = th.cellIndex;
      const type = th.dataset.sort; // "text" | "num" | "pct"
      const tbody = table.querySelector('tbody');
      if (table.hasAttribute('data-grouped')) {
        // Modo agrupado: ordena os <tbody> pela primeira linha; filhos acompanham o grupo.
        const units = Array.from(table.querySelectorAll('tbody.sc-group'));
        const key = tb => cellKey(tb.rows[0].cells[colIndex]);
        units.sort((a, b) => {
          const av = key(a), bv = key(b);
          const cmp = (type === 'num' || type === 'pct')
            ? (parseFloat(av) || 0) - (parseFloat(bv) || 0)
            : av.localeCompare(bv, 'pt-BR', { sensitivity: 'base' });
          return asc ? cmp : -cmp;
        });
        const anchor = table.querySelector('tbody:not(.sc-group)');
        units.forEach(u => table.insertBefore(u, anchor));
        return;
      }
      const rows = Array.from(tbody.querySelectorAll('tr')).filter(r => r.cells.length > 1);

      rows.sort((a, b) => {
        const av = cellKey(a.cells[colIndex]);
        const bv = cellKey(b.cells[colIndex]);
        let cmp;
        if (type === 'num' || type === 'pct') {
          cmp = (parseFloat(av) || 0) - (parseFloat(bv) || 0);
        } else {
          cmp = av.localeCompare(bv, 'pt-BR', { sensitivity: 'base' });
        }
        return asc ? cmp : -cmp;
      });
      rows.forEach(r => tbody.appendChild(r));
    });
  });
});

/* ── Grupo expansível na lista de rolos (Agrupar) ─────────────────────── */
document.querySelectorAll('tr.sc-group-row').forEach(head => {
  const toggle = () => {
    const open = head.getAttribute('aria-expanded') !== 'true';
    head.setAttribute('aria-expanded', open ? 'true' : 'false');
    head.closest('tbody').querySelectorAll('tr[data-group-child]').forEach(r => {
      r.classList.toggle('d-none', !open);
    });
  };
  head.addEventListener('click', e => {
    if (e.target.closest('.sc-stack-actions')) return;
    toggle();
  });
  head.addEventListener('keydown', e => {
    if (e.target.closest('.sc-stack-actions')) return;
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); }
  });
});

/* ── Print buttons (data-sc-print) ─────────────────────────────────────── */
/* Replaces onclick="window.print()" — inline handlers are blocked by the nonce CSP. */
document.addEventListener("click", function (e) {
  if (e.target.closest && e.target.closest("[data-sc-print]")) window.print();
});

/* ── Service worker ─────────────────────────────────────────────────────── */
/* Lets iOS treat the home-screen app as installed (camera permission persists). Fixed path,
   not url_for: a ?v= stamp would change the worker URL on every deploy. */
if ('serviceWorker' in navigator) window.addEventListener('load', function () {
  navigator.serviceWorker.register('/static/sw.js', {scope: '/'}).catch(function () {});
});
