
(function () {
  'use strict';
  var DATA = JSON.parse(document.getElementById('data').textContent);
  var M = DATA.meta, PAGES = DATA.pages, Q = {}, TERMS = DATA.terms;
  DATA.questions.forEach(function (q) { Q[q.id] = q; });
  var byId = {}; PAGES.forEach(function (p, i) { p.i = i; byId[p.id] = p; });
  var $ = function (id) { return document.getElementById(id); };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }

  // ---------- saved progress (this browser only; never required) ----------
  var KEY = M.store, S = { visited: {}, q: {}, known: {}, last: null, theme: 'auto' };
  try { var raw = localStorage.getItem(KEY); if (raw) { var o = JSON.parse(raw); for (var k in o) S[k] = o[k]; } } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

  // ---------- theme ----------
  function applyTheme() {
    if (S.theme === 'auto') document.documentElement.removeAttribute('data-theme');
    else document.documentElement.setAttribute('data-theme', S.theme);
    $('themeBtn').textContent = 'Theme: ' + {auto: 'Auto', light: 'Light', dark: 'Dark'}[S.theme];
  }
  $('themeBtn').addEventListener('click', function () { S.theme = {auto: 'light', light: 'dark', dark: 'auto'}[S.theme] || 'auto'; applyTheme(); save(); });
  applyTheme();

  // ---------- contents ----------
  $('bookName').textContent = M.book;
  $('chName').textContent = 'Chapter ' + M.chapter + ': ' + M.title;
  var GROUPS = [['Chapter', ['home', 'text']], ['Study', ['terms', 'case', 'questions']], ['Back matter', ['refs', 'about']]];
  function group(p) {
    if (p.id === 'references') return 'Back matter';
    if (p.kind === 'about') return 'Back matter';
    if (p.kind === 'terms' || p.kind === 'case' || p.kind === 'questions') return 'Study';
    return 'Chapter';
  }
  function qStats(ids) { var a = 0, c = 0; ids.forEach(function (id) { var s = S.q[id]; if (s && s.done) { a++; if (s.ok) c++; } }); return {a: a, c: c, n: ids.length}; }
  function status(p) {
    if (p.qids) { var s = qStats(p.qids); return {t: s.c + '/' + s.n, done: s.c === s.n}; }
    if (p.kind === 'terms') { var k = Object.keys(S.known).length; return {t: k + '/' + TERMS.length, done: k === TERMS.length}; }
    if (p.kind === 'text' && S.visited[p.id]) return {t: '✓', done: true};
    return {t: '', done: false};
  }
  function drawToc(cur) {
    var h = '';
    ['Chapter', 'Study', 'Back matter'].forEach(function (g) {
      h += '<div><h2>' + g + '</h2><ol>';
      PAGES.forEach(function (p) {
        if (group(p) !== g) return;
        var st = status(p);
        h += '<li><a href="#' + p.id + '"' + (p.id === cur ? ' aria-current="page"' : '') + '><span>' + esc(p.title) + '</span><span class="st' + (st.done ? ' done' : '') + '">' + st.t + '</span></a></li>';
      });
      h += '</ol></div>';
    });
    $('toc').innerHTML = h;
    var textPages = PAGES.filter(function (p) { return p.kind === 'text'; });
    var read = textPages.filter(function (p) { return S.visited[p.id]; }).length;
    var qs = qStats(Object.keys(Q));
    var pct = Math.round(100 * (read / textPages.length * 0.5 + qs.c / qs.n * 0.5));
    $('meterText').textContent = read + ' of ' + textPages.length + ' pages read · ' + qs.c + ' of ' + qs.n + ' questions correct';
    $('meterBar').style.width = pct + '%';
  }

  // ---------- page renderers ----------
  function home() {
    var textPages = PAGES.filter(function (p) { return p.kind === 'text'; });
    var read = textPages.filter(function (p) { return S.visited[p.id]; }).length;
    var qs = qStats(Object.keys(Q)), known = Object.keys(S.known).length;
    var cont = S.last && byId[S.last] && S.last !== 'home' ? byId[S.last] : null;
    var latest = '';
    return '<div class="hero"><p class="eyebrow">' + esc(M.book) + '</p><h1>Chapter ' + esc(M.chapter) + ': ' + esc(M.title) + '</h1>' +
      '<p class="byline">' + esc(M.author) + ' · ' + esc(M.org) + ' · ' + esc(M.licence) + '</p><p class="version">Version: ' + esc(M.version) + '</p></div>' +
      '<div class="stats"><div class="stat"><b>' + read + '/' + textPages.length + '</b><span>pages read</span></div>' +
      '<div class="stat"><b>' + qs.c + '/' + qs.n + '</b><span>questions correct</span></div>' +
      '<div class="stat"><b>' + known + '/' + TERMS.length + '</b><span>key terms known</span></div></div>' +
      '<div class="actions">' + (cont ? '<a class="btn" href="#' + cont.id + '">Continue: ' + esc(cont.title) + '</a><a class="btn ghost" href="#outcomes">Start from the beginning</a>'
        : '<a class="btn" href="#outcomes">Start reading</a><a class="btn ghost" href="#terms">Study key terms</a><a class="btn pptx-btn" href="Ch36_Eye_and_Ear_Disorders_Lecture_Presentation.pptx" download="Ch36_Eye_and_Ear_Disorders_Lecture_Presentation.pptx">&#11015; Lecture Slides (.PPTX)</a>') + '</div>' +
      '<div class="note"><h3>How to use this interactive textbook</h3><ul>' +
      '' +
      '<li>Read the chapter page by page, then try the case studies and practice questions. Each answer comes with a rationale that links back to the section that teaches it.</li>' +
      '<li><b>Going Deeper</b> boxes are required for RN students and optional for practical nursing students. Questions tagged <span class="tag rn">RN</span> are written at RN level; <span class="tag">Core</span> questions are for everyone.</li>' +
      '<li>Your progress is saved in this browser on this device only. It may not be kept in a private window, and it is never sent anywhere.</li>' +
      '</ul></div>' +
      '';
  }
  function optKey(i) { return String.fromCharCode(97 + i); }
  function qHtml(q) {
    var s = S.q[q.id] || {sel: [], done: false};
    var h = '<article class="q" id="' + q.id + '" aria-labelledby="' + q.id + '-n"><div class="qn"><span id="' + q.id + '-n">Question ' + q.n + '</span><span class="tag' + (q.tag === 'RN' ? ' rn' : '') + '">' + q.tag + '</span></div>' +
      '<p class="stem">' + q.stem + '</p>' + (q.multi && !/select all/i.test(q.stem) ? '<p class="hint">Select all that apply.</p>' : '') + '<div class="opts" role="group" aria-label="Answer options">';
    q.opts.forEach(function (o, i) {
      var k = optKey(i), sel = s.sel.indexOf(k) > -1, cls = 'opt' + (q.multi ? ' multi' : ''), mk = '';
      if (s.done) {
        var right = q.ans.indexOf(k) > -1;
        if (right) { cls += ' correct'; mk = sel ? 'Correct' : 'Answer'; }
        else if (sel) { cls += ' wrong'; mk = 'Incorrect'; }
      }
      h += '<button type="button" class="' + cls + '" data-q="' + q.id + '" data-k="' + k + '" aria-pressed="' + sel + '"' + (s.done ? ' disabled' : '') + '><span class="k" aria-hidden="true">' + k + '</span><span>' + o + '</span><span class="mk">' + mk + '</span></button>';
    });
    h += '</div><div class="qact">' + (s.done ? '<button type="button" class="btn ghost" data-retry="' + q.id + '">Try again</button>'
      : '<button type="button" class="btn" data-check="' + q.id + '"' + (s.sel.length ? '' : ' disabled') + '>Check answer</button>') + '</div><div aria-live="polite">';
    if (s.done) {
      h += '<div class="fb ' + (s.ok ? 'ok' : 'no') + '"><strong class="v">' + (s.ok ? 'Correct.' : 'Not quite. The answer is ' + q.ans.join(', ') + '.') + '</strong><p>' + q.rat + '</p></div>';
    }
    return h + '</div></article>';
  }
  function scoreLine(ids) { var s = qStats(ids); return '<span class="score" id="score">' + s.c + ' of ' + s.n + ' correct · ' + s.a + ' answered</span>'; }
  function questionsPage(p) {
    var h = '<p class="eyebrow">Practice</p><h2 class="title" tabindex="-1">' + esc(p.title) + '</h2>';
    if (p.kind === 'case') {
      h += '<div class="chart"><div class="lbl">Case study</div><p>' + p.case + '</p><p class="fict">Names and details are fictional; this is a composite story.</p></div>';
    }
    h += '<div class="qhead">' + scoreLine(p.qids) + '<button type="button" class="chipbtn" data-reset="' + p.id + '">Reset these questions</button></div>';
    p.qids.forEach(function (id) { h += qHtml(Q[id]); });
    return h;
  }
  var deck = {mode: 'all', i: 0, back: false, order: null};
  function deckList() {
    var list = (deck.order || TERMS.map(function (_, i) { return i; }));
    return deck.mode === 'learning' ? list.filter(function (i) { return !S.known[i]; }) : list;
  }
  function termsPage() {
    var list = deckList(); if (deck.i >= list.length) deck.i = 0;
    var t = list.length ? TERMS[list[deck.i]] : null, known = Object.keys(S.known).length;
    var h = '<p class="eyebrow">Study</p><h2 class="title" tabindex="-1">Key Terms</h2><p>Say the definition to yourself, then turn the card to check.</p>' +
      '<div class="deckbar"><div class="seg" role="group" aria-label="Which cards"><button type="button" data-mode="all" aria-pressed="' + (deck.mode === 'all') + '">All ' + TERMS.length + '</button>' +
      '<button type="button" data-mode="learning" aria-pressed="' + (deck.mode === 'learning') + '">Still learning ' + (TERMS.length - known) + '</button></div>' +
      '<span class="score">' + (list.length ? 'Card ' + (deck.i + 1) + ' of ' + list.length : '') + ' · ' + known + ' known</span></div>';
    if (!t) h += '<div class="note"><p>You have marked every term as known. Switch to “All” to review them again.</p></div>';
    else {
      h += '<button type="button" class="flash' + (deck.back ? ' back' : '') + '" id="card" aria-live="polite">' + (deck.back
        ? '<span><span class="def">' + t.d + '</span><span class="tip">' + t.t + '</span></span>'
        : '<span><span class="term">' + t.t + '</span><span class="tip">Tap or press Space to turn the card</span></span>') + '</button>' +
        '<div class="deckact"><button type="button" class="btn ghost" data-deck="prev">← Back</button><button type="button" class="btn ghost" data-deck="again">Still learning</button>' +
        '<button type="button" class="btn okb" data-deck="know">I know this</button><button type="button" class="btn ghost" data-deck="shuffle">Shuffle</button></div>';
    }
    h += '<details class="all"><summary>See all ' + TERMS.length + ' terms</summary><dl>';
    TERMS.forEach(function (x, i) { h += '<dt>' + x.t + (S.known[i] ? '<span class="ok">✓ known</span>' : '') + '</dt><dd>' + x.d + '</dd>'; });
    return h + '</dl></details>';
  }
  function aboutPage() { return DATA.pages.filter(function(p){return p.kind==="about";})[0].html +
      '<h3>Your progress</h3><p>Progress is saved only in this browser on this device.</p><p><button type="button" class="btn ghost" id="resetAll">Clear all saved progress</button></p>';
  }
  function render(id, anchor) {
    var p = byId[id] || byId.home, h;
    if (p.kind === 'home') h = home();
    else if (p.kind === 'text') h = '<p class="eyebrow">Chapter ' + esc(M.chapter) + '</p><h2 class="title" tabindex="-1">' + esc(p.title) + '</h2>' + p.html;
    else if (p.kind === 'terms') h = termsPage();
    else if (p.kind === 'case' || p.kind === 'questions') h = questionsPage(p);
    else h = aboutPage();
    $('page').innerHTML = h;
    var prev = PAGES[p.i - 1], next = PAGES[p.i + 1];
    $('pager').innerHTML = (prev ? '<a href="#' + prev.id + '"><span>Previous</span><b>← ' + esc(prev.title) + '</b></a>' : '') +
      (next ? '<a class="next" href="#' + next.id + '"><span>Next</span><b>' + esc(next.title) + ' →</b></a>' : '');
    $('topTitle').textContent = p.title;
    document.title = p.title + ' · Chapter ' + M.chapter + ': ' + M.title;
    if (p.kind === 'text') S.visited[p.id] = true;
    S.last = p.id; save(); drawToc(p.id); closeMenu();
    var el = anchor && document.getElementById(anchor);
    if (el) el.scrollIntoView(); else window.scrollTo(0, 0);
    var t = el || document.querySelector('#page .title') || document.querySelector('#page h1');
    if (t && !el) { t.setAttribute('tabindex', '-1'); t.focus({preventScroll: true}); }
  }
  var current = null;
  function route() {
    var h = decodeURIComponent(location.hash.slice(1));
    if (byId[h]) { current = h; render(h); return; }
    if (h) {  // an anchor inside a page (figure, table, question)
      var owner = PAGES.filter(function (p) { return p.html && p.html.indexOf('id="' + h + '"') > -1; })[0] ||
                  PAGES.filter(function (p) { return p.qids && p.qids.indexOf(h) > -1; })[0];
      if (owner) {
        if (owner.id === current) { var el = document.getElementById(h); if (el) { el.scrollIntoView(); return; } }
        current = owner.id; render(owner.id, h); return;
      }
    }
    current = 'home'; render('home');
  }
  window.addEventListener('hashchange', route);

  // ---------- interactions ----------
  document.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var d = b.dataset;
    if (d.q && d.k) {
      var q = Q[d.q], s = S.q[q.id] || (S.q[q.id] = {sel: [], done: false});
      if (s.done) return;
      if (q.multi) { var i = s.sel.indexOf(d.k); if (i > -1) s.sel.splice(i, 1); else s.sel.push(d.k); }
      else s.sel = [d.k];
      save(); refreshQ(q.id); return;
    }
    if (d.check) {
      var q2 = Q[d.check], s2 = S.q[q2.id];
      s2.done = true; s2.ok = s2.sel.slice().sort().join() === q2.ans.slice().sort().join();
      save(); refreshQ(q2.id, true); drawToc(current); return;
    }
    if (d.retry) { S.q[d.retry] = {sel: [], done: false}; save(); refreshQ(d.retry); drawToc(current); return; }
    if (d.reset) { byId[d.reset].qids.forEach(function (id) { delete S.q[id]; }); save(); render(d.reset); return; }
    if (d.mode) { deck.mode = d.mode; deck.i = 0; deck.back = false; render('terms'); return; }
    if (b.id === 'card') { deck.back = !deck.back; render('terms'); var c = $('card'); if (c) c.focus(); return; }
    if (d.deck) {
      var list = deckList();
      if (d.deck === 'know' && list.length) S.known[list[deck.i]] = true;
      if (d.deck === 'again' && list.length) delete S.known[list[deck.i]];
      if (d.deck === 'prev') deck.i = Math.max(0, deck.i - 1);
      else if (d.deck === 'shuffle') { var o = TERMS.map(function (_, i) { return i; }); for (var j = o.length - 1; j > 0; j--) { var r = Math.floor(Math.random() * (j + 1)); var tmp = o[j]; o[j] = o[r]; o[r] = tmp; } deck.order = o; deck.i = 0; }
      else if (d.deck === 'know' && deck.mode === 'learning') { /* the known card leaves the list; stay at the same index */ }
      else deck.i = (deck.i + 1) % Math.max(1, list.length);
      deck.back = false; save(); render('terms'); var c2 = $('card'); if (c2) c2.focus(); return;
    }
    if (b.id === 'resetAll') { S.visited = {}; S.q = {}; S.known = {}; S.last = null; save(); render('about'); return; }
    if (b.classList.contains('zoom')) { var img = b.querySelector('img'); $('zoomImg').src = img.src; $('zoomImg').alt = img.alt; $('zoomer').showModal(); return; }
    if (b.id === 'zoomClose') { $('zoomer').close(); return; }
  });
  $('zoomer').addEventListener('click', function (e) { if (e.target === this) this.close(); });
  function refreshQ(id, announce) {
    var el = document.getElementById(id); if (!el) return;
    var tmp = document.createElement('div'); tmp.innerHTML = qHtml(Q[id]);
    el.replaceWith(tmp.firstChild);
    var sc = $('score'); if (sc) sc.outerHTML = scoreLine(byId[current].qids);
    var f = document.querySelector('#' + id + ' .qact button'); if (announce && f) f.focus({preventScroll: true});
  }

  // ---------- menu (small screens) ----------
  function closeMenu() { $('side').classList.remove('open'); $('scrim').hidden = true; $('menuBtn').setAttribute('aria-expanded', 'false'); }
  $('menuBtn').addEventListener('click', function () { var o = !$('side').classList.contains('open'); $('side').classList.toggle('open', o); $('scrim').hidden = !o; this.setAttribute('aria-expanded', String(o)); });
  $('scrim').addEventListener('click', closeMenu);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });

  // ---------- search ----------
  var IDX = PAGES.map(function (p) {
    var d = document.createElement('div'), h = p.html || '';
    if (p.qids) h = (p.case || '') + p.qids.map(function (id) { var q = Q[id]; return q.stem + ' ' + q.opts.join(' ') + ' ' + q.rat; }).join(' ');
    if (p.kind === 'terms') h = TERMS.map(function (t) { return t.t + ': ' + t.d; }).join(' ');
    d.innerHTML = h.replace(/<img[^>]*>/g, '').replace(/<\/(p|li|h3|td|th|caption|div|dt|dd|figcaption)>/g, ' $&');
    return {p: p, text: (d.textContent || '').replace(/\s+/g, ' ')};
  });
  $('q').addEventListener('input', function () {
    var v = this.value.trim(), box = $('results');
    if (v.length < 2) { box.hidden = true; $('toc').hidden = false; return; }
    var lv = v.toLowerCase(), out = [];
    IDX.forEach(function (x) {
      var lt = x.text.toLowerCase(), i = lt.indexOf(lv); if (i < 0) return;
      var n = lt.split(lv).length - 1, a = Math.max(0, i - 50), snip = x.text.slice(a, i + v.length + 70);
      var hi = esc(snip).replace(new RegExp(esc(v).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'ig'), function (m) { return '<mark>' + m + '</mark>'; });
      out.push('<a href="#' + x.p.id + '"><b>' + esc(x.p.title) + '</b><span>' + (a ? '…' : '') + hi + '…</span><span class="eyebrow">' + n + (n === 1 ? ' match' : ' matches') + '</span></a>');
    });
    box.innerHTML = out.length ? out.join('') : '<p class="none">No matches in this chapter.</p>';
    box.hidden = false; $('toc').hidden = true;
  });
  $('results').addEventListener('click', function (e) { if (e.target.closest('a')) { $('q').value = ''; $('results').hidden = true; $('toc').hidden = false; } });

  route();
})();
