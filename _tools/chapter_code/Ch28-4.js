
(function(){
"use strict";

var DATA = JSON.parse(document.getElementById("data").textContent);
var META = DATA.meta, PAGES = DATA.pages, QS = DATA.questions || [], TERMS = DATA.terms || [];
var QBY = {}; QS.forEach(function(q){ QBY[q.id] = q; });
var PBY = {}; PAGES.forEach(function(p){ PBY[p.id] = p; });
var KEY = META.store || "osn-chapter";

/* ---------- storage ---------- */
function load(){
  try{ var raw = localStorage.getItem(KEY); return raw ? JSON.parse(raw) : {}; }
  catch(e){ return {}; }
}
function save(s){ try{ localStorage.setItem(KEY, JSON.stringify(s)); }catch(e){} }
var ST = load();
ST.read = ST.read || {}; ST.ans = ST.ans || {}; ST.learn = ST.learn || {};

/* ---------- helpers ---------- */
var LT = ["a","b","c","d","e","f"];
function esc(s){ return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;"); }
function el(html){ var d = document.createElement("div"); d.innerHTML = html; return d; }
function textOf(html){ return el(html).textContent.replace(/\s+/g," ").trim(); }
function qidsOf(p){ return (p.qids || []).filter(function(id){ return QBY[id]; }); }

/* ---------- page groups for the TOC ---------- */
var STUDY = {case:1, questions:1, terms:1};
function groupOf(p){
  if(p.id === "references" || p.id === "about") return "Back matter";
  if(STUDY[p.kind]) return "Study";
  return "Chapter";
}

/* ---------- progress ---------- */
function qPages(){ return PAGES.filter(function(p){ return qidsOf(p).length; }); }
function scoreFor(p){
  var ids = qidsOf(p), c = 0;
  ids.forEach(function(id){ var a = ST.ans[id]; if(a && a.correct) c++; });
  return {c:c, n:ids.length};
}
function totals(){
  var readable = PAGES.filter(function(p){ return p.kind !== "home"; });
  var readN = readable.filter(function(p){ return ST.read[p.id]; }).length;
  var c = 0, n = 0;
  qPages().forEach(function(p){ var s = scoreFor(p); c += s.c; n += s.n; });
  return {readN:readN, readT:readable.length, c:c, n:n};
}
function renderMeter(){
  var t = totals();
  var pct = t.readT ? Math.round(100 * t.readN / t.readT) : 0;
  document.getElementById("meterFill").style.width = pct + "%";
  document.getElementById("meterTxt").textContent =
    t.readN + " of " + t.readT + " pages read · " + t.c + " of " + t.n + " questions correct";
}

/* ---------- table of contents ---------- */
function renderTOC(){
  var cur = location.hash.replace("#","") || PAGES[0].id;
  var order = ["Chapter","Study","Back matter"], html = "";
  order.forEach(function(g){
    var items = PAGES.filter(function(p){ return groupOf(p) === g; });
    if(!items.length) return;
    html += '<h2>' + g + '</h2><ul>';
    items.forEach(function(p){
      var tick = ST.read[p.id] ? '<span class="tick" aria-label="read">✓</span>' : '<span class="tick" aria-hidden="true" style="visibility:hidden">✓</span>';
      var sc = "";
      if(qidsOf(p).length){ var s = scoreFor(p); sc = '<span class="score">' + s.c + "/" + s.n + "</span>"; }
      html += '<li><a href="#' + p.id + '"' + (p.id === cur ? ' aria-current="page"' : "") + '>' +
              tick + '<span>' + esc(p.title) + '</span>' + sc + '</a></li>';
    });
    html += "</ul>";
  });
  document.getElementById("toc").innerHTML = html;
}

/* ---------- renderers ---------- */
function renderHome(){
  var tiles = PAGES.filter(function(p){ return p.kind !== "home"; }).map(function(p){
    var k = groupOf(p) === "Study" ? (p.kind === "terms" ? "Flashcards" : (p.kind === "case" ? "Unfolding case" : "Practice")) : groupOf(p);
    return '<a href="#' + p.id + '"><span class="k">' + esc(k) + '</span><span class="n">' + esc(p.title) + '</span></a>';
  }).join("");
  var t = totals();
  return '<p class="page-kicker">Chapter ' + esc(META.chapter) + '</p>' +
    "<h1>" + esc(META.title) + "</h1>" +
    '<p class="lead">' + esc(META.book) + " &bull; " + esc(META.author) + "</p>" +
    "<p>This chapter is written to be worked through rather than skimmed. Read the sections in order, then use the two unfolding " +
    "cases and the practice sets to test whether you can move from a cue at the bedside to the mechanism underneath it and back " +
    "again to an action. There are " + QS.length + " questions in total, each with a rationale that explains every option.</p>" +
    "<h2>Contents</h2><div class=\"hometiles\">" + tiles + "</div>" +
    "<h2>Your progress</h2><p>" + t.readN + " of " + t.readT + " pages read, and " + t.c + " of " + t.n +
    " questions answered correctly. Progress is stored in this browser only.</p>" +
    '<div class="cite-box"><strong>How to cite this chapter:</strong><br>Lee, A. (2026). ' + esc(META.title) +
    ". In <em>" + esc(META.book) + "</em>. Open Source Nursing. https://opensourcenursing.ca</div>";
}

function renderAbout(){ return DATA.pages.filter(function(p){return p.kind==="about";})[0].html; }

function renderTerms(){
  var html = '<p class="page-kicker">Study</p><h1>Key Terms</h1>' +
    '<p class="lead">Every bolded term from the chapter, as a flashcard deck. Reveal the definition, then flag the ones ' +
    "you want to come back to.</p>" +
    '<div class="termbar" role="group" aria-label="Filter flashcards">' +
    '<button id="fAll" aria-pressed="true">All</button>' +
    '<button id="fLearn" aria-pressed="false">Still learning</button>' +
    '<span class="count" id="termCount"></span></div><div class="cards" id="cards"></div>';
  return html;
}
function paintTerms(filter){
  var list = TERMS.filter(function(t){ return filter === "learn" ? ST.learn[t.t] : true; });
  var box = document.getElementById("cards");
  if(!box) return;
  if(!list.length){
    box.innerHTML = "<p>Nothing flagged yet. Use <strong>Still learning</strong> on a card to add it here.</p>";
  } else {
    box.innerHTML = list.map(function(t,i){
      var on = ST.learn[t.t] ? "true" : "false";
      return '<div class="card' + (ST.learn[t.t] ? " learning" : "") + '">' +
        '<span class="t">' + esc(t.t) + "</span>" +
        '<span class="d" id="d' + i + '" hidden>' + esc(t.d) + "</span>" +
        '<span class="row">' +
        '<button type="button" data-flip="d' + i + '" aria-expanded="false">Show definition</button>' +
        '<button type="button" data-learn="' + esc(t.t) + '" aria-pressed="' + on + '">Still learning</button>' +
        "</span></div>";
    }).join("");
  }
  var n = TERMS.filter(function(t){ return ST.learn[t.t]; }).length;
  document.getElementById("termCount").textContent = TERMS.length + " terms · " + n + " flagged";
}

function renderQuestion(q){
  var saved = ST.ans[q.id];
  var type = q.multi ? "checkbox" : "radio";
  var opts = q.opts.map(function(o,i){
    var ltr = LT[i];
    var checked = saved && saved.picked && saved.picked.indexOf(ltr) > -1 ? " checked" : "";
    var cls = "";
    if(saved){
      var isAns = q.ans.indexOf(ltr) > -1;
      if(isAns) cls = " is-right";
      else if(saved.picked.indexOf(ltr) > -1) cls = " is-wrong";
    }
    return '<li><label class="' + cls.trim() + '"><input type="' + type + '" name="' + q.id + '" value="' + ltr +
      '"' + checked + (saved ? " disabled" : "") + '><span class="ltr">' + ltr.toUpperCase() +
      '.</span><span>' + o + "</span></label></li>";
  }).join("");
  var tagCls = q.tag === "RN" ? "pill pill-rn" : "pill pill-core";
  var out = '<div class="qblock" id="q-' + q.id + '" data-q="' + q.id + '">' +
    '<div class="qhead"><span class="qn">Question ' + q.n + '</span>' +
    '<span class="' + tagCls + '">' + esc(q.tag) + "</span>" +
    '<span class="pill">' + esc(q.level) + "</span>" +
    (q.multi ? '<span class="pill">Select all that apply</span>' : "") + "</div>" +
    '<div class="qstem">' + q.stem + "</div>" +
    '<ul class="opts">' + opts + "</ul>";
  if(saved){
    out += '<div class="verdict ' + (saved.correct ? "ok" : "bad") + '"><b>' +
      (saved.correct ? "Correct" : "Not correct") + " — answer: " +
      q.ans.map(function(a){ return a.toUpperCase(); }).join(", ") + "</b><p>" + q.rat + "</p></div>" +
      '<button type="button" class="qbtn" data-reset="' + q.id + '" style="margin-top:.8rem">Try again</button>';
  } else {
    out += '<button type="button" class="qbtn" data-check="' + q.id + '">Check answer</button>';
  }
  return out + "</div>";
}

function renderQuestionPage(p){
  var ids = qidsOf(p);
  var head = '<p class="page-kicker">' + (p.kind === "case" ? "Unfolding case" : "Practice") + "</p><h1>" + esc(p.title) + "</h1>";
  var body = p.kind === "case" ? (p.case || "") : (p.html || "");
  var s = scoreFor(p);
  var sum = ids.length ? '<div class="qsum" id="qsum">' + s.c + " of " + s.n + " correct on this page.</div>" : "";
  return head + body + sum + ids.map(function(id){ return renderQuestion(QBY[id]); }).join("");
}

function renderText(p){
  var kicker = p.id === "references" ? "Back matter" : (p.id === "outcomes" || p.id === "summary" ? "Chapter " + META.chapter : "Chapter " + META.chapter);
  return '<p class="page-kicker">' + esc(kicker) + "</p>" + p.html;
}

function pager(p){
  var i = PAGES.indexOf(p), out = '<nav class="pager" aria-label="Page navigation">';
  out += i > 0 ? '<a href="#' + PAGES[i-1].id + '">&larr; ' + esc(PAGES[i-1].title) + "</a>" : "<span></span>";
  out += i < PAGES.length - 1 ? '<a href="#' + PAGES[i+1].id + '">' + esc(PAGES[i+1].title) + " &rarr;</a>" : "<span></span>";
  return out + "</nav>";
}

/* ---------- router ---------- */
var CURRENT = null;
function show(id){
  var p = PBY[id] || PAGES[0];
  CURRENT = p;
  var main = document.getElementById("main"), html;
  if(p.kind === "home") html = renderHome();
  else if(p.kind === "about") html = renderAbout();
  else if(p.kind === "terms") html = renderTerms();
  else if(p.kind === "case" || p.kind === "questions") html = renderQuestionPage(p);
  else html = renderText(p);
  main.innerHTML = html + pager(p);
  if(p.kind === "terms") paintTerms("all");
  if(p.kind !== "home" && !ST.read[p.id]){ ST.read[p.id] = 1; save(ST); }
  renderMeter(); renderTOC();
  document.title = (p.kind === "home" ? "" : p.title + " — ") + "Chapter " + META.chapter + ": " + META.title;
  if(PENDING){ highlight(main, PENDING); PENDING = null; }
  if(matchMedia("(max-width:56.25em)").matches){ document.getElementById("side").hidden = true; setExpanded(false); }
  main.focus({preventScroll:true});
  window.scrollTo(0,0);
}

/* ---------- search ---------- */
var INDEX = PAGES.map(function(p){
  var parts = [p.title, p.html || "", p.case || ""];
  qidsOf(p).forEach(function(id){ var q = QBY[id]; parts.push(q.stem, q.opts.join(" "), q.rat); });
  if(p.kind === "terms") TERMS.forEach(function(t){ parts.push(t.t, t.d); });
  if(p.kind === "home") parts.push(META.title, META.book);
  return {id:p.id, title:p.title, text:textOf(parts.join(" "))};
});
var PENDING = null;

function snippet(text, term){
  var i = text.toLowerCase().indexOf(term.toLowerCase());
  if(i < 0) return "";
  var a = Math.max(0, i - 55), b = Math.min(text.length, i + term.length + 75);
  return (a > 0 ? "…" : "") + esc(text.slice(a, i)) + "<mark>" + esc(text.slice(i, i + term.length)) +
         "</mark>" + esc(text.slice(i + term.length, b)) + (b < text.length ? "…" : "");
}
function runSearch(){
  var term = document.getElementById("q").value.trim();
  var box = document.getElementById("results");
  if(term.length < 2){ box.hidden = true; box.innerHTML = ""; return; }
  var hits = INDEX.filter(function(r){ return r.text.toLowerCase().indexOf(term.toLowerCase()) > -1; });
  box.hidden = false;
  if(!hits.length){ box.innerHTML = '<li class="none">No matches in this chapter.</li>'; return; }
  box.innerHTML = hits.map(function(r){
    return '<li><a href="#' + r.id + '" data-hit="' + esc(term) + '">' + esc(r.title) + "</a>" +
           '<span class="snip">' + snippet(r.text, term) + "</span></li>";
  }).join("");
}
function highlight(root, term){
  if(!term) return;
  var rx = new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"), "gi");
  var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode:function(n){
      if(!n.nodeValue || !rx.test(n.nodeValue)) return NodeFilter.FILTER_REJECT;
      var t = n.parentNode.nodeName;
      if(t === "SCRIPT" || t === "STYLE" || t === "MARK") return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  var nodes = [], n;
  while((n = walker.nextNode())) nodes.push(n);
  nodes.forEach(function(node){
    var span = document.createElement("span");
    span.innerHTML = esc(node.nodeValue).replace(rx, function(m){ return "<mark>" + m + "</mark>"; });
    node.parentNode.replaceChild(span, node);
  });
  var first = root.querySelector("mark");
  if(first) first.scrollIntoView({block:"center"});
}

/* ---------- theme ---------- */
var MODES = ["auto","light","dark"];
function applyTheme(){
  var m = ST.theme || "auto";
  var html = document.documentElement;
  if(m === "auto") html.removeAttribute("data-theme");
  else html.setAttribute("data-theme", m);
  document.getElementById("themeBtn").textContent = "Theme: " + m.charAt(0).toUpperCase() + m.slice(1);
}

/* ---------- events ---------- */
function setExpanded(v){ document.getElementById("menuBtn").setAttribute("aria-expanded", v ? "true" : "false"); }

document.addEventListener("click", function(e){
  var t = e.target.closest("[data-check],[data-reset],[data-flip],[data-learn],[data-hit]");
  if(!t) return;

  if(t.hasAttribute("data-hit")){ PENDING = t.getAttribute("data-hit"); return; }

  if(t.hasAttribute("data-check")){
    var id = t.getAttribute("data-check"), q = QBY[id];
    var picked = Array.prototype.slice.call(
      document.querySelectorAll('input[name="' + id + '"]:checked')).map(function(i){ return i.value; });
    if(!picked.length) return;
    var correct = picked.length === q.ans.length && picked.every(function(p){ return q.ans.indexOf(p) > -1; });
    ST.ans[id] = {picked:picked.sort(), correct:correct};
    save(ST);
    document.getElementById("q-" + id).outerHTML = renderQuestion(q);
    var s = scoreFor(CURRENT), sum = document.getElementById("qsum");
    if(sum) sum.textContent = s.c + " of " + s.n + " correct on this page.";
    renderMeter(); renderTOC();
    return;
  }
  if(t.hasAttribute("data-reset")){
    var rid = t.getAttribute("data-reset");
    delete ST.ans[rid]; save(ST);
    document.getElementById("q-" + rid).outerHTML = renderQuestion(QBY[rid]);
    var s2 = scoreFor(CURRENT), sum2 = document.getElementById("qsum");
    if(sum2) sum2.textContent = s2.c + " of " + s2.n + " correct on this page.";
    renderMeter(); renderTOC();
    return;
  }
  if(t.hasAttribute("data-flip")){
    var d = document.getElementById(t.getAttribute("data-flip"));
    var open = d.hidden;
    d.hidden = !open;
    t.setAttribute("aria-expanded", open ? "true" : "false");
    t.textContent = open ? "Hide definition" : "Show definition";
    return;
  }
  if(t.hasAttribute("data-learn")){
    var term = t.getAttribute("data-learn");
    if(ST.learn[term]) delete ST.learn[term]; else ST.learn[term] = 1;
    save(ST);
    paintTerms(document.getElementById("fLearn").getAttribute("aria-pressed") === "true" ? "learn" : "all");
  }
});

document.addEventListener("click", function(e){
  var b = e.target.closest("#fAll,#fLearn");
  if(!b) return;
  var learn = b.id === "fLearn";
  document.getElementById("fAll").setAttribute("aria-pressed", learn ? "false" : "true");
  document.getElementById("fLearn").setAttribute("aria-pressed", learn ? "true" : "false");
  paintTerms(learn ? "learn" : "all");
});

document.getElementById("q").addEventListener("input", runSearch);
document.getElementById("themeBtn").addEventListener("click", function(){
  var i = MODES.indexOf(ST.theme || "auto");
  ST.theme = MODES[(i + 1) % MODES.length]; save(ST); applyTheme();
});
document.getElementById("menuBtn").addEventListener("click", function(){
  var s = document.getElementById("side");
  s.hidden = !s.hidden; setExpanded(!s.hidden);
});
window.addEventListener("hashchange", function(){ show(location.hash.replace("#","")); });

/* ---------- init ---------- */
document.getElementById("bookref").textContent = META.book + " · Chapter " + META.chapter;
document.getElementById("sideBook").textContent = META.book;
document.getElementById("sideChap").textContent = "Chapter " + META.chapter + ": " + META.title;
applyTheme();
if(matchMedia("(max-width:56.25em)").matches) document.getElementById("side").hidden = true;
show(location.hash.replace("#","") || PAGES[0].id);
})();
