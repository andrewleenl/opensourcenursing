
(function(){
"use strict";
var D = JSON.parse(document.getElementById("data").textContent);
var META = D.meta, PAGES = D.pages, QS = {}, TERMS = D.terms || [];
D.questions.forEach(function(q){ QS[q.id] = q; });
var STORE = META.store;
var state = {read:{}, ans:{}, theme:"auto", learning:{}};
function load(){ try{ var s = localStorage.getItem(STORE); if(s){ var o = JSON.parse(s); for(var k in o){ state[k] = o[k]; } } }catch(e){} }
function save(){ try{ localStorage.setItem(STORE, JSON.stringify(state)); }catch(e){} }
load();

var $ = function(s, r){ return (r||document).querySelector(s); };
var main = $("#main"), toc = $("#toc"), side = $("#side");
var LETTERS = "abcdefgh";
var pageIndex = {}; PAGES.forEach(function(p, i){ pageIndex[p.id] = i; });

/* map element ids inside page html -> page id (for cross-references) */
var anchorMap = {};
PAGES.forEach(function(p){
  var src = (p.html || "") + (p.case || "");
  var re = /\sid="([^"]+)"/g, m;
  while((m = re.exec(src))){ if(!anchorMap[m[1]]) anchorMap[m[1]] = p.id; }
});

var GROUPS = [
  {name:"Chapter", ids:[]}, {name:"Study", ids:[]}, {name:"Back matter", ids:[]}
];
PAGES.forEach(function(p){
  if(p.kind === "terms" || p.kind === "case" || p.kind === "questions") GROUPS[1].ids.push(p.id);
  else if(p.id === "references" || p.id === "about") GROUPS[2].ids.push(p.id);
  else GROUPS[0].ids.push(p.id);
});

function qScore(p){
  if(!p.qids || !p.qids.length) return null;
  var c = 0; p.qids.forEach(function(id){ if(state.ans[id] && state.ans[id].ok) c++; });
  return c + "/" + p.qids.length;
}
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]; }); }

function renderToc(cur){
  var h = "";
  GROUPS.forEach(function(g){
    h += '<h3>' + g.name + '</h3><ul>';
    g.ids.forEach(function(id){
      var p = PAGES[pageIndex[id]];
      var st = qScore(p);
      var mark = st ? st : (state.read[id] ? "✓" : "");
      h += '<li><a href="#' + id + '"' + (id === cur ? ' aria-current="page"' : '') + '><span>' + esc(p.title) + '</span><span class="st"' + (st ? ' aria-label="' + st + ' correct"' : (mark ? ' aria-label="read"' : '')) + '>' + mark + '</span></a></li>';
    });
    h += '</ul>';
  });
  toc.innerHTML = h;
}
function renderProgress(){
  var total = PAGES.length, read = 0;
  PAGES.forEach(function(p){ if(state.read[p.id]) read++; });
  var qt = D.questions.length, qc = 0;
  D.questions.forEach(function(q){ if(state.ans[q.id] && state.ans[q.id].ok) qc++; });
  $("#progtext").textContent = read + " of " + total + " pages read · " + qc + " of " + qt + " questions correct";
  $("#progbar").style.width = Math.round(100 * read / total) + "%";
}

/* ---------- questions ---------- */
function qHtml(q){
  var type = q.multi ? "checkbox" : "radio";
  var h = '<div class="q" id="' + q.id + '"><div class="qhead"><span class="qnum">Question ' + q.n + '</span>' +
    '<span class="chip">' + q.tag + '</span><span class="chip">' + q.level + '</span><span class="chip">' + (q.multi ? "Select all that apply" : "Multiple choice") + '</span></div>' +
    '<fieldset><legend>' + q.stem + '</legend>';
  q.opts.forEach(function(o, i){
    var L = LETTERS[i];
    h += '<label class="opt" data-l="' + L + '"><input type="' + type + '" name="' + q.id + '" value="' + L + '"><span class="ol">' + L.toUpperCase() + '.</span><span>' + o + '</span></label>';
  });
  h += '</fieldset><div class="actions"><button type="button" class="btn primary small" data-check="' + q.id + '">Check answer</button>' +
    '<button type="button" class="btn small" data-reset="' + q.id + '">Try again</button></div><div class="fbwrap" aria-live="polite"></div></div>';
  return h;
}
function showFeedback(q, sel, persist){
  var box = document.getElementById(q.id); if(!box) return;
  var ok = sel.length === q.ans.length && sel.every(function(l){ return q.ans.indexOf(l) > -1; });
  box.querySelectorAll(".opt").forEach(function(lab){
    var L = lab.getAttribute("data-l"); var inp = lab.querySelector("input");
    inp.checked = sel.indexOf(L) > -1; inp.disabled = true;
    lab.classList.remove("correct", "incorrect");
    if(q.ans.indexOf(L) > -1) lab.classList.add("correct");
    else if(sel.indexOf(L) > -1) lab.classList.add("incorrect");
  });
  var ansTxt = q.ans.map(function(l){ return l.toUpperCase(); }).join(", ");
  box.querySelector(".fbwrap").innerHTML = '<div class="feedback ' + (ok ? "ok" : "bad") + '"><p class="verdict">' +
    (ok ? "Correct." : "Not quite. The correct answer" + (q.ans.length > 1 ? "s are " : " is ") + ansTxt + ".") + '</p>' + q.rat + '</div>';
  box.querySelector("[data-check]").disabled = true;
  if(persist){ state.ans[q.id] = {sel:sel, ok:ok}; save(); renderProgress(); renderToc(current); }
}
function resetQ(id){
  var box = document.getElementById(id); if(!box) return;
  box.querySelectorAll(".opt").forEach(function(lab){ lab.classList.remove("correct", "incorrect"); var i = lab.querySelector("input"); i.checked = false; i.disabled = false; });
  box.querySelector(".fbwrap").innerHTML = "";
  box.querySelector("[data-check]").disabled = false;
  delete state.ans[id]; save(); renderProgress(); renderToc(current);
}
function restoreAnswers(ids){
  ids.forEach(function(id){ if(state.ans[id]) showFeedback(QS[id], state.ans[id].sel, false); });
}

/* ---------- terms ---------- */
var fc = {i:0, mode:"all", flipped:false};
function deck(){ return fc.mode === "learning" ? TERMS.filter(function(t){ return state.learning[t.t]; }) : TERMS; }
function renderCard(){
  var d = deck(), wrap = $("#fc"); if(!wrap) return;
  if(!d.length){ wrap.innerHTML = '<div class="card"><p class="def">No terms are marked "Still learning." Choose "All" to review the full deck.</p></div>'; $("#fccount").textContent = ""; return; }
  if(fc.i >= d.length) fc.i = 0;
  var t = d[fc.i];
  wrap.innerHTML = '<div class="card" aria-live="polite">' + (fc.flipped
    ? '<div class="side-label">Definition</div><p class="def">' + t.d + '</p>'
    : '<div class="side-label">Term</div><p class="term">' + t.t + '</p>') + '</div>';
  $("#fccount").textContent = "Card " + (fc.i + 1) + " of " + d.length + (state.learning[t.t] ? " · marked Still learning" : "");
  $("#fcflip").textContent = fc.flipped ? "Show term" : "Show definition";
  $("#fcmark").textContent = state.learning[t.t] ? "Got it" : "Still learning";
}
function termsPage(){
  var h = '<h2>Key Terms</h2><p>Review the ' + TERMS.length + ' key terms from this chapter. Use "Still learning" to build a shorter deck of the terms you want to practise.</p>' +
    '<div class="fc-tools" role="group" aria-label="Deck"><button type="button" class="btn small" id="fcall" aria-pressed="' + (fc.mode === "all") + '">All</button>' +
    '<button type="button" class="btn small" id="fclearn" aria-pressed="' + (fc.mode === "learning") + '">Still learning</button></div>' +
    '<div id="fc"></div><p class="fc-count" id="fccount"></p>' +
    '<div class="fc-nav"><button type="button" class="btn small" id="fcprev">← Previous</button><button type="button" class="btn primary small" id="fcflip">Show definition</button>' +
    '<button type="button" class="btn small" id="fcmark">Still learning</button><button type="button" class="btn small" id="fcnext">Next →</button></div>' +
    '<p style="margin-top:1.4rem"><button type="button" class="btn" id="fclist" aria-expanded="false" aria-controls="termlist">Show all terms as a list</button></p><dl class="termlist" id="termlist" hidden>';
  TERMS.forEach(function(t){ h += '<dt>' + t.t + '</dt><dd>' + t.d + '</dd>'; });
  return h + '</dl>';
}

/* ---------- home ---------- */
function homePage(){
  var h = '<div class="home-hero"><p class="page-kicker">' + esc(META.book) + '</p><h1>Chapter ' + META.chapter + ': ' + esc(META.title) + '</h1>' +
    '<p class="by">' + esc(META.author) + ' · ' + esc(META.version) + ' · ' + esc(META.licence) + '</p>' +
    '<p>This chapter builds a structured neurologic assessment and explains how rising intracranial pressure threatens the brain, how to recognize it early, and how nurses and the interprofessional team prevent secondary brain injury. It includes two unfolding cases and ' + D.questions.length + ' practice questions with full rationales.</p>' +
    '<div class="home-actions"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#terms">Key terms</a></div></div>' +
    '<h2>In this chapter</h2><ul class="home-list">';
  PAGES.forEach(function(p){ if(p.id !== "home") h += '<li><a href="#' + p.id + '">' + esc(p.title) + '</a></li>'; });
  return h + '</ul>';
}

/* ---------- page render ---------- */
var current = null;
function pageHtml(p){
  if(p.kind === "home") return homePage();
  if(p.kind === "terms") return termsPage();
  if(p.kind === "case"){
    var c = p.case.replace(/<!--Q:([^>]*)-->/g, function(_, ids){
      return '<div class="qset">' + ids.split(",").map(function(id){ return qHtml(QS[id.trim()]); }).join("") + '</div>';
    });
    return '<h2>' + esc(p.title) + '</h2>' + c;
  }
  if(p.kind === "questions"){
    return '<h2>' + esc(p.title) + '</h2><p>Answer each question, then check your answer to see the rationale. Your answers are saved in this browser.</p><div class="qset">' +
      p.qids.map(function(id){ return qHtml(QS[id]); }).join("") + '</div>';
  }
  return p.html;
}
function pager(i){
  var h = '<nav class="pager" aria-label="Page navigation">';
  if(i > 0) h += '<a class="prev" href="#' + PAGES[i-1].id + '"><span class="lbl">Previous</span>← ' + esc(PAGES[i-1].title) + '</a>';
  if(i < PAGES.length - 1) h += '<a class="next" href="#' + PAGES[i+1].id + '"><span class="lbl">Next</span>' + esc(PAGES[i+1].title) + ' →</a>';
  return h + '</nav>';
}
function highlight(root, term){
  if(!term || term.length < 2) return;
  var re = new RegExp("(" + term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi");
  var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), nodes = [], n;
  while((n = walker.nextNode())){ if(n.parentNode && !/^(SCRIPT|STYLE|MARK)$/.test(n.parentNode.nodeName) && re.test(n.nodeValue)) nodes.push(n); re.lastIndex = 0; }
  nodes.forEach(function(t){
    var span = document.createElement("span");
    span.innerHTML = esc(t.nodeValue).replace(re, "<mark>$1</mark>");
    t.parentNode.replaceChild(span, t);
  });
  var first = root.querySelector("mark"); if(first) first.scrollIntoView({block:"center"});
}
var pendingHighlight = "";
function go(hash){
  var id = (hash || "").replace(/^#/, "") || "home";
  var target = null;
  if(pageIndex[id] === undefined){
    if(anchorMap[id]){ target = id; id = anchorMap[id]; }
    else if(QS[id]){ target = id; PAGES.forEach(function(p){ if(p.qids && p.qids.indexOf(target) > -1) id = p.id; }); }
    else id = "home";
  }
  var i = pageIndex[id], p = PAGES[i];
  current = id;
  main.innerHTML = '<div class="content">' + pageHtml(p) + '</div>' + pager(i);
  document.title = p.title + " – Chapter " + META.chapter + " – " + META.book;
  if(p.qids) restoreAnswers(p.qids);
  if(p.kind === "terms") renderCard();
  state.read[id] = true; save();
  renderToc(id); renderProgress();
  side.classList.remove("open"); $("#menubtn").setAttribute("aria-expanded", "false");
  if(pendingHighlight){ highlight(main, pendingHighlight); pendingHighlight = ""; }
  else if(target){ var el = document.getElementById(target); if(el){ el.scrollIntoView(); if(!el.hasAttribute("tabindex")) el.setAttribute("tabindex", "-1"); el.focus({preventScroll:true}); } }
  else { window.scrollTo(0, 0); var h = main.querySelector("h1,h2"); if(h){ h.setAttribute("tabindex", "-1"); h.focus({preventScroll:true}); } }
}

/* ---------- search ---------- */
var plain = PAGES.map(function(p){
  var src = p.kind === "home" ? "" : (p.kind === "terms" ? TERMS.map(function(t){ return t.t + " " + t.d; }).join(" ") : (p.html || "") + " " + (p.case || ""));
  if(p.qids) src += " " + p.qids.map(function(id){ var q = QS[id]; return q.stem + " " + q.opts.join(" ") + " " + q.rat; }).join(" ");
  src = src.replace(/<img[^>]*>/g, " ");
  var div = document.createElement("div"); div.innerHTML = src;
  return (div.textContent || "").replace(/\s+/g, " ");
});
var qInput = $("#q"), results = $("#results");
qInput.addEventListener("input", function(){
  var t = qInput.value.trim(); results.innerHTML = "";
  if(t.length < 2) return;
  var low = t.toLowerCase(), out = 0;
  PAGES.forEach(function(p, i){
    var txt = plain[i], k = txt.toLowerCase().indexOf(low);
    if(k < 0 || out >= 12) return; out++;
    var snip = txt.slice(Math.max(0, k - 50), k + t.length + 60);
    var re = new RegExp("(" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi");
    var li = document.createElement("li");
    li.innerHTML = '<button type="button" data-go="' + p.id + '"><b>' + esc(p.title) + '</b>…' + esc(snip).replace(re, "<mark>$1</mark>") + '…</button>';
    results.appendChild(li);
  });
  if(!out) results.innerHTML = '<li>No matches.</li>';
});
results.addEventListener("click", function(e){
  var b = e.target.closest("[data-go]"); if(!b) return;
  pendingHighlight = qInput.value.trim();
  var id = b.getAttribute("data-go");
  if(location.hash === "#" + id) go(id); else location.hash = id;
});

/* ---------- events ---------- */
document.addEventListener("click", function(e){
  var c = e.target.closest("[data-check]");
  if(c){ var q = QS[c.getAttribute("data-check")]; var box = document.getElementById(q.id);
    var sel = Array.prototype.map.call(box.querySelectorAll("input:checked"), function(x){ return x.value; });
    if(!sel.length){ box.querySelector(".fbwrap").innerHTML = '<div class="feedback"><p class="verdict">Choose an answer first.</p></div>'; return; }
    showFeedback(q, sel, true); return; }
  var r = e.target.closest("[data-reset]"); if(r){ resetQ(r.getAttribute("data-reset")); return; }
  var id = e.target.id;
  if(id === "fcflip"){ fc.flipped = !fc.flipped; renderCard(); }
  else if(id === "fcnext"){ var d = deck(); if(d.length){ fc.i = (fc.i + 1) % d.length; fc.flipped = false; renderCard(); } }
  else if(id === "fcprev"){ var d2 = deck(); if(d2.length){ fc.i = (fc.i - 1 + d2.length) % d2.length; fc.flipped = false; renderCard(); } }
  else if(id === "fcmark"){ var d3 = deck(); if(d3.length){ var t = d3[fc.i].t; if(state.learning[t]) delete state.learning[t]; else state.learning[t] = true; save(); if(fc.mode === "learning" && !state.learning[t]){ fc.flipped = false; } renderCard(); } }
  else if(id === "fcall" || id === "fclearn"){ fc.mode = id === "fcall" ? "all" : "learning"; fc.i = 0; fc.flipped = false; $("#fcall").setAttribute("aria-pressed", fc.mode === "all"); $("#fclearn").setAttribute("aria-pressed", fc.mode === "learning"); renderCard(); }
  else if(id === "fclist"){ var l = $("#termlist"); var open = l.hidden; l.hidden = !open; e.target.setAttribute("aria-expanded", String(open)); e.target.textContent = open ? "Hide the list" : "Show all terms as a list"; }
});
$("#menubtn").addEventListener("click", function(){ var o = side.classList.toggle("open"); this.setAttribute("aria-expanded", String(o)); if(o){ side.scrollTop = 0; var f1 = side.querySelector(".portal-nav-row a"); if(f1) f1.focus(); } });
document.addEventListener("keydown", function(e){ if(e.key === "Escape" && side.classList.contains("open")){ side.classList.remove("open"); $("#menubtn").setAttribute("aria-expanded", "false"); $("#menubtn").focus(); } });

function applyTheme(){
  var t = state.theme || "auto";
  if(t === "auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme", t);
  var b = $("#themebtn"); b.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1);
  b.setAttribute("aria-label", "Theme: " + t + ". Activate to change.");
}
$("#themebtn").addEventListener("click", function(){ state.theme = {auto:"light", light:"dark", dark:"auto"}[state.theme || "auto"]; save(); applyTheme(); });
applyTheme();

function setHdr(){ var hd = document.querySelector(".osn-header"); if(hd) document.documentElement.style.setProperty("--hdr", (hd.getBoundingClientRect().bottom) + "px"); }
setHdr(); window.addEventListener("resize", setHdr);
window.addEventListener("hashchange", function(){ go(location.hash); });
go(location.hash);
})();

