
(function(){
'use strict';
var D = JSON.parse(document.getElementById('data').textContent);
var M = D.meta, P = D.pages, Q = {}, LETTERS = 'abcdef';
D.questions.forEach(function(q){ Q[q.id] = q; });
var byId = {}; P.forEach(function(p, i){ p.i = i; byId[p.id] = p; });

/* ---------- storage (always wrapped) ---------- */
var S = {read:{}, ans:{}, still:{}, theme:'auto'};
function load(){ try { var raw = localStorage.getItem(M.store); if (raw) { var o = JSON.parse(raw); for (var k in o) S[k] = o[k]; } } catch(e) {} }
function save(){ try { localStorage.setItem(M.store, JSON.stringify(S)); } catch(e) {} }
load();

/* ---------- helpers ---------- */
function el(tag, attrs, html){ var e = document.createElement(tag); if (attrs) for (var k in attrs) e.setAttribute(k, attrs[k]); if (html != null) e.innerHTML = html; return e; }
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
function strip(h){ var d = document.createElement('div'); d.innerHTML = h; return d.textContent || ''; }
var textPages = P.filter(function(p){ return p.kind === 'text' || p.kind === 'about' || p.kind === 'home' || p.kind === 'terms'; });
var qPages = P.filter(function(p){ return p.qids; });
var allQ = D.questions.length;

/* ---------- header / sidebar static ---------- */
document.getElementById('bookTitle').textContent = M.book;
document.getElementById('sideBook').textContent = M.book;
document.getElementById('sideChapter').textContent = 'Chapter ' + M.chapter + ': ' + M.title;

function groupOf(p){
  if (p.kind === 'case' || p.kind === 'questions' || p.id === 'terms' || p.id === 'summary') return 'Study';
  if (p.id === 'references' || p.id === 'about') return 'Back matter';
  return 'Chapter';
}
function qScore(p){ var c = 0; p.qids.forEach(function(id){ var a = S.ans[id]; if (a && a.ok) c++; }); return c; }
function buildToc(cur){
  var toc = document.getElementById('toc'); toc.innerHTML = '';
  ['Chapter','Study','Back matter'].forEach(function(g){
    var items = P.filter(function(p){ return groupOf(p) === g; });
    toc.appendChild(el('h2', null, g));
    var ul = el('ul');
    items.forEach(function(p){
      var st = '';
      if (p.qids) st = qScore(p) + '/' + p.qids.length;
      else if (S.read[p.id]) st = '✓';
      var a = el('a', {href:'#' + p.id}, '<span>' + esc(p.title) + '</span><span class="st" aria-hidden="true">' + st + '</span>');
      if (st === '✓') a.setAttribute('aria-label', p.title + ' (read)');
      else if (p.qids) a.setAttribute('aria-label', p.title + ' (' + qScore(p) + ' of ' + p.qids.length + ' correct)');
      if (p.id === cur) a.setAttribute('aria-current', 'page');
      var li = el('li'); li.appendChild(a); ul.appendChild(li);
    });
    toc.appendChild(ul);
  });
}
function meter(){
  var readN = textPages.filter(function(p){ return S.read[p.id]; }).length;
  var correct = D.questions.filter(function(q){ var a = S.ans[q.id]; return a && a.ok; }).length;
  document.getElementById('meterText').textContent = readN + ' of ' + textPages.length + ' pages read · ' + correct + ' of ' + allQ + ' questions correct';
  document.getElementById('meterBar').style.width = Math.round(100 * (readN + correct) / (textPages.length + allQ)) + '%';
}

/* ---------- theme ---------- */
var themeBtn = document.getElementById('themeBtn');
function applyTheme(){
  var t = S.theme || 'auto';
  if (t === 'auto') document.documentElement.removeAttribute('data-theme'); else document.documentElement.setAttribute('data-theme', t);
  themeBtn.textContent = 'Theme: ' + t.charAt(0).toUpperCase() + t.slice(1);
}
themeBtn.addEventListener('click', function(){ S.theme = {auto:'light', light:'dark', dark:'auto'}[S.theme || 'auto']; save(); applyTheme(); });
applyTheme();

/* ---------- mobile menu ---------- */
var side = document.getElementById('side'), menuBtn = document.getElementById('menuBtn');
function closeMenu(){ side.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); }
menuBtn.addEventListener('click', function(){ var o = side.classList.toggle('open'); menuBtn.setAttribute('aria-expanded', o ? 'true' : 'false'); });
document.addEventListener('keydown', function(e){ if (e.key === 'Escape' && side.classList.contains('open')) { closeMenu(); menuBtn.focus(); } });

/* ---------- renderers ---------- */
function renderHome(c){
  var first = byId.outcomes;
  var list = P.filter(function(p){ return p.id !== 'home'; }).map(function(p){ return '<li><a href="#' + p.id + '">' + esc(p.title) + '</a></li>'; }).join('');
  c.innerHTML = '<div class="hero"><p class="kicker">Chapter ' + esc(M.chapter) + '</p><h1>' + esc(M.title) + '</h1>' +
    '<p class="by">' + esc(M.author) + ' · ' + esc(M.version) + '</p><p class="by"><em>' + esc(M.book) + '</em></p></div>' +
    '<p>This chapter explains how infections and cancer disrupt the lower respiratory tract, from acute bronchitis, influenza and pneumonia to tuberculosis and lung cancer, and how nurses recognize, prevent and manage them in Canadian practice. It includes an unfolding anchor case, a second case, two practice sets with ' + allQ + ' questions, and flashcards for every key term.</p>' +
    '<div class="actions"><a class="btn primary" href="#' + first.id + '">Start reading →</a><a class="btn" href="#terms">Key terms</a></div>' +
    '<h2>In this chapter</h2><ul class="contents-list">' + list + '</ul>';
}
function renderAbout(c){ c.innerHTML=D.pages.filter(function(p){return p.kind==="about";})[0].html; }

/* questions */
function qHtml(q){
  var type = q.multi ? 'checkbox' : 'radio';
  var opts = q.opts.map(function(o, i){
    var id = q.id + '-' + LETTERS[i];
    return '<label class="opt" for="' + id + '"><input type="' + type + '" id="' + id + '" name="' + q.id + '" value="' + LETTERS[i] + '"><span><strong>' + LETTERS[i].toUpperCase() + '.</strong> ' + o + '</span></label>';
  }).join('');
  var tag = q.tag === 'RN' ? '<span class="badge rn">RN</span>' : '<span class="badge">Core</span>';
  return (q.pre ? '<div class="pre">' + q.pre + '</div>' : '') +
    '<div class="qcard" id="card-' + q.id + '"><div class="qhead"><span class="qnum">Question ' + q.n + '</span>' + tag +
    '<span class="badge">' + esc(q.level) + '</span>' + (q.multi ? '<span class="badge">Select all that apply</span>' : '') + '</div>' +
    '<fieldset><legend>' + q.stem + '</legend>' + opts + '</fieldset>' +
    '<div class="qactions"><button class="btn primary" type="button" data-check="' + q.id + '">Check answer</button>' +
    '<button class="btn" type="button" data-reset="' + q.id + '">Try again</button></div>' +
    '<div class="feedback" id="fb-' + q.id + '" hidden tabindex="-1"></div></div>';
}
function showFeedback(q, chosen){
  var card = document.getElementById('card-' + q.id); if (!card) return;
  var ok = chosen.length === q.ans.length && chosen.every(function(x){ return q.ans.indexOf(x) > -1; });
  card.querySelectorAll('.opt').forEach(function(l){
    var v = l.querySelector('input').value; l.classList.remove('correct', 'wrong');
    if (q.ans.indexOf(v) > -1) l.classList.add('correct'); else if (chosen.indexOf(v) > -1) l.classList.add('wrong');
    l.querySelector('input').checked = chosen.indexOf(v) > -1;
  });
  var fb = document.getElementById('fb-' + q.id);
  fb.className = 'feedback ' + (ok ? 'ok' : 'no'); fb.hidden = false;
  fb.innerHTML = '<p class="verdict">' + (ok ? 'Correct.' : 'Not quite.') + ' Answer: ' + q.ans.map(function(a){ return a.toUpperCase(); }).join(', ') + '</p>' + q.rat;
  return fb;
}
function renderQuestions(c, p){
  var html = '<h2>' + esc(p.title) + '</h2>';
  if (p.case) html += '<div class="case-intro">' + p.case + '</div>';
  else html += '<p>Answer each question, then select <strong>Check answer</strong> to see the rationale for every option. Questions marked <span class="badge rn">RN</span> are written at the complexity expected of registered nurses.</p>';
  html += '<p class="score" id="score"></p>';
  p.qids.forEach(function(id){ html += qHtml(Q[id]); });
  c.innerHTML = html;
  function upd(){ document.getElementById('score').textContent = 'Score on this page: ' + qScore(p) + ' of ' + p.qids.length + ' correct'; }
  upd();
  p.qids.forEach(function(id){ var a = S.ans[id]; if (a) showFeedback(Q[id], a.c); });
  c.addEventListener('click', function(e){
    var b = e.target.closest('button'); if (!b) return;
    var id = b.getAttribute('data-check'), r = b.getAttribute('data-reset');
    if (id) {
      var q = Q[id], chosen = [].map.call(document.querySelectorAll('input[name="' + id + '"]:checked'), function(i){ return i.value; });
      if (!chosen.length) { var fb0 = document.getElementById('fb-' + id); fb0.className = 'feedback'; fb0.hidden = false; fb0.innerHTML = '<p class="verdict">Select an answer first.</p>'; fb0.focus(); return; }
      var ok = chosen.length === q.ans.length && chosen.every(function(x){ return q.ans.indexOf(x) > -1; });
      S.ans[id] = {c: chosen, ok: ok}; save();
      var fb = showFeedback(q, chosen); fb.focus(); upd(); buildToc(p.id); meter();
    } else if (r) {
      delete S.ans[r]; save();
      var card = document.getElementById('card-' + r);
      card.querySelectorAll('.opt').forEach(function(l){ l.classList.remove('correct', 'wrong'); l.querySelector('input').checked = false; });
      var f = document.getElementById('fb-' + r); f.hidden = true; f.innerHTML = '';
      upd(); buildToc(p.id); meter();
      card.querySelector('input').focus();
    }
  });
}

/* flashcards */
function renderTerms(c){
  var mode = 'all', idx = 0, flipped = false;
  var sorted = D.terms.slice().sort(function(a, b){ return a.t.localeCompare(b.t); });
  c.innerHTML = '<h2>Key Terms</h2><p>Select the card, or press <strong>Flip</strong>, to see the definition. Mark terms you are still learning and review them on their own.</p>' +
    '<div class="deck-controls" role="group" aria-label="Choose deck"><button class="btn" type="button" id="dAll" aria-pressed="true">All</button><button class="btn" type="button" id="dStill" aria-pressed="false">Still learning</button></div>' +
    '<p class="deck-status" id="dStatus" aria-live="polite"></p>' +
    '<button class="flash" type="button" id="card" aria-describedby="dStatus"></button>' +
    '<div class="deck-controls"><button class="btn" type="button" id="dPrev">← Previous</button><button class="btn primary" type="button" id="dFlip">Flip</button><button class="btn" type="button" id="dNext">Next →</button><button class="btn" type="button" id="dMark" aria-pressed="false">Still learning</button></div>' +
    '<div class="deck-controls"><button class="btn" type="button" id="dList" aria-expanded="false" aria-controls="termList">Show all terms as a list</button></div>' +
    '<dl class="term-list" id="termList" hidden>' + sorted.map(function(t){ return '<dt>' + esc(t.t) + '</dt><dd>' + esc(t.d) + '</dd>'; }).join('') + '</dl>';
  function deck(){ return mode === 'all' ? sorted : sorted.filter(function(t){ return S.still[t.t]; }); }
  function draw(){
    var d = deck(), card = document.getElementById('card');
    if (!d.length) { card.innerHTML = '<span class="side-label">Still learning</span>No terms marked yet. Use <strong>Still learning</strong> on a card to add it here.'; document.getElementById('dStatus').textContent = '0 cards'; return; }
    if (idx >= d.length) idx = 0; if (idx < 0) idx = d.length - 1;
    var t = d[idx];
    card.innerHTML = flipped ? '<span class="side-label">Definition</span>' + esc(t.d) : '<span class="side-label">Term</span><span class="term">' + esc(t.t) + '</span>';
    card.setAttribute('aria-label', (flipped ? 'Definition of ' + t.t + ': ' + t.d : 'Term: ' + t.t) + '. Activate to flip.');
    document.getElementById('dStatus').textContent = 'Card ' + (idx + 1) + ' of ' + d.length + (S.still[t.t] ? ' · marked still learning' : '');
    var mk = document.getElementById('dMark'); mk.setAttribute('aria-pressed', S.still[t.t] ? 'true' : 'false');
  }
  function flip(){ flipped = !flipped; draw(); }
  document.getElementById('card').addEventListener('click', flip);
  document.getElementById('dFlip').addEventListener('click', flip);
  document.getElementById('dNext').addEventListener('click', function(){ idx++; flipped = false; draw(); });
  document.getElementById('dPrev').addEventListener('click', function(){ idx--; flipped = false; draw(); });
  document.getElementById('dMark').addEventListener('click', function(){ var d = deck(); if (!d.length) return; var t = d[idx].t; if (S.still[t]) delete S.still[t]; else S.still[t] = 1; save(); draw(); });
  function setMode(m){ mode = m; idx = 0; flipped = false; document.getElementById('dAll').setAttribute('aria-pressed', m === 'all'); document.getElementById('dStill').setAttribute('aria-pressed', m === 'still'); draw(); }
  document.getElementById('dAll').addEventListener('click', function(){ setMode('all'); });
  document.getElementById('dStill').addEventListener('click', function(){ setMode('still'); });
  document.getElementById('dList').addEventListener('click', function(){ var l = document.getElementById('termList'); l.hidden = !l.hidden; this.setAttribute('aria-expanded', !l.hidden); this.textContent = l.hidden ? 'Show all terms as a list' : 'Hide the list'; });
  draw();
}

/* ---------- search ---------- */
var index = P.map(function(p){
  var t = p.html;
  if (p.qids) t += p.case + p.qids.map(function(id){ var q = Q[id]; return q.pre + q.stem + q.opts.join(' ') + q.rat; }).join(' ');
  if (p.id === 'terms') t += D.terms.map(function(x){ return x.t + ' ' + x.d; }).join(' ');
  return {p: p, text: strip(t.replace(/<img[^>]*>/g, ''))};
});
var lastQuery = '';
document.getElementById('q').addEventListener('input', function(){
  var v = this.value.trim(), out = document.getElementById('results'); lastQuery = v;
  if (v.length < 2) { out.innerHTML = ''; clearMarks(); return; }
  var lv = v.toLowerCase(), html = '', n = 0;
  index.forEach(function(it){
    var i = it.text.toLowerCase().indexOf(lv); if (i < 0) return; n++;
    var s = Math.max(0, i - 40), snip = it.text.slice(s, i + v.length + 60);
    var re = new RegExp('(' + v.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig');
    html += '<a href="#' + it.p.id + '"><strong>' + esc(it.p.title) + '</strong>…' + esc(snip).replace(re, '<mark>$1</mark>') + '…</a>';
  });
  out.innerHTML = n ? html : '<p class="none">No matches.</p>';
  highlight(v);
});
function clearMarks(){ document.querySelectorAll('#content mark.hit').forEach(function(m){ var t = document.createTextNode(m.textContent); m.parentNode.replaceChild(t, m); t.parentNode.normalize(); }); }
function highlight(v){
  clearMarks(); if (!v || v.length < 2) return;
  var lv = v.toLowerCase(), root = document.getElementById('content');
  var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), nodes = [], nd;
  while ((nd = walker.nextNode())) { if (nd.nodeValue.toLowerCase().indexOf(lv) > -1 && !nd.parentNode.closest('script,style,mark')) nodes.push(nd); }
  var first = null;
  nodes.forEach(function(node){
    var txt = node.nodeValue, low = txt.toLowerCase(), frag = document.createDocumentFragment(), pos = 0, i;
    while ((i = low.indexOf(lv, pos)) > -1) {
      frag.appendChild(document.createTextNode(txt.slice(pos, i)));
      var m = document.createElement('mark'); m.className = 'hit'; m.textContent = txt.slice(i, i + v.length); frag.appendChild(m); if (!first) first = m;
      pos = i + v.length;
    }
    frag.appendChild(document.createTextNode(txt.slice(pos)));
    node.parentNode.replaceChild(frag, node);
  });
  return first;
}

/* ---------- router ---------- */
function route(){
  var h = decodeURIComponent(location.hash.slice(1)) || 'home';
  var p = byId[h], anchor = null;
  if (!p) {
    var target = null;
    for (var i = 0; i < P.length; i++) { if (P[i].html && P[i].html.indexOf('id="' + h + '"') > -1) { target = P[i]; break; } }
    p = target || byId.home; if (target) anchor = h;
  }
  var c = document.getElementById('content');
  var fresh = c.cloneNode(false); c.parentNode.replaceChild(fresh, c); c = fresh;
  if (p.kind === 'home') renderHome(c);
  else if (p.kind === 'about') renderAbout(c);
  else if (p.kind === 'terms') renderTerms(c);
  else if (p.qids) renderQuestions(c, p);
  else c.innerHTML = p.html;
  if (p.kind !== 'case' && p.kind !== 'questions') { S.read[p.id] = 1; save(); }
  document.title = (p.id === 'home' ? '' : p.title + ' · ') + 'Chapter ' + M.chapter + ': ' + M.title;
  var pg = document.getElementById('pager'), prev = P[p.i - 1], next = P[p.i + 1], ph = '';
  if (prev) ph += '<a class="prev" href="#' + prev.id + '"><small>← Previous</small><b>' + esc(prev.title) + '</b></a>'; else ph += '<span></span>';
  if (next) ph += '<a class="next" href="#' + next.id + '"><small>Next →</small><b>' + esc(next.title) + '</b></a>';
  pg.innerHTML = ph;
  buildToc(p.id); meter(); closeMenu();
  var hit = lastQuery.length > 1 ? highlight(lastQuery) : null;
  if (anchor) { var a = document.getElementById(anchor); if (a) a.scrollIntoView(); }
  else if (hit) hit.scrollIntoView({block:'center'});
  else { window.scrollTo(0, 0); }
  document.getElementById('main').focus({preventScroll:true});
}
window.addEventListener('hashchange', route);
route();
})();

