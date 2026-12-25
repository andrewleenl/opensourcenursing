(function(){
"use strict";
var D = JSON.parse(document.getElementById('data').textContent);
var M = D.meta, PAGES = D.pages, QS = {}, PIDX = {};
D.questions.forEach(function(q){ QS[q.id] = q; });
PAGES.forEach(function(p, i){ PIDX[p.id] = i; });
var KEY = M.store;
var S = { read:{}, ans:{}, theme:'auto', learning:{} };
try { var raw = localStorage.getItem(KEY); if (raw) { var o = JSON.parse(raw); for (var k in o) S[k] = o[k]; } } catch(e) {}
function save(){ try { localStorage.setItem(KEY, JSON.stringify(S)); } catch(e) {} }
var $ = function(s, r){ return (r||document).querySelector(s); };
var $$ = function(s, r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); };
function esc(t){ return String(t).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

/* ---------- Theme ---------- */
var themeBtn = $('#themeBtn');
function applyTheme(){
  var t = S.theme || 'auto';
  if (t === 'auto') document.documentElement.removeAttribute('data-theme'); else document.documentElement.setAttribute('data-theme', t);
  themeBtn.textContent = 'Theme: ' + t.charAt(0).toUpperCase() + t.slice(1);
  themeBtn.setAttribute('aria-label', 'Colour theme: ' + t + '. Activate to change.');
}
themeBtn.addEventListener('click', function(){ S.theme = {auto:'light', light:'dark', dark:'auto'}[S.theme || 'auto']; save(); applyTheme(); });
applyTheme();

/* ---------- Mobile menu ---------- */
var side = $('#side'), menuBtn = $('#menuBtn');
menuBtn.addEventListener('click', function(){ var open = side.classList.toggle('open'); menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false'); if (open) { var f = $('#q'); if (f) f.focus(); } });
function closeMenu(){ side.classList.remove('open'); menuBtn.setAttribute('aria-expanded','false'); }
document.addEventListener('keydown', function(e){ if (e.key === 'Escape' && side.classList.contains('open')) { closeMenu(); menuBtn.focus(); } });

/* ---------- Text index for search ---------- */
function plain(html){ var d = document.createElement('div'); d.innerHTML = html.replace(/<img[^>]*>/g, ' '); return (d.textContent || '').replace(/\s+/g, ' ').trim(); }
var INDEX = PAGES.map(function(p){
  var h = p.html || '';
  if (p.case) h += ' ' + p.case;
  if (p.qids) p.qids.forEach(function(id){ var q = QS[id]; h += ' ' + q.stem + ' ' + q.opts.join(' ') + ' ' + q.rat; });
  if (p.kind === 'terms') D.terms.forEach(function(t){ h += ' ' + t.t + ' ' + t.d; });
  return { id:p.id, title:p.title, text: plain(h) };
});

/* ---------- Progress & TOC ---------- */
function qScore(p){ if (!p.qids) return null; var c = 0; p.qids.forEach(function(id){ if (S.ans[id] && S.ans[id].correct) c++; }); return c; }
function renderProgress(){
  var read = PAGES.filter(function(p){ return S.read[p.id]; }).length;
  var total = D.questions.length, cor = 0;
  D.questions.forEach(function(q){ if (S.ans[q.id] && S.ans[q.id].correct) cor++; });
  $('#progressText').textContent = read + ' of ' + PAGES.length + ' pages read · ' + cor + ' of ' + total + ' questions correct';
  $('#meterBar').style.width = Math.round(100 * read / PAGES.length) + '%';
}
var GROUPS = [['Chapter', function(p){ return ['home','outcomes','introduction','summary'].indexOf(p.id) > -1 || /^s\d/.test(p.id); }],
              ['Study', function(p){ return ['terms','case','questions'].indexOf(p.kind) > -1; }],
              ['Back matter', function(p){ return ['references','about'].indexOf(p.id) > -1; }]];
function renderTOC(cur){
  var html = '';
  GROUPS.forEach(function(g){
    html += '<h2>' + g[0] + '</h2><ul>';
    PAGES.filter(g[1]).forEach(function(p){
      var st = '';
      if (p.qids) st = qScore(p) + '/' + p.qids.length; else if (S.read[p.id]) st = '✓';
      var stLabel = p.qids ? (qScore(p) + ' of ' + p.qids.length + ' correct') : (S.read[p.id] ? 'read' : '');
      html += '<li><a href="#' + p.id + '"' + (p.id === cur ? ' aria-current="page"' : '') + '><span>' + esc(p.title) + '</span>' +
        (st ? '<span class="st" aria-label="' + stLabel + '">' + st + '</span>' : '') + '</a></li>';
    });
    html += '</ul>';
  });
  $('#toc').innerHTML = html;
}

/* ---------- Questions ---------- */
var L = 'abcdefgh';
function qCard(q){
  var st = S.ans[q.id];
  var type = q.multi ? 'checkbox' : 'radio';
  var h = '<div class="qcard" id="' + q.id + '" data-qid="' + q.id + '">' +
    '<div class="qhead"><span class="qnum">Question ' + q.n + '</span><span class="badge' + (q.tag === 'RN' ? ' rn' : '') + '">' + q.tag + '</span><span class="badge">' + q.level + '</span>' + (q.multi ? '<span class="badge">Select all that apply</span>' : '') + '</div>' +
    '<p class="qstem">' + q.stem + '</p><fieldset class="qopts"><legend>Options for question ' + q.n + '</legend>';
  q.opts.forEach(function(o, i){
    var l = L[i], chk = st && st.sel.indexOf(l) > -1 ? ' checked' : '';
    h += '<label class="opt" data-l="' + l + '"><input type="' + type + '" name="opt-' + q.id + '" value="' + l + '"' + chk + '><span class="ltr">' + l.toUpperCase() + '.</span><span>' + o + '</span></label>';
  });
  h += '</fieldset><div class="btn-row"><button type="button" class="btn primary chk">Check answer</button><button type="button" class="btn rst">Try again</button></div><div class="fb" aria-live="polite"></div></div>';
  return h;
}
function showFeedback(card, q, sel){
  var correct = sel.length === q.ans.length && q.ans.every(function(a){ return sel.indexOf(a) > -1; });
  $$('.opt', card).forEach(function(o){
    var l = o.getAttribute('data-l'); o.classList.remove('correct','wrong');
    if (q.ans.indexOf(l) > -1) o.classList.add('correct'); else if (sel.indexOf(l) > -1) o.classList.add('wrong');
  });
  var ansTxt = q.ans.map(function(a){ return a.toUpperCase(); }).join(', ');
  $('.fb', card).innerHTML = '<div class="feedback ' + (correct ? 'ok' : 'no') + '"><span class="verdict">' + (correct ? 'Correct.' : 'Not quite. The correct answer is ' + ansTxt + '.') + '</span>' + q.rat + '</div>';
  return correct;
}
function wireQuestions(root){
  $$('.qcard', root).forEach(function(card){
    var q = QS[card.getAttribute('data-qid')];
    if (S.ans[q.id]) showFeedback(card, q, S.ans[q.id].sel);
    $('.chk', card).addEventListener('click', function(){
      var sel = $$('input:checked', card).map(function(i){ return i.value; });
      if (!sel.length) { $('.fb', card).innerHTML = '<div class="feedback"><span class="verdict">Choose an answer first.</span></div>'; return; }
      var ok = showFeedback(card, q, sel);
      S.ans[q.id] = { sel: sel, correct: ok }; save(); renderProgress(); renderTOC(current);
    });
    $('.rst', card).addEventListener('click', function(){
      delete S.ans[q.id]; save();
      $$('input', card).forEach(function(i){ i.checked = false; });
      $$('.opt', card).forEach(function(o){ o.classList.remove('correct','wrong'); });
      $('.fb', card).innerHTML = ''; renderProgress(); renderTOC(current);
    });
  });
}

/* ---------- Flashcards ---------- */
function termsView(){
  var h = '<p>Flip each card to check your definition. Mark the terms you are still learning, then switch to <strong>Still learning</strong> to review only those.</p>' +
    '<div class="btn-row" role="group" aria-label="Choose cards"><button type="button" class="btn" id="fAll" aria-pressed="true">All (' + D.terms.length + ')</button><button type="button" class="btn" id="fLearn" aria-pressed="false">Still learning</button></div>' +
    '<div class="deck"><button type="button" class="flash" id="flash" aria-live="polite"></button><p class="deck-count" id="deckCount"></p>' +
    '<div class="btn-row" style="justify-content:center"><button type="button" class="btn" id="fPrev">← Previous</button><button type="button" class="btn" id="fMark"></button><button type="button" class="btn primary" id="fNext">Next →</button></div></div>' +
    '<details><summary>Show all terms as a list</summary><dl class="term-list">' + D.terms.map(function(t){ return '<dt>' + esc(t.t) + '</dt><dd>' + esc(t.d) + '</dd>'; }).join('') + '</dl></details>';
  return h;
}
function wireTerms(){
  var mode = 'all', i = 0, flipped = false;
  function list(){ return mode === 'all' ? D.terms : D.terms.filter(function(t){ return S.learning[t.t]; }); }
  function draw(){
    var l = list(), card = $('#flash');
    if (!l.length) { card.innerHTML = '<span class="def">No terms marked as still learning yet.</span>'; $('#deckCount').textContent = ''; $('#fMark').style.display = 'none'; return; }
    $('#fMark').style.display = '';
    if (i >= l.length) i = 0; if (i < 0) i = l.length - 1;
    var t = l[i];
    card.innerHTML = flipped ? '<span class="side-lbl">Definition</span><span class="def">' + esc(t.d) + '</span>' : '<span class="side-lbl">Term</span><span class="term">' + esc(t.t) + '</span>';
    card.setAttribute('aria-label', (flipped ? 'Definition: ' + t.d : 'Term: ' + t.t) + '. Activate to flip.');
    $('#deckCount').textContent = 'Card ' + (i + 1) + ' of ' + l.length;
    $('#fMark').textContent = S.learning[t.t] ? 'Remove from still learning' : 'Mark as still learning';
  }
  $('#flash').addEventListener('click', function(){ flipped = !flipped; draw(); });
  $('#fNext').addEventListener('click', function(){ i++; flipped = false; draw(); });
  $('#fPrev').addEventListener('click', function(){ i--; flipped = false; draw(); });
  $('#fMark').addEventListener('click', function(){ var t = list()[i]; if (!t) return; if (S.learning[t.t]) delete S.learning[t.t]; else S.learning[t.t] = 1; save(); draw(); });
  function setMode(m){ mode = m; i = 0; flipped = false; $('#fAll').setAttribute('aria-pressed', m === 'all'); $('#fLearn').setAttribute('aria-pressed', m === 'learn'); draw(); }
  $('#fAll').addEventListener('click', function(){ setMode('all'); });
  $('#fLearn').addEventListener('click', function(){ setMode('learn'); });
  draw();
}

/* ---------- Page views ---------- */
function homeView(){
  var chapters = PAGES.filter(function(p){ return p.kind !== 'home'; });
  return '<div class="home-hero"><p class="kicker">' + esc(M.book) + '</p><h1>Chapter ' + esc(M.chapter) + ': ' + esc(M.title) + '</h1>' +
    '<p class="meta-line">' + esc(M.author) + ' · ' + esc(M.version) + ' · ' + esc(M.licence) + '</p>' +
    '<p>' + M.blurb + '</p><div class="btn-row"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#terms">Key terms</a><a class="btn" href="#case-1">Anchor case</a></div></div>' +
    '<h2>In this chapter</h2><ul class="home-list">' + chapters.map(function(p){ return '<li><a href="#' + p.id + '">' + esc(p.title) + '</a></li>'; }).join('') + '</ul>';
}
function aboutView(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
var current = null;
function render(id, focusEl){
  var p = PAGES[PIDX[id]];
  current = id;
  var body = '';
  if (p.kind === 'home') body = homeView();
  else {
    body = '<p class="kicker">Chapter ' + esc(M.chapter) + ' · ' + esc(M.title) + '</p><h1 id="page-title" tabindex="-1">' + esc(p.title) + '</h1>';
    if (p.kind === 'text') body += p.html;
    else if (p.kind === 'about') body += aboutView();
    else if (p.kind === 'terms') body += termsView();
    else if (p.kind === 'case') {
      var used = {};
      body += p.case.replace(/<div data-q="(q\d+)"><\/div>/g, function(_, qid){ used[qid] = 1; return qCard(QS[qid]); });
      p.qids.forEach(function(qid){ if (!used[qid]) body += qCard(QS[qid]); });
    } else if (p.kind === 'questions') {
      body += (p.html || '') + p.qids.map(function(qid){ return qCard(QS[qid]); }).join('');
    }
  }
  var c = $('#content'); c.innerHTML = body;
  if (p.kind === 'case' || p.kind === 'questions') wireQuestions(c);
  if (p.kind === 'terms') wireTerms();
  S.read[id] = 1; save();
  renderProgress(); renderTOC(id); renderPager(id);
  document.title = (p.kind === 'home' ? '' : p.title + ' · ') + 'Ch ' + M.chapter + ' ' + M.title + ' · ' + M.book;
  if (hlTerm) { highlight(c, hlTerm); hlTerm = null; }
  if (focusEl) {
    var el = document.getElementById(focusEl);
    if (el) { el.scrollIntoView({block:'start'}); if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex','-1'); el.focus({preventScroll:true}); return; }
  }
  var m = c.querySelector('mark');
  if (m) { m.scrollIntoView({block:'center'}); return; }
  window.scrollTo(0, 0);
  var h = $('#page-title'); if (h) h.focus({preventScroll:true}); else $('#main').focus({preventScroll:true});
}
function renderPager(id){
  var i = PIDX[id], prev = PAGES[i-1], next = PAGES[i+1], h = '';
  if (prev) h += '<a class="card prev" href="#' + prev.id + '"><span>← Previous</span><b>' + esc(prev.title) + '</b></a>';
  if (next) h += '<a class="card next primary" href="#' + next.id + '"><span>Next →</span><b>' + esc(next.title) + '</b></a>';
  $('#pager').innerHTML = h;
}
function findPageFor(anchor){
  var needle = 'id="' + anchor + '"';
  for (var i = 0; i < PAGES.length; i++) {
    var p = PAGES[i];
    if ((p.html && p.html.indexOf(needle) > -1) || (p.case && p.case.indexOf(needle) > -1)) return p.id;
    if (p.qids && p.qids.indexOf(anchor) > -1) return p.id;
  }
  return null;
}
function route(){
  var h = decodeURIComponent(location.hash.replace(/^#/, '')) || 'home';
  closeMenu();
  if (PIDX.hasOwnProperty(h)) { render(h); return; }
  var pid = findPageFor(h);
  if (pid) { if (current !== pid) render(pid, h); else { var el = document.getElementById(h); if (el) { el.scrollIntoView({block:'start'}); el.setAttribute('tabindex','-1'); el.focus({preventScroll:true}); } } return; }
  render('home');
}
window.addEventListener('hashchange', route);

/* ---------- Search ---------- */
var hlTerm = null;
function highlight(root, term){
  var re = new RegExp('(' + term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi');
  var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function(n){ return n.parentNode && /^(SCRIPT|STYLE|BUTTON|MARK)$/.test(n.parentNode.nodeName) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } });
  var nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(function(n){
    if (!re.test(n.nodeValue)) return; re.lastIndex = 0;
    var span = document.createElement('span'); span.innerHTML = esc(n.nodeValue).replace(re, '<mark>$1</mark>');
    n.parentNode.replaceChild(span, n);
  });
}
var qInput = $('#q'), results = $('#results'), timer = null;
qInput.addEventListener('input', function(){ clearTimeout(timer); timer = setTimeout(doSearch, 150); });
function doSearch(){
  var term = qInput.value.trim();
  if (term.length < 2) { results.innerHTML = ''; return; }
  var tl = term.toLowerCase(), out = [];
  INDEX.forEach(function(e){
    var t = e.text, lo = t.toLowerCase(), at = lo.indexOf(tl), n = 0, pos = at;
    while (pos > -1) { n++; pos = lo.indexOf(tl, pos + tl.length); }
    if (at > -1) {
      var s = Math.max(0, at - 50), snip = (s > 0 ? '…' : '') + t.slice(s, at + tl.length + 70) + '…';
      out.push({ id:e.id, title:e.title, n:n, snip:snip });
    }
  });
  out.sort(function(a, b){ return b.n - a.n; });
  var re = new RegExp('(' + term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'gi');
  results.innerHTML = out.length ? out.slice(0, 20).map(function(r){
    return '<li><button type="button" data-id="' + r.id + '"><b>' + esc(r.title) + ' (' + r.n + ')</b>' + esc(r.snip).replace(re, '<mark>$1</mark>') + '</button></li>';
  }).join('') : '<li class="none">No matches.</li>';
  $('#searchStatus').textContent = out.length + ' pages match.';
  $$('button', results).forEach(function(b){ b.addEventListener('click', function(){
    hlTerm = term; var id = b.getAttribute('data-id');
    if (location.hash === '#' + id) render(id); else location.hash = id;
  }); });
}

route();
})();
