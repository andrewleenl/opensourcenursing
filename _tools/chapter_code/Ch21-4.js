
(function(){
"use strict";
var D = JSON.parse(document.getElementById("data").textContent);
var M = D.meta, P = D.pages, QS = {}, QLIST = D.questions;
QLIST.forEach(function(q){ QS[q.id] = q; });
var LET = "abcdefghij";
var main = document.getElementById("main");

/* ---------- storage (safe) ---------- */
var store = {read:{}, ans:{}, still:{}, theme:"auto"};
function load(){ try{ var s = localStorage.getItem(M.store); if(s){ var o = JSON.parse(s); for(var k in o){ store[k] = o[k]; } } }catch(e){} }
function save(){ try{ localStorage.setItem(M.store, JSON.stringify(store)); }catch(e){} }
load();

/* ---------- theme ---------- */
var themeBtn = document.getElementById("themeBtn");
function applyTheme(){
  var t = store.theme || "auto";
  if(t === "auto"){ document.documentElement.removeAttribute("data-theme"); }
  else { document.documentElement.setAttribute("data-theme", t); }
  themeBtn.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1);
  themeBtn.setAttribute("aria-label", "Colour theme: " + t + ". Activate to change.");
}
themeBtn.addEventListener("click", function(){
  var order = ["auto","light","dark"]; var i = order.indexOf(store.theme || "auto");
  store.theme = order[(i + 1) % 3]; save(); applyTheme();
});
applyTheme();

/* ---------- mobile menu ---------- */
var side = document.getElementById("side"), menuBtn = document.getElementById("menuBtn");
menuBtn.addEventListener("click", function(){
  var open = side.classList.toggle("open"); menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
});
function closeMenu(){ side.classList.remove("open"); menuBtn.setAttribute("aria-expanded","false"); }

/* ---------- sidebar ---------- */
document.getElementById("sbBook").textContent = M.book;
document.getElementById("sbTitle").textContent = "Chapter " + M.chapter + ": " + M.title;
document.title = "Chapter " + M.chapter + ": " + M.title + " | " + M.book;
var GROUPS = [["Chapter", ["home","text"]], ["Study", ["terms","case","questions"]], ["Back matter", ["about"]]];
function groupOf(p){ if(p.id === "references" || p.kind === "about") return "Back matter"; if(p.kind === "terms" || p.kind === "case" || p.kind === "questions" || p.id === "summary") return "Study"; return "Chapter"; }
function scoreOf(p){
  if(!p.qids) return null; var c = 0;
  p.qids.forEach(function(id){ var a = store.ans[id]; if(a && a.correct) c++; });
  return c + "/" + p.qids.length;
}
function buildToc(){
  var toc = document.getElementById("toc"), html = "";
  ["Chapter","Study","Back matter"].forEach(function(g){
    var items = P.filter(function(p){ return groupOf(p) === g; });
    if(!items.length) return;
    html += "<h2>" + g + "</h2><ul>";
    items.forEach(function(p){
      var badge = "";
      var sc = scoreOf(p);
      if(sc){ badge = '<span class="badge" aria-label="' + sc.replace("/", " of ") + ' correct">' + sc + "</span>"; }
      else if(store.read[p.id]){ badge = '<span class="badge" aria-label="read">✓</span>'; }
      html += '<li><a href="#' + p.id + '" data-id="' + p.id + '"><span>' + esc(p.title) + "</span>" + badge + "</a></li>";
    });
    html += "</ul>";
  });
  toc.innerHTML = html;
  updateProgress();
}
function updateProgress(){
  var nRead = P.filter(function(p){ return store.read[p.id]; }).length;
  var nCorrect = QLIST.filter(function(q){ var a = store.ans[q.id]; return a && a.correct; }).length;
  document.getElementById("progressText").textContent = nRead + " of " + P.length + " pages read · " + nCorrect + " of " + QLIST.length + " questions correct";
  document.getElementById("meterBar").style.width = Math.round(100 * (nRead + nCorrect) / (P.length + QLIST.length)) + "%";
}
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]; }); }

/* ---------- questions ---------- */
function qCard(q){
  var multi = q.multi, type = multi ? "checkbox" : "radio";
  var h = '<div class="qcard" id="card-' + q.id + '" data-q="' + q.id + '">';
  h += '<div class="qhead"><strong>Question ' + q.n + '</strong><span class="chip' + (q.tag === "RN" ? " rn" : "") + '">' + q.tag + '</span><span class="chip">' + q.level + '</span><span class="chip">' + (multi ? "Select all that apply" : "Multiple choice") + "</span></div>";
  h += '<fieldset><legend>' + q.stem + "</legend>";
  q.opts.forEach(function(o, i){
    var l = LET[i], id = q.id + "-" + l;
    h += '<label class="opt" for="' + id + '"><input type="' + type + '" name="' + q.id + '" id="' + id + '" value="' + l + '"><span class="ltr">' + l.toUpperCase() + '.</span><span>' + o + "</span></label>";
  });
  h += "</fieldset>";
  h += '<div class="qactions"><button class="btn" type="button" data-act="check">Check answer</button><button class="btn secondary" type="button" data-act="reset">Try again</button></div>';
  h += '<div class="feedback" role="status" aria-live="polite" hidden></div></div>';
  return h;
}
function sameSet(a, b){ if(a.length !== b.length) return false; var s = a.slice().sort().join(""), t = b.slice().sort().join(""); return s === t; }
function showResult(card, q, chosen){
  var correct = sameSet(chosen, q.ans);
  card.querySelectorAll(".opt").forEach(function(lab){
    var v = lab.querySelector("input").value;
    lab.classList.remove("correct","wrong");
    if(q.ans.indexOf(v) > -1) lab.classList.add("correct");
    else if(chosen.indexOf(v) > -1) lab.classList.add("wrong");
    lab.querySelector("input").checked = chosen.indexOf(v) > -1;
  });
  var fb = card.querySelector(".feedback");
  fb.hidden = false; fb.className = "feedback " + (correct ? "ok" : "no");
  fb.innerHTML = '<span class="verdict">' + (correct ? "Correct." : "Not quite. The correct answer: " + q.ans.map(function(x){return x.toUpperCase();}).join(", ") + ".") + "</span>" + q.rat;
}
function wireQuestions(root){
  root.querySelectorAll(".qcard").forEach(function(card){
    var q = QS[card.getAttribute("data-q")];
    var prev = store.ans[q.id];
    if(prev){ showResult(card, q, prev.chosen); }
    card.addEventListener("click", function(e){
      var b = e.target.closest("button"); if(!b) return;
      if(b.getAttribute("data-act") === "check"){
        var chosen = Array.prototype.map.call(card.querySelectorAll("input:checked"), function(i){ return i.value; });
        if(!chosen.length){ var fb = card.querySelector(".feedback"); fb.hidden = false; fb.className = "feedback no"; fb.innerHTML = '<span class="verdict">Choose an answer first.</span>'; return; }
        showResult(card, q, chosen);
        store.ans[q.id] = {chosen: chosen, correct: sameSet(chosen, q.ans)}; save(); buildTocKeep();
      } else {
        delete store.ans[q.id]; save();
        card.querySelectorAll(".opt").forEach(function(l){ l.classList.remove("correct","wrong"); l.querySelector("input").checked = false; });
        var f = card.querySelector(".feedback"); f.hidden = true; f.innerHTML = ""; buildTocKeep();
        card.querySelector("input").focus();
      }
    });
  });
}

/* ---------- flashcards ---------- */
function renderTerms(){
  var terms = D.terms.slice().sort(function(a, b){ return a.t.localeCompare(b.t); });
  var mode = "all", idx = 0, deck = terms;
  var wrap = document.createElement("div");
  wrap.innerHTML = '<p>Select the card or press Enter or Space to flip it. Mark terms as <em>Still learning</em> to study a smaller deck. A full list follows the cards.</p>' +
    '<div class="flash-ctrl" role="group" aria-label="Deck"><button class="btn secondary" type="button" data-m="all" aria-pressed="true">All</button><button class="btn secondary" type="button" data-m="still" aria-pressed="false">Still learning</button><span id="fcCount" aria-live="polite"></span></div>' +
    '<div class="card" id="fc" tabindex="0" role="button" aria-label="Flashcard. Activate to flip."><div class="card-inner"><div class="card-face front" id="fcFront"></div><div class="card-face back" id="fcBack"></div></div></div>' +
    '<div class="flash-ctrl"><button class="btn secondary" type="button" id="fcPrev">← Previous</button><button class="btn" type="button" id="fcStill" aria-pressed="false">Still learning</button><button class="btn secondary" type="button" id="fcNext">Next →</button></div>' +
    '<h2>All key terms</h2><dl class="termlist">' + terms.map(function(t){ return "<dt>" + esc(t.t) + "</dt><dd>" + esc(t.d) + "</dd>"; }).join("") + "</dl>";
  main.appendChild(wrap);
  var fc = wrap.querySelector("#fc");
  function rebuild(){ deck = mode === "all" ? terms : terms.filter(function(t){ return store.still[t.t]; }); if(idx >= deck.length) idx = 0; show(); }
  function show(){
    fc.classList.remove("flipped");
    var cnt = wrap.querySelector("#fcCount");
    if(!deck.length){ wrap.querySelector("#fcFront").textContent = "No cards marked Still learning yet."; wrap.querySelector("#fcBack").textContent = ""; cnt.textContent = "0 cards"; return; }
    var t = deck[idx];
    wrap.querySelector("#fcFront").textContent = t.t; wrap.querySelector("#fcBack").textContent = t.d;
    cnt.textContent = "Card " + (idx + 1) + " of " + deck.length;
    var st = wrap.querySelector("#fcStill"); var on = !!store.still[t.t];
    st.setAttribute("aria-pressed", on ? "true" : "false"); st.textContent = on ? "Remove from Still learning" : "Still learning";
  }
  function flip(){ fc.classList.toggle("flipped"); }
  fc.addEventListener("click", flip);
  fc.addEventListener("keydown", function(e){ if(e.key === "Enter" || e.key === " "){ e.preventDefault(); flip(); } if(e.key === "ArrowRight"){ next(); } if(e.key === "ArrowLeft"){ prev(); } });
  function next(){ if(deck.length){ idx = (idx + 1) % deck.length; show(); } }
  function prev(){ if(deck.length){ idx = (idx - 1 + deck.length) % deck.length; show(); } }
  wrap.querySelector("#fcNext").addEventListener("click", next);
  wrap.querySelector("#fcPrev").addEventListener("click", prev);
  wrap.querySelector("#fcStill").addEventListener("click", function(){ if(!deck.length) return; var t = deck[idx]; if(store.still[t.t]) delete store.still[t.t]; else store.still[t.t] = 1; save(); if(mode === "still") rebuild(); else show(); });
  wrap.querySelectorAll("[data-m]").forEach(function(b){ b.addEventListener("click", function(){ mode = b.getAttribute("data-m"); wrap.querySelectorAll("[data-m]").forEach(function(x){ x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); idx = 0; rebuild(); }); });
  rebuild();
}

/* ---------- page renderers ---------- */
function homeHtml(){
  var first = P.filter(function(p){ return p.kind === "text"; });
  var h = '<div class="home-hero"><p class="kicker">Overview</p><p>Welcome to <strong>' + esc(M.title) + "</strong>. This chapter moves from the normal immune system to immunodeficiency, hypersensitivity, allergy and anaphylaxis, and HIV infection, with a Canadian nursing lens throughout.</p>";
  h += "<p>Work through the sections in order, then test yourself with the two unfolding cases and two practice sets (" + QLIST.length + " questions). Your progress is saved in this browser.</p></div>";
  h += '<h2>Contents</h2><div class="home-grid">';
  P.forEach(function(p){ if(p.id !== "home") h += '<a href="#' + p.id + '">' + esc(p.title) + "</a>"; });
  h += "</div>";
  return h;
}
function aboutHtml(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function render(id){
  var p = P.filter(function(x){ return x.id === id; })[0] || P[0];
  var i = P.indexOf(p);
  var h = '<p class="kicker">Chapter ' + M.chapter + "</p><h1 tabindex=\"-1\" id=\"pageTitle\">" + esc(p.title) + "</h1>";
  if(p.kind === "home") h += homeHtml();
  else if(p.kind === "about") h += aboutHtml();
  else if(p.kind === "case"){
    var caseHtml = p.case || "";
    var placed = {};
    caseHtml = caseHtml.replace(/<div class="qslot" data-q="(q\d+)"><\/div>/g, function(m, qid){ placed[qid] = 1; return QS[qid] ? qCard(QS[qid]) : ""; });
    h += '<div class="casebox">' + caseHtml + "</div>";
    (p.qids || []).forEach(function(qid){ if(!placed[qid] && QS[qid]) h += qCard(QS[qid]); });
  } else if(p.kind === "questions"){
    h += (p.html || "") + (p.qids || []).map(function(qid){ return qCard(QS[qid]); }).join("");
  } else h += p.html || "";
  main.innerHTML = h;
  if(p.kind === "terms") renderTerms();
  wireQuestions(main);
  var pager = '<nav class="pager" aria-label="Page navigation">';
  pager += i > 0 ? '<a href="#' + P[i-1].id + '">← ' + esc(P[i-1].title) + "</a>" : "<span></span>";
  pager += i < P.length - 1 ? '<a href="#' + P[i+1].id + '">' + esc(P[i+1].title) + " →</a>" : "<span></span>";
  pager += "</nav>";
  main.insertAdjacentHTML("beforeend", pager);
  store.read[p.id] = 1; save();
  buildToc();
  document.querySelectorAll(".toc a").forEach(function(a){ if(a.getAttribute("data-id") === p.id) a.setAttribute("aria-current","page"); });
  return p;
}
function buildTocKeep(){ var cur = location.hash.slice(1) || "home"; buildToc(); document.querySelectorAll(".toc a").forEach(function(a){ if(a.getAttribute("data-id") === cur) a.setAttribute("aria-current","page"); }); }

/* ---------- router ---------- */
var pageIds = P.map(function(p){ return p.id; });
function route(){
  var hash = decodeURIComponent(location.hash.slice(1)) || "home";
  var target = null;
  if(pageIds.indexOf(hash) === -1){
    // anchor inside a page (e.g., a figure or a heading)
    for(var k = 0; k < P.length; k++){ if((P[k].html || "").indexOf('id="' + hash + '"') > -1 || (P[k].case || "").indexOf('id="' + hash + '"') > -1){ target = hash; hash = P[k].id; break; } }
    if(!target) hash = "home";
  }
  render(hash);
  closeMenu();
  if(target){ var el = document.getElementById(target); if(el){ el.scrollIntoView(); el.setAttribute("tabindex","-1"); el.focus({preventScroll:true}); return; } }
  window.scrollTo(0, 0);
  var t = document.getElementById("pageTitle"); if(t) t.focus({preventScroll:true});
  if(pendingMark){ highlight(pendingMark); pendingMark = null; }
}
window.addEventListener("hashchange", route);

/* ---------- search ---------- */
var index = P.map(function(p){
  var txt = (p.html || "") + " " + (p.case || "");
  if(p.qids) txt += " " + p.qids.map(function(id){ var q = QS[id]; return q ? q.stem + " " + q.opts.join(" ") + " " + q.rat : ""; }).join(" ");
  if(p.kind === "terms") txt += " " + D.terms.map(function(t){ return t.t + " " + t.d; }).join(" ");
  txt = txt.replace(/<img[^>]*>/g, " ").replace(/<[^>]+>/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&nbsp;/g, " ").replace(/\s+/g, " ");
  return {id: p.id, title: p.title, text: txt};
});
var pendingMark = null;
var qEl = document.getElementById("q"), resEl = document.getElementById("results");
function escRe(s){ return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
qEl.addEventListener("input", function(){
  var term = qEl.value.trim();
  if(term.length < 2){ resEl.innerHTML = ""; return; }
  var re = new RegExp(escRe(term), "i"), out = [];
  index.forEach(function(e){
    var m = e.text.search(re);
    if(m > -1 || re.test(e.title)){
      var start = Math.max(0, m - 50), snip = m > -1 ? e.text.substr(start, 140) : "";
      snip = esc(snip).replace(new RegExp(escRe(esc(term)), "ig"), function(x){ return "<mark>" + x + "</mark>"; });
      out.push('<li><a href="#' + e.id + '" data-term="' + esc(term) + '"><span class="rt">' + esc(e.title) + "</span>" + (snip ? "…" + snip + "…" : "") + "</a></li>");
    }
  });
  resEl.innerHTML = out.length ? out.join("") : "<li><span style=\"font-size:.86rem;color:var(--muted)\">No matches.</span></li>";
});
resEl.addEventListener("click", function(e){
  var a = e.target.closest("a"); if(!a) return;
  var term = a.getAttribute("data-term"), id = a.getAttribute("href").slice(1);
  if(location.hash.slice(1) === id){ e.preventDefault(); render(id); highlight(term); }
  else { pendingMark = term; }
});
function highlight(term){
  if(!term) return;
  var re = new RegExp(escRe(term), "ig"), reT = new RegExp(escRe(term), "i"), first = null;
  var walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, {acceptNode: function(n){ return n.parentNode && !/^(SCRIPT|STYLE|MARK)$/.test(n.parentNode.nodeName) && reT.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT; }});
  var nodes = []; while(walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(function(n){
    re.lastIndex = 0;
    var frag = document.createDocumentFragment(), last = 0, s = n.nodeValue, m;
    while((m = re.exec(s))){ frag.appendChild(document.createTextNode(s.slice(last, m.index))); var mk = document.createElement("mark"); mk.textContent = m[0]; frag.appendChild(mk); if(!first) first = mk; last = m.index + m[0].length; }
    frag.appendChild(document.createTextNode(s.slice(last)));
    n.parentNode.replaceChild(frag, n);
  });
  if(first) first.scrollIntoView({block:"center"});
}

route();
})();
