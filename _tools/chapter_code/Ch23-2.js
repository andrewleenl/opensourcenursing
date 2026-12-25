
(function(){
"use strict";
var D = JSON.parse(document.getElementById('data').textContent);
var M = D.meta, P = D.pages, Q = {}, store = M.store;
D.questions.forEach(function(q){ Q[q.id] = q; });
var LET = "abcdefghij";

/* ---------- storage (safe) ---------- */
function load(){ try{ var s = localStorage.getItem(store); return s ? JSON.parse(s) : {}; }catch(e){ return {}; } }
var S = load(); S.read = S.read || {}; S.ans = S.ans || {}; S.res = S.res || {}; S.learn = S.learn || {};
function save(){ try{ localStorage.setItem(store, JSON.stringify(S)); }catch(e){} }

/* ---------- theme ---------- */
var THEMES = ["auto","light","dark"];
function applyTheme(t){
  var r = document.documentElement;
  if(t === "auto"){ r.removeAttribute("data-theme"); } else { r.setAttribute("data-theme", t); }
  var b = document.getElementById("theme-btn");
  b.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1);
}
var theme = "auto"; try{ theme = localStorage.getItem("osn-theme") || "auto"; }catch(e){}
applyTheme(theme);
document.getElementById("theme-btn").addEventListener("click", function(){
  theme = THEMES[(THEMES.indexOf(theme)+1)%3]; applyTheme(theme);
  try{ localStorage.setItem("osn-theme", theme); }catch(e){}
});

/* ---------- header / side ---------- */
document.getElementById("hdr-book").textContent = M.book;
document.getElementById("side-book").textContent = M.book;
document.getElementById("side-ch").textContent = "Chapter " + M.chapter + ": " + M.title;
var side = document.getElementById("side"), menuBtn = document.getElementById("menu-btn");
menuBtn.addEventListener("click", function(){
  var o = side.classList.toggle("open"); menuBtn.setAttribute("aria-expanded", o ? "true" : "false");
  if(o){ var f = side.querySelector("a,input,button"); if(f) f.focus(); }
});
document.addEventListener("keydown", function(e){ if(e.key === "Escape" && side.classList.contains("open")){ side.classList.remove("open"); menuBtn.setAttribute("aria-expanded","false"); menuBtn.focus(); } });

function esc(s){ return String(s).replace(/[&<>"']/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); }
function strip(h){ var d = document.createElement("div"); d.innerHTML = h.replace(/<img[^>]*>/g,""); return d.textContent || ""; }
function groupOf(p){
  if(p.kind === "case" || p.kind === "questions") return "Study";
  if(p.id === "references" || p.kind === "about") return "Back matter";
  return "Chapter";
}
function pageQs(p){ return (p.qids || []).map(function(id){ return Q[id]; }).filter(Boolean); }
function scoreOf(p){ var qs = pageQs(p), c = 0, d = 0; qs.forEach(function(q){ if(S.res[q.id] !== undefined){ d++; if(S.res[q.id]) c++; } }); return {c:c, d:d, n:qs.length}; }

/* ---------- TOC ---------- */
function buildTOC(cur){
  var groups = {"Chapter":[], "Study":[], "Back matter":[]};
  P.forEach(function(p){ groups[groupOf(p)].push(p); });
  var html = "";
  Object.keys(groups).forEach(function(g){
    html += '<h2 id="toc-' + g.replace(/\s/g,"") + '">' + g + '</h2><ol aria-labelledby="toc-' + g.replace(/\s/g,"") + '">';
    groups[g].forEach(function(p){
      var extra = "";
      if(p.qids && p.qids.length){ var s = scoreOf(p); extra = '<span class="score" aria-label="' + s.c + ' of ' + s.n + ' correct">' + s.c + "/" + s.n + "</span>"; }
      else if(S.read[p.id]){ extra = '<span class="tick" aria-label="read">✓</span>'; }
      html += '<li><a href="#' + p.id + '"' + (p.id === cur ? ' aria-current="page"' : "") + '><span>' + esc(p.title) + "</span>" + extra + "</a></li>";
    });
    html += "</ol>";
  });
  document.getElementById("toc").innerHTML = html;
}
function updateProgress(){
  var readable = P.filter(function(p){ return !(p.qids && p.qids.length); });
  var r = readable.filter(function(p){ return S.read[p.id]; }).length;
  var total = D.questions.length, c = 0;
  D.questions.forEach(function(q){ if(S.res[q.id]) c++; });
  document.getElementById("ptext").textContent = r + " of " + readable.length + " pages read · " + c + " of " + total + " questions correct";
  var pct = Math.round(((r/readable.length) + (c/total)) * 50);
  document.getElementById("pbar").style.width = pct + "%";
}

/* ---------- question rendering ---------- */
function qHTML(q){
  var type = q.multi ? "checkbox" : "radio";
  var h = '<div class="q" id="' + q.id + '"><fieldset><legend><span class="qmeta">' +
    '<span class="chip">Question ' + q.n + '</span><span class="chip' + (q.tag === "RN" ? " rn" : "") + '">' + esc(q.tag) + '</span>' +
    '<span class="chip">' + esc(q.level) + '</span>' + (q.multi ? '<span class="chip sata">Select all that apply</span>' : "") +
    '</span><span class="stem">' + q.stem + '</span></legend>';
  q.opts.forEach(function(o, i){
    var l = LET[i], idn = q.id + "-" + l;
    h += '<label class="opt" for="' + idn + '"><input type="' + type + '" name="' + q.id + '" id="' + idn + '" value="' + l + '"><span class="letter">' + l.toUpperCase() + '.</span><span>' + o + '</span></label>';
  });
  h += '</fieldset><div class="q-actions"><button class="btn" type="button" data-check="' + q.id + '">Check answer</button><button class="btn ghost" type="button" data-reset="' + q.id + '">Try again</button></div><div class="fb" id="fb-' + q.id + '" aria-live="polite"></div></div>';
  return h;
}
function showFeedback(q, chosen){
  var box = document.getElementById(q.id); if(!box) return;
  var ok = chosen.slice().sort().join() === q.ans.slice().sort().join();
  box.querySelectorAll(".opt").forEach(function(lab){
    var v = lab.querySelector("input").value; lab.classList.remove("correct","wrong");
    if(q.ans.indexOf(v) > -1) lab.classList.add("correct"); else if(chosen.indexOf(v) > -1) lab.classList.add("wrong");
    lab.querySelector("input").checked = chosen.indexOf(v) > -1;
  });
  var ansTxt = q.ans.map(function(a){ return a.toUpperCase(); }).join(", ");
  document.getElementById("fb-" + q.id).innerHTML = '<div class="feedback ' + (ok ? "ok" : "no") + '"><p class="verdict">' + (ok ? "Correct." : "Not quite. The correct answer" + (q.ans.length > 1 ? "s are " : " is ") + ansTxt + ".") + '</p><div>' + q.rat + "</div></div>";
}
function wireQuestions(root, p){
  root.addEventListener("click", function(e){
    var c = e.target.closest("[data-check]"), r = e.target.closest("[data-reset]");
    if(c){
      var q = Q[c.getAttribute("data-check")], chosen = [];
      document.querySelectorAll('input[name="' + q.id + '"]:checked').forEach(function(i){ chosen.push(i.value); });
      if(!chosen.length){ document.getElementById("fb-" + q.id).innerHTML = '<div class="feedback"><p class="verdict">Choose ' + (q.multi ? "at least one option" : "an option") + " first.</p></div>"; return; }
      S.ans[q.id] = chosen; S.res[q.id] = chosen.slice().sort().join() === q.ans.slice().sort().join(); save();
      showFeedback(q, chosen); renderScore(p); buildTOC(p.id); updateProgress();
    }
    if(r){
      var q2 = Q[r.getAttribute("data-reset")];
      delete S.ans[q2.id]; delete S.res[q2.id]; save();
      var box = document.getElementById(q2.id);
      box.querySelectorAll(".opt").forEach(function(l){ l.classList.remove("correct","wrong"); l.querySelector("input").checked = false; });
      document.getElementById("fb-" + q2.id).innerHTML = ""; renderScore(p); buildTOC(p.id); updateProgress();
      var first = box.querySelector("input"); if(first) first.focus();
    }
  });
}
function renderScore(p){
  var el = document.getElementById("page-score"); if(!el) return;
  var s = scoreOf(p);
  el.querySelector("span").textContent = "Score on this page: " + s.c + " of " + s.n + " correct (" + s.d + " answered)";
}

/* ---------- special pages ---------- */
function homeHTML(){
  var h = '<div class="hero"><p class="chapno">Chapter ' + esc(M.chapter) + '</p><h1>' + esc(M.title) + '</h1>' +
    '<p class="lead"><em>' + esc(M.book) + '</em></p><p>' + esc(M.author) + '</p>' +
    '<div class="badges"><span class="badge">' + esc(M.version) + '</span><span class="badge">' + esc(M.licence) + '</span><span class="badge">AODA &amp; WCAG 2.1 AA</span><span class="badge">' + D.questions.length + ' practice questions</span></div>' +
    '<p><a class="btn" href="#outcomes" style="text-decoration:none;display:inline-block">Begin the chapter →</a></p></div>';
  h += '<h2>How to use this chapter</h2><p>Work through the numbered sections in order: each one builds on the normal physiology in the Introduction. Callout boxes flag content for specific purposes; boxes marked <strong>Going Deeper</strong> are required for RN students and optional for PN students. The two unfolding cases and two practice sets let you apply what you have read; each question explains why every option is right or wrong and links back to the section that teaches it. Your progress and answers are saved in this browser only.</p>';
  h += '<h2>In this chapter</h2><div class="grid-links">';
  P.forEach(function(p){ if(p.kind === "home") return; h += '<a href="#' + p.id + '"><b>' + esc(p.title) + '</b><small>' + groupOf(p) + '</small></a>'; });
  return h + "</div>";
}
function aboutHTML(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
var fcState = {filter:"all", i:0, flipped:false};
function termsHTML(){
  return '<h1>Key Terms</h1><p>Study the bolded terms from this chapter as flashcards. Select the card (or press Enter or Space) to flip it. Mark terms you are still learning to review them on their own.</p>' +
  '<div class="fc-controls" role="group" aria-label="Flashcard deck"><button class="btn ghost" type="button" id="fc-all" aria-pressed="true">All</button><button class="btn ghost" type="button" id="fc-learn" aria-pressed="false">Still learning</button><span class="fc-count" id="fc-count" aria-live="polite"></span></div>' +
  '<div class="card"><div class="card-inner" id="fc-card" role="button" tabindex="0" aria-live="polite"></div></div>' +
  '<div class="fc-controls"><button class="btn ghost" type="button" id="fc-prev">← Previous</button><button class="btn" type="button" id="fc-flip">Flip card</button><button class="btn ghost" type="button" id="fc-next">Next →</button><button class="btn ghost" type="button" id="fc-mark" aria-pressed="false">Still learning</button></div>' +
  '<h2>All terms</h2><dl class="term-list">' + D.terms.map(function(t){ return '<div><dt>' + esc(t.t) + '</dt><dd>' + esc(t.d) + '</dd></div>'; }).join("") + '</dl>';
}
function deck(){ return fcState.filter === "all" ? D.terms : D.terms.filter(function(t){ return S.learn[t.t]; }); }
function drawCard(){
  var d = deck(), card = document.getElementById("fc-card"); if(!card) return;
  document.getElementById("fc-all").setAttribute("aria-pressed", fcState.filter === "all");
  document.getElementById("fc-learn").setAttribute("aria-pressed", fcState.filter !== "all");
  if(!d.length){ card.innerHTML = '<p class="card-def">No terms marked “Still learning” yet. Switch to All and mark the terms you want to review.</p>'; document.getElementById("fc-count").textContent = "0 cards"; return; }
  if(fcState.i >= d.length) fcState.i = 0; if(fcState.i < 0) fcState.i = d.length - 1;
  var t = d[fcState.i];
  card.innerHTML = fcState.flipped ? '<p class="card-def">' + esc(t.d) + '</p><p class="card-hint">' + esc(t.t) + '</p>' : '<p class="card-term">' + esc(t.t) + '</p><p class="card-hint">Select to show the definition</p>';
  card.setAttribute("aria-label", fcState.flipped ? "Definition of " + t.t : "Term: " + t.t + ". Select to flip.");
  document.getElementById("fc-count").textContent = "Card " + (fcState.i + 1) + " of " + d.length;
  var mk = document.getElementById("fc-mark"); mk.setAttribute("aria-pressed", S.learn[t.t] ? "true" : "false"); mk.textContent = S.learn[t.t] ? "✓ Still learning" : "Mark: still learning";
}
function wireTerms(){
  function flip(){ fcState.flipped = !fcState.flipped; drawCard(); }
  document.getElementById("fc-card").addEventListener("click", flip);
  document.getElementById("fc-card").addEventListener("keydown", function(e){ if(e.key === "Enter" || e.key === " "){ e.preventDefault(); flip(); } });
  document.getElementById("fc-flip").addEventListener("click", flip);
  document.getElementById("fc-next").addEventListener("click", function(){ fcState.i++; fcState.flipped = false; drawCard(); });
  document.getElementById("fc-prev").addEventListener("click", function(){ fcState.i--; fcState.flipped = false; drawCard(); });
  document.getElementById("fc-all").addEventListener("click", function(){ fcState.filter = "all"; fcState.i = 0; fcState.flipped = false; drawCard(); });
  document.getElementById("fc-learn").addEventListener("click", function(){ fcState.filter = "learn"; fcState.i = 0; fcState.flipped = false; drawCard(); });
  document.getElementById("fc-mark").addEventListener("click", function(){ var d = deck(); if(!d.length) return; var t = d[fcState.i]; if(S.learn[t.t]) delete S.learn[t.t]; else S.learn[t.t] = 1; save(); drawCard(); });
  drawCard();
}

/* ---------- render page ---------- */
var current = null;
function render(id, hl){
  var p = P.filter(function(x){ return x.id === id; })[0];
  var anchor = null;
  if(!p){
    // anchor inside a page?
    for(var i = 0; i < P.length; i++){ if(P[i].html && P[i].html.indexOf('id="' + id + '"') > -1){ p = P[i]; anchor = id; break; } }
    if(!p){ var qq = Q[id]; if(qq){ p = P.filter(function(x){ return (x.qids||[]).indexOf(id) > -1; })[0]; anchor = id; } }
    if(!p) p = P[0];
  }
  current = p;
  var el = document.getElementById("page"), html = "";
  if(p.kind === "home") html = homeHTML();
  else if(p.kind === "about") html = aboutHTML();
  else if(p.kind === "terms") html = termsHTML();
  else if(p.kind === "case" || p.kind === "questions"){
    var body = p.kind === "case" ? (p.case || "") : (p.html || "");
    if(p.kind === "questions" && !/<h1/.test(body)) body = "<h1>" + esc(p.title) + "</h1>" + body;
    var used = {};
    body = body.replace(/<div class="q-slot" data-q="([^"]+)"><\/div>/g, function(m, qid){ used[qid] = 1; return Q[qid] ? qHTML(Q[qid]) : ""; });
    pageQs(p).forEach(function(q){ if(!used[q.id]) body += qHTML(q); });
    html = body + '<div class="page-score" id="page-score"><span></span><button class="btn ghost" type="button" id="reset-page">Reset this page</button></div>';
  }
  else html = p.html;
  // pager
  var idx = P.indexOf(p), prev = P[idx-1], next = P[idx+1];
  html += '<nav class="pager" aria-label="Previous and next pages">' + (prev ? '<a class="prev" href="#' + prev.id + '"><small>Previous</small>' + esc(prev.title) + '</a>' : "<span></span>") + (next ? '<a class="next" href="#' + next.id + '"><small>Next</small>' + esc(next.title) + '</a>' : "") + "</nav>";
  el.innerHTML = html;
  if(p.kind === "terms") wireTerms();
  if(p.qids && p.qids.length){
    var fresh = el.cloneNode(false); // remove old listeners by replacing node
    fresh.innerHTML = el.innerHTML; el.parentNode.replaceChild(fresh, el); el = fresh;
    wireQuestions(el, p);
    pageQs(p).forEach(function(q){ if(S.ans[q.id]) showFeedback(q, S.ans[q.id]); });
    renderScore(p);
    var rp = document.getElementById("reset-page");
    rp.addEventListener("click", function(){ pageQs(p).forEach(function(q){ delete S.ans[q.id]; delete S.res[q.id]; }); save(); render(p.id); });
  } else {
    S.read[p.id] = 1; save();
  }
  document.title = p.title + " · Ch " + M.chapter + " " + M.title + " · " + M.book;
  buildTOC(p.id); updateProgress();
  if(hl) highlight(el, hl);
  if(side.classList.contains("open")){ side.classList.remove("open"); menuBtn.setAttribute("aria-expanded","false"); }
  if(anchor){ var a = document.getElementById(anchor); if(a){ a.scrollIntoView(); a.setAttribute("tabindex","-1"); a.focus({preventScroll:true}); return; } }
  window.scrollTo(0,0);
  var h1 = el.querySelector("h1"); var mainEl = document.getElementById("main");
  if(h1){ h1.setAttribute("tabindex","-1"); h1.focus({preventScroll:true}); } else { mainEl.focus({preventScroll:true}); }
}
function highlight(root, term){
  if(!term || term.length < 2) return;
  var re = new RegExp("(" + term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi"), first = null;
  var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, { acceptNode: function(n){ return (n.parentNode && /SCRIPT|STYLE|MARK|BUTTON/.test(n.parentNode.nodeName)) ? NodeFilter.FILTER_REJECT : (re.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP); } });
  var nodes = []; while(walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(function(n){
    var span = document.createElement("span"); span.innerHTML = esc(n.nodeValue).replace(re, "<mark>$1</mark>");
    n.parentNode.replaceChild(span, n); if(!first) first = span.querySelector("mark");
  });
  if(first) first.scrollIntoView({block:"center"});
}

/* ---------- search ---------- */
var INDEX = P.map(function(p){
  var txt = p.kind === "terms" ? D.terms.map(function(t){ return t.t + " " + t.d; }).join(" ") :
            p.kind === "case" ? strip(p.case || "") + " " + pageQs(p).map(function(q){ return strip(q.stem); }).join(" ") :
            p.kind === "questions" ? pageQs(p).map(function(q){ return strip(q.stem); }).join(" ") :
            p.kind === "home" || p.kind === "about" ? "" : strip(p.html || "");
  return {id:p.id, title:p.title, text:txt.replace(/\s+/g," ")};
});
var qEl = document.getElementById("q"), resEl = document.getElementById("results"), tmr;
qEl.addEventListener("input", function(){ clearTimeout(tmr); tmr = setTimeout(doSearch, 120); });
function doSearch(){
  var t = qEl.value.trim(); if(t.length < 2){ resEl.innerHTML = ""; return; }
  var lt = t.toLowerCase(), out = [];
  INDEX.forEach(function(it){
    var i = it.text.toLowerCase().indexOf(lt), inTitle = it.title.toLowerCase().indexOf(lt) > -1;
    if(i > -1 || inTitle){
      var count = it.text.toLowerCase().split(lt).length - 1;
      var snip = i > -1 ? it.text.substr(Math.max(0, i - 40), 120) : "";
      out.push({id:it.id, title:it.title, count:count, snip:snip});
    }
  });
  if(!out.length){ resEl.innerHTML = '<li><small>No matches for “' + esc(t) + '”.</small></li>'; return; }
  var re = new RegExp("(" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi");
  resEl.innerHTML = out.map(function(o){ return '<li><a href="#' + o.id + '" data-hl="' + esc(t) + '">' + esc(o.title) + ' <small>' + o.count + ' match' + (o.count === 1 ? "" : "es") + (o.snip ? " · …" + esc(o.snip).replace(re, "<mark>$1</mark>") + "…" : "") + '</small></a></li>'; }).join("");
}
resEl.addEventListener("click", function(e){
  var a = e.target.closest("a[data-hl]"); if(!a) return; e.preventDefault();
  var id = a.getAttribute("href").slice(1), t = a.getAttribute("data-hl");
  if(location.hash.slice(1) === id){ render(id, t); } else { pendingHL = t; location.hash = id; }
});
var pendingHL = null;

/* ---------- router ---------- */
function route(){
  var id = decodeURIComponent(location.hash.slice(1)) || "home";
  render(id, pendingHL); pendingHL = null;
}
window.addEventListener("hashchange", route);
route();
})();
