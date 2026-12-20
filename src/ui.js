/* ГеоСервис · прототип: мобильное меню и комментарии */
(function () {
  var PAGE = (location.pathname.split('/').pop() || 'index.html');
  var KEY = 'geo-comments-v1', NAMEKEY = 'geo-comments-author';
  var IS_TOC = PAGE === '_contents.html';

  /* ---------- мобильное меню ---------- */
  document.querySelectorAll('.burger').forEach(function (b) {
    b.setAttribute('role', 'button'); b.setAttribute('tabindex', '0');
    b.addEventListener('click', function () { document.body.classList.toggle('menu-open'); });
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') document.body.classList.remove('menu-open'); });

  /* ---------- хранилище ---------- */
  function loadAll() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function saveAll(d) { localStorage.setItem(KEY, JSON.stringify(d)); }
  function list() { return loadAll()[PAGE] || []; }
  function setList(arr) { var d = loadAll(); d[PAGE] = arr; saveAll(d); }
  function uid() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function fmt(t) { var d = new Date(t); return d.toLocaleDateString('ru-RU', { day: 'numeric', month: 'short' }) + ', ' + d.toLocaleTimeString('ru-RU', { hour: '2-digit', minute: '2-digit' }); }
  function author() { return localStorage.getItem(NAMEKEY) || ''; }

  /* ---------- привязка к элементу ---------- */
  function pathOf(el) {
    var p = [];
    while (el && el !== document.body && el.nodeType === 1) {
      var i = 1, s = el; while ((s = s.previousElementSibling)) i++;
      p.unshift(el.tagName.toLowerCase() + ':nth-child(' + i + ')'); el = el.parentElement;
    }
    return 'body > ' + p.join(' > ');
  }
  function posOf(c) {
    var el = null; try { el = document.querySelector(c.sel); } catch (e) {}
    if (el) { var r = el.getBoundingClientRect(); if (r.width || r.height) return { x: r.left + scrollX + r.width * c.fx, y: r.top + scrollY + r.height * c.fy }; }
    return { x: c.px * document.documentElement.clientWidth, y: c.py };
  }

  /* ---------- интерфейс ---------- */
  var root = document.createElement('div'); root.className = 'cm-root';
  root.innerHTML =
    '<div class="cm-layer"></div>' +
    '<div class="cm-hint">Кликните по месту на странице, чтобы оставить комментарий · Esc — отмена</div>' +
    '<aside class="cm-panel"><div class="cm-head"><b>Комментарии</b><span class="cm-page"></span><button class="cm-x" title="Закрыть">✕</button></div>' +
    '<div class="cm-tools"><button class="cm-add cm-primary">+ Добавить</button><label class="cm-chk"><input type="checkbox" class="cm-showres"> Решённые</label></div>' +
    '<div class="cm-list"></div>' +
    '<div class="cm-foot"><button class="cm-exp">Скачать файл</button><button class="cm-imp">Загрузить файл</button><button class="cm-copy">Копировать текстом</button><button class="cm-clear">Очистить страницу</button>' +
    '<p>Комментарии хранятся в этом браузере. Чтобы передать их, скачайте файл и загрузите его на другом устройстве: комментарии объединятся.</p></div>' +
    '<input type="file" accept=".json,application/json" class="cm-file" hidden></aside>' +
    '<button class="cm-fab"><span>Комментарии</span><i class="cm-count">0</i></button>';
  document.body.appendChild(root);
  var $ = function (s) { return root.querySelector(s); };
  var layer = $('.cm-layer'), panel = $('.cm-panel'), listEl = $('.cm-list');
  $('.cm-page').textContent = PAGE;
  if (IS_TOC) { $('.cm-add').style.display = 'none'; $('.cm-clear').textContent = 'Удалить все комментарии'; $('.cm-page').textContent = 'все страницы'; }

  var adding = false, openId = null;
  function setAdding(v) { adding = v; document.body.classList.toggle('cm-adding', v); }
  function togglePanel(v) { root.classList.toggle('cm-open', v === undefined ? !root.classList.contains('cm-open') : v); render(); }

  function counts() {
    var d = loadAll(), n = 0; for (var k in d) if (IS_TOC || k === PAGE) d[k].forEach(function (c) { if (!c.done) n++; });
    $('.cm-count').textContent = n; $('.cm-count').style.display = n ? '' : 'none';
  }

  function render() {
    counts();
    var showRes = $('.cm-showres').checked;
    /* булавки */
    layer.innerHTML = '';
    if (!IS_TOC) list().forEach(function (c, i) {
      if (c.done && !showRes) return;
      var p = posOf(c), pin = document.createElement('button');
      pin.className = 'cm-pin' + (c.done ? ' done' : '') + (openId === c.id ? ' on' : '');
      pin.style.left = p.x + 'px'; pin.style.top = p.y + 'px'; pin.textContent = i + 1;
      pin.title = (c.author ? c.author + ': ' : '') + c.text;
      pin.onclick = function (e) { e.stopPropagation(); openId = c.id; togglePanel(true); var it = listEl.querySelector('[data-id="' + c.id + '"]'); if (it) it.scrollIntoView({ block: 'nearest' }); };
      layer.appendChild(pin);
    });
    /* список */
    var html = '';
    if (IS_TOC) {
      var d = loadAll(), any = false;
      Object.keys(d).sort().forEach(function (pg) {
        var arr = d[pg].filter(function (c) { return showRes || !c.done; }); if (!arr.length) return; any = true;
        html += '<a class="cm-grp" href="' + esc(pg) + '">' + esc(pg) + ' · ' + arr.length + '</a>';
        arr.forEach(function (c) { html += item(c, d[pg].indexOf(c) + 1, true); });
      });
      if (!any) html = '<p class="cm-empty">Комментариев пока нет. Откройте любую страницу и нажмите «Комментарии».</p>';
    } else {
      var arr = list();
      arr.forEach(function (c, i) { if (showRes || !c.done) html += item(c, i + 1, false); });
      if (!html) html = '<p class="cm-empty">На этой странице комментариев нет. Нажмите «+ Добавить» или клавишу C и кликните по нужному месту.</p>';
    }
    listEl.innerHTML = html;
  }
  function item(c, n, ro) {
    var rep = (c.replies || []).map(function (r) { return '<div class="cm-rep"><b>' + esc(r.author || 'Без имени') + '</b> <span>' + fmt(r.t) + '</span><p>' + esc(r.text) + '</p></div>'; }).join('');
    return '<div class="cm-item' + (c.done ? ' done' : '') + (openId === c.id ? ' on' : '') + '" data-id="' + c.id + '">' +
      '<div class="cm-meta"><i>' + n + '</i><b>' + esc(c.author || 'Без имени') + '</b><span>' + fmt(c.t) + (c.w ? ' · ' + c.w + ' px' : '') + '</span></div>' +
      '<p>' + esc(c.text) + '</p>' + rep +
      (ro ? '' : '<div class="cm-act"><button data-a="go">Показать</button><button data-a="reply">Ответить</button><button data-a="done">' + (c.done ? 'Вернуть' : 'Решено') + '</button><button data-a="del">Удалить</button></div>') + '</div>';
  }

  /* редактор нового комментария / ответа */
  function editor(x, y, onSave) {
    var old = root.querySelector('.cm-edit'); if (old) old.remove();
    var ed = document.createElement('div'); ed.className = 'cm-edit';
    ed.innerHTML = '<input class="cm-name" placeholder="Ваше имя" value="' + esc(author()) + '"><textarea placeholder="Комментарий…" rows="3"></textarea>' +
      '<div class="cm-act"><button class="cm-primary" data-a="ok">Сохранить</button><button data-a="cancel">Отмена</button><span>⌘/Ctrl + Enter</span></div>';
    var vw = document.documentElement.clientWidth;
    ed.style.left = Math.max(8, Math.min(x + 14, scrollX + vw - 300)) + 'px'; ed.style.top = (y + 14) + 'px';
    root.appendChild(ed);
    var ta = ed.querySelector('textarea'); ta.focus();
    function save() {
      var t = ta.value.trim(); if (!t) return;
      var nm = ed.querySelector('.cm-name').value.trim(); localStorage.setItem(NAMEKEY, nm);
      onSave(t, nm); ed.remove();
    }
    ed.addEventListener('click', function (e) { e.stopPropagation(); var a = e.target.dataset.a; if (a === 'ok') save(); if (a === 'cancel') ed.remove(); });
    ta.addEventListener('keydown', function (e) { if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) save(); if (e.key === 'Escape') ed.remove(); });
  }

  /* клик по странице в режиме добавления */
  document.addEventListener('click', function (e) {
    if (!adding || root.contains(e.target)) return;
    e.preventDefault(); e.stopPropagation(); setAdding(false);
    var el = e.target, r = el.getBoundingClientRect();
    var c = { id: uid(), sel: pathOf(el), fx: r.width ? (e.clientX - r.left) / r.width : 0, fy: r.height ? (e.clientY - r.top) / r.height : 0,
      px: e.pageX / document.documentElement.clientWidth, py: e.pageY, w: document.documentElement.clientWidth, done: false, replies: [] };
    editor(e.pageX, e.pageY, function (text, nm) { c.text = text; c.author = nm; c.t = Date.now(); var a = list(); a.push(c); setList(a); openId = c.id; togglePanel(true); });
  }, true);

  /* кнопки */
  $('.cm-fab').onclick = function () { togglePanel(); };
  $('.cm-x').onclick = function () { togglePanel(false); };
  $('.cm-add').onclick = function () { setAdding(!adding); };
  $('.cm-showres').onchange = render;
  listEl.addEventListener('click', function (e) {
    var a = e.target.dataset.a, it = e.target.closest('.cm-item'); if (!a || !it) return;
    var arr = list(), c = arr.filter(function (x) { return x.id === it.dataset.id; })[0]; if (!c) return;
    if (a === 'go') { var p = posOf(c); openId = c.id; scrollTo({ top: p.y - innerHeight / 3, behavior: 'smooth' }); render(); return; }
    if (a === 'done') c.done = !c.done;
    if (a === 'del') { if (!confirm('Удалить комментарий?')) return; arr.splice(arr.indexOf(c), 1); }
    if (a === 'reply') { var r = it.getBoundingClientRect(); editor(r.left + scrollX - 300, r.top + scrollY, function (text, nm) { var l = list(), cc = l.filter(function (x) { return x.id === c.id; })[0]; (cc.replies = cc.replies || []).push({ text: text, author: nm, t: Date.now() }); setList(l); render(); }); return; }
    setList(arr); render();
  });
  $('.cm-exp').onclick = function () {
    var blob = new Blob([JSON.stringify({ project: 'ГеоСервис · прототип', exported: new Date().toISOString(), comments: loadAll() }, null, 2)], { type: 'application/json' });
    var a = document.createElement('a'); a.href = URL.createObjectURL(blob);
    a.download = 'geoservis-comments-' + new Date().toISOString().slice(0, 10) + '.json'; document.body.appendChild(a); a.click(); a.remove();
  };
  $('.cm-imp').onclick = function () { $('.cm-file').click(); };
  $('.cm-file').onchange = function () {
    var f = this.files[0]; if (!f) return; var rd = new FileReader();
    rd.onload = function () {
      try {
        var inc = JSON.parse(rd.result); inc = inc.comments || inc; var d = loadAll(), added = 0;
        Object.keys(inc).forEach(function (pg) {
          var cur = d[pg] || [], ids = {}; cur.forEach(function (c) { ids[c.id] = c; });
          inc[pg].forEach(function (c) {
            if (!ids[c.id]) { cur.push(c); added++; return; }
            var ex = ids[c.id], seen = {}; (ex.replies || []).forEach(function (r) { seen[r.t + r.text] = 1; });
            (c.replies || []).forEach(function (r) { if (!seen[r.t + r.text]) { (ex.replies = ex.replies || []).push(r); added++; } });
            ex.done = ex.done || c.done;
          });
          cur.sort(function (a, b) { return a.t - b.t; }); d[pg] = cur;
        });
        saveAll(d); render(); alert('Загружено новых записей: ' + added);
      } catch (e) { alert('Не удалось прочитать файл'); }
    };
    rd.readAsText(f); this.value = '';
  };
  $('.cm-copy').onclick = function () {
    var d = loadAll(), out = [];
    Object.keys(d).sort().forEach(function (pg) {
      if (!IS_TOC && pg !== PAGE) return; if (!d[pg].length) return;
      out.push('— ' + pg);
      d[pg].forEach(function (c, i) {
        out.push((i + 1) + '. ' + (c.done ? '[решено] ' : '') + (c.author || 'Без имени') + ': ' + c.text);
        (c.replies || []).forEach(function (r) { out.push('   ↳ ' + (r.author || 'Без имени') + ': ' + r.text); });
      });
      out.push('');
    });
    var txt = out.join('\n') || 'Комментариев нет';
    (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () { alert('Скопировано'); }, function () { prompt('Скопируйте текст:', txt); });
  };
  $('.cm-clear').onclick = function () {
    if (IS_TOC) { if (confirm('Удалить все комментарии на всех страницах? Отменить будет нельзя.')) { saveAll({}); render(); } return; }
    if (confirm('Удалить все комментарии на этой странице?')) { setList([]); render(); }
  };

  document.addEventListener('keydown', function (e) {
    var tag = (e.target.tagName || '').toLowerCase(); if (tag === 'input' || tag === 'textarea') return;
    if (e.key === 'Escape') setAdding(false);
    if ((e.key === 'c' || e.key === 'с' || e.key === 'C' || e.key === 'С') && !e.metaKey && !e.ctrlKey && !IS_TOC) { togglePanel(true); setAdding(true); }
  });
  var rt; addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(render, 120); });
  addEventListener('load', render);
  addEventListener('storage', function (e) { if (e.key === KEY) render(); });
  render();
})();
