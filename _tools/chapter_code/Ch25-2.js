
(function(){
"use strict";
var D = JSON.parse(document.getElementById("data").textContent);
var M = D.meta, P = D.pages, Q = {}, LET = "abcdefgh";
D.questions.forEach(function(q){ Q[q.id] = q; });
var pageIndex = {}; P.forEach(function(p,i){ pageIndex[p.id] = i; });

/* ---------- storage (always guarded) ---------- */
var state = {read:{}, ans:{}, fc:{}, theme:"auto"};
function load(){ try{ var s = localStorage.getItem(M.store); if(s){ var o = JSON.parse(s); for(var k in o){ state[k] = o[k]; } } }catch(e){} }
function save(){ try{ localStorage.setItem(M.store, JSON.stringify(state)); }catch(e){} }
load();

/* ---------- theme ---------- */
var themeBtn = document.getElementById("themeBtn");
function applyTheme(){
  var t = state.theme || "auto";
  if(t === "auto"){ document.documentElement.removeAttribute("data-theme"); }
  else { document.documentElement.setAttribute("data-theme", t); }
  themeBtn.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1);
  themeBtn.setAttribute("aria-label", "Colour theme: " + t + ". Activate to change.");
}
themeBtn.addEventListener("click", function(){
  var order = ["auto","light","dark"]; state.theme = order[(order.indexOf(state.theme||"auto")+1)%3]; save(); applyTheme();
});
applyTheme();

/* ---------- mobile menu ---------- */
var side = document.getElementById("side"), menuBtn = document.getElementById("menuBtn");
menuBtn.addEventListener("click", function(){
  var open = side.classList.toggle("open"); menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
  if(open){ var f = side.querySelector("a,input,button"); if(f) f.focus(); }
});
document.addEventListener("keydown", function(e){
  if(e.key === "Escape" && side.classList.contains("open")){ side.classList.remove("open"); menuBtn.setAttribute("aria-expanded","false"); menuBtn.focus(); }
});
function closeMenu(){ if(side.classList.contains("open")){ side.classList.remove("open"); menuBtn.setAttribute("aria-expanded","false"); } }

/* ---------- helpers ---------- */
function esc(s){ return String(s).replace(/[&<>"']/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]; }); }
function strip(html){ var d = document.createElement("div"); d.innerHTML = html.replace(/<img[^>]*>/g," "); return (d.textContent || "").replace(/\s+/g," ").trim(); }
function qScore(ids){
  var c = 0, n = 0;
  (ids||[]).forEach(function(id){ var a = state.ans[id]; if(a && a.done){ n++; if(a.ok) c++; } });
  return {c:c, n:n, t:(ids||[]).length};
}
function group(p){
  if(p.kind === "case" || p.kind === "questions" || p.kind === "terms" || p.id === "summary") return "Study";
  if(p.id === "references" || p.kind === "about") return "Back matter";
  return "Chapter";
}

/* ---------- sidebar ---------- */
document.getElementById("sideBook").textContent = M.book;
document.getElementById("sideChap").textContent = "Chapter " + M.chapter + ": " + M.title;
function renderToc(current){
  var groups = {"Chapter":[], "Study":[], "Back matter":[]};
  P.forEach(function(p){ groups[group(p)].push(p); });
  var html = "";
  ["Chapter","Study","Back matter"].forEach(function(g){
    html += "<h2>" + g + "</h2><ol>";
    groups[g].forEach(function(p){
      var meta = "";
      if(p.qids && p.qids.length){ var s = qScore(p.qids); meta = s.n ? (s.c + "/" + s.t) : ""; }
      else if(state.read[p.id]){ meta = "✓"; }
      var label = meta === "✓" ? '<span class="meta" aria-label="read">✓</span>' : (meta ? '<span class="meta" aria-label="' + meta.replace("/"," of ") + ' correct">' + meta + "</span>" : "");
      html += '<li><a href="#' + p.id + '"' + (p.id === current ? ' aria-current="page"' : "") + "><span>" + esc(p.title) + "</span>" + label + "</a></li>";
    });
    html += "</ol>";
  });
  document.getElementById("toc").innerHTML = html;
  var readable = P.length, read = P.filter(function(p){ return state.read[p.id]; }).length;
  var all = D.questions.map(function(q){ return q.id; }), s = qScore(all);
  document.getElementById("progressText").textContent = read + " of " + readable + " pages read · " + s.c + " of " + s.t + " questions correct";
  document.getElementById("progressBar").style.width = Math.round(100 * read / readable) + "%";
}

/* ---------- questions ---------- */
function renderQuestion(q){
  var type = q.multi ? "checkbox" : "radio";
  var h = '<div class="q" id="' + q.id + '"><fieldset><legend><span class="q-head"><span class="q-num">Question ' + q.n + '</span>' +
    '<span class="chip' + (q.tag === "RN" ? " rn" : "") + '">' + esc(q.tag) + '</span><span class="chip">' + (q.multi ? "Select all that apply" : "Multiple choice") + "</span></span>" + q.stem + "</legend><ul class=\"opts\">";
  q.opts.forEach(function(o,i){
    var L = LET.charAt(i);
    h += '<li><label for="' + q.id + "-" + L + '"><input type="' + type + '" name="' + q.id + '" id="' + q.id + "-" + L + '" value="' + L + '"><span class="letter">' + L.toUpperCase() + '.</span><span>' + o + "</span></label></li>";
  });
  h += '</ul><div class="q-actions"><button type="button" class="btn" data-check="' + q.id + '">Check answer</button><button type="button" class="btn secondary" data-reset="' + q.id + '">Try again</button></div>' +
       '<div class="fb" aria-live="polite"></div></fieldset></div>';
  return h;
}
function showResult(q, picked, root){
  var box = root.querySelector("#" + q.id); if(!box) return;
  var ok = picked.length === q.ans.length && picked.every(function(x){ return q.ans.indexOf(x) > -1; });
  box.querySelectorAll("input").forEach(function(inp){
    inp.checked = picked.indexOf(inp.value) > -1; inp.disabled = true;
    var lab = inp.closest("label"); lab.classList.remove("correct","wrong");
    if(q.ans.indexOf(inp.value) > -1) lab.classList.add("correct");
    else if(inp.checked) lab.classList.add("wrong");
  });
  var key = q.ans.map(function(x){ return x.toUpperCase(); }).join(", ");
  box.querySelector(".fb").innerHTML = '<div class="feedback ' + (ok ? "ok" : "no") + '"><span class="verdict">' + (ok ? "Correct." : "Not quite. Correct answer: " + key + ".") + "</span>" + q.rat + "</div>";
  box.querySelector("[data-check]").disabled = true;
  return ok;
}
function bindQuestions(root, page){
  root.querySelectorAll("[data-check]").forEach(function(b){
    b.addEventListener("click", function(){
      var q = Q[b.getAttribute("data-check")], box = root.querySelector("#" + q.id);
      var picked = Array.prototype.map.call(box.querySelectorAll("input:checked"), function(i){ return i.value; });
      if(!picked.length){ box.querySelector(".fb").innerHTML = '<div class="feedback no"><span class="verdict">Choose an answer first.</span></div>'; return; }
      var ok = showResult(q, picked, root);
      state.ans[q.id] = {p:picked, ok:ok, done:true}; save(); renderToc(page.id); updateScore(root, page);
    });
  });
  root.querySelectorAll("[data-reset]").forEach(function(b){
    b.addEventListener("click", function(){
      var id = b.getAttribute("data-reset"), box = root.querySelector("#" + id);
      delete state.ans[id]; save();
      box.querySelectorAll("input").forEach(function(i){ i.checked = false; i.disabled = false; i.closest("label").classList.remove("correct","wrong"); });
      box.querySelector(".fb").innerHTML = ""; box.querySelector("[data-check]").disabled = false;
      renderToc(page.id); updateScore(root, page); box.querySelector("input").focus();
    });
  });
  (page.qids||[]).forEach(function(id){ var a = state.ans[id]; if(a && a.done) showResult(Q[id], a.p, root); });
}
function updateScore(root, page){
  var el = root.querySelector(".score"); if(!el) return; var s = qScore(page.qids);
  el.textContent = "Score: " + s.c + " of " + s.t + " correct (" + s.n + " answered)";
}

/* ---------- flashcards ---------- */
function renderTerms(root){
  var terms = D.terms.slice().sort(function(a,b){ return a.t.localeCompare(b.t); });
  var mode = "all", i = 0, flipped = false;
  root.insertAdjacentHTML("beforeend",
    '<p>Select the card (or press Enter) to flip between term and definition. Mark terms you are still learning to review them on their own.</p>' +
    '<div class="fc-controls" role="group" aria-label="Deck filter"><button type="button" class="btn secondary" data-mode="all" aria-pressed="true">All</button><button type="button" class="btn secondary" data-mode="learn" aria-pressed="false">Still learning</button></div>' +
    '<div class="fc"><button type="button" class="fc-card" id="fcCard" aria-live="polite"></button></div>' +
    '<div class="fc-nav"><button type="button" class="btn secondary" id="fcPrev">Previous</button><button type="button" class="btn secondary" id="fcNext">Next</button><button type="button" class="btn secondary" id="fcMark" aria-pressed="false">Still learning</button><span class="fc-count" id="fcCount"></span></div>' +
    '<h3>All key terms</h3><dl class="term-list">' + terms.map(function(t){ return "<dt>" + esc(t.t) + "</dt><dd>" + esc(t.d) + "</dd>"; }).join("") + "</dl>");
  function deck(){ return mode === "all" ? terms : terms.filter(function(t){ return state.fc[t.t]; }); }
  function draw(){
    var d = deck(), card = root.querySelector("#fcCard"), mark = root.querySelector("#fcMark");
    if(!d.length){ card.innerHTML = '<span class="def">No cards marked "Still learning" yet. Switch to All and mark the terms you want to practise.</span>'; root.querySelector("#fcCount").textContent = ""; mark.disabled = true; return; }
    mark.disabled = false; if(i >= d.length) i = 0; var t = d[i];
    card.innerHTML = flipped ? '<span class="def">' + esc(t.d) + '</span><span class="hint">Definition · select to see the term</span>' : '<span class="term">' + esc(t.t) + '</span><span class="hint">Term · select to see the definition</span>';
    card.setAttribute("aria-label", (flipped ? "Definition of " + t.t + ": " + t.d : "Term: " + t.t) + ". Activate to flip.");
    var on = !!state.fc[t.t]; mark.setAttribute("aria-pressed", on ? "true" : "false"); mark.textContent = on ? "Marked: still learning" : "Still learning";
    root.querySelector("#fcCount").textContent = "Card " + (i + 1) + " of " + d.length;
  }
  root.querySelector("#fcCard").addEventListener("click", function(){ flipped = !flipped; draw(); });
  root.querySelector("#fcNext").addEventListener("click", function(){ var d = deck(); if(d.length){ i = (i + 1) % d.length; flipped = false; draw(); } });
  root.querySelector("#fcPrev").addEventListener("click", function(){ var d = deck(); if(d.length){ i = (i - 1 + d.length) % d.length; flipped = false; draw(); } });
  root.querySelector("#fcMark").addEventListener("click", function(){ var d = deck(); if(!d.length) return; var t = d[i]; if(state.fc[t.t]) delete state.fc[t.t]; else state.fc[t.t] = 1; save(); if(mode === "learn" && !state.fc[t.t]){ flipped = false; } draw(); });
  root.querySelectorAll("[data-mode]").forEach(function(b){ b.addEventListener("click", function(){ mode = b.getAttribute("data-mode"); i = 0; flipped = false; root.querySelectorAll("[data-mode]").forEach(function(x){ x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); draw(); }); });
  draw();
}

/* ---------- page rendering ---------- */
var pageEl = document.getElementById("page");
function render(id, anchor, term){
  var p = P[pageIndex[id]]; if(!p) return;
  var idx = pageIndex[id], h = "";
  var kicker = p.kind === "case" ? "Case study" : p.kind === "questions" ? "Practice questions" : ("Chapter " + M.chapter);
  if(p.kind === "home"){
    h += '<p class="page-kicker">' + esc(M.book) + '</p><h1 class="page-title">Chapter ' + esc(M.chapter) + ": " + esc(M.title) + "</h1>" +
         '<p><strong>' + esc(M.author) + "</strong><br>" + esc(M.org) + " · " + esc(M.licence) + " · " + esc(M.version) + "</p>" + p.html;
    h += "<h3>In this chapter</h3><ol>" + P.filter(function(x){ return x.kind !== "home"; }).map(function(x){ return '<li><a href="#' + x.id + '">' + esc(x.title) + "</a></li>"; }).join("") + "</ol>";
  } else {
    h += '<p class="page-kicker">' + esc(kicker) + '</p><h1 class="page-title">' + esc(p.title) + "</h1>";
    if(p.kind === "case"){
      var body = p.case || "", used = {};
      body = body.replace(/<!--Q:(q\d+)-->/g, function(m, qid){ used[qid] = 1; return Q[qid] ? renderQuestion(Q[qid]) : ""; });
      h += '<p class="score"></p><div class="case-body">' + body + "</div>";
      (p.qids||[]).forEach(function(qid){ if(!used[qid]) h += renderQuestion(Q[qid]); });
    } else if(p.kind === "questions"){
      h += '<p>' + (p.html || "Answer each question, then check your answer to see the rationale.") + '</p><p class="score"></p>';
      (p.qids||[]).forEach(function(qid){ h += renderQuestion(Q[qid]); });
    } else {
      h += p.html.replace(/^\s*<h2>[^<]*<\/h2>/, "");
    }
  }
  var prev = P[idx - 1], next = P[idx + 1];
  h += '<nav class="pager" aria-label="Page">' + (prev ? '<a href="#' + prev.id + '" rel="prev">← ' + esc(prev.title) + "</a>" : "<span></span>") + (next ? '<a href="#' + next.id + '" rel="next">' + esc(next.title) + " →</a>" : "<span></span>") + "</nav>";
  pageEl.innerHTML = h;
  if(p.kind === "terms"){ var w = document.createElement("div"); pageEl.insertBefore(w, pageEl.querySelector(".pager")); renderTerms(w); }
  if(p.qids && p.qids.length){ bindQuestions(pageEl, p); updateScore(pageEl, p); }
  if(term) highlight(pageEl, term);
  state.read[p.id] = 1; save(); renderToc(p.id);
  document.title = p.title + " · Chapter " + M.chapter + " · " + M.book;
  closeMenu();
  var target = anchor ? document.getElementById(anchor) : null;
  if(!target && term){ target = pageEl.querySelector("mark"); }
  if(target){ target.scrollIntoView({block:"start"}); if(!target.hasAttribute("tabindex")) target.setAttribute("tabindex","-1"); target.focus({preventScroll:true}); }
  else { window.scrollTo(0,0); document.getElementById("main").focus({preventScroll:true}); }
}
function highlight(root, term){
  var re = new RegExp("(" + term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi");
  var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), nodes = [], n;
  while((n = walker.nextNode())){ if(n.parentNode && !/SCRIPT|STYLE|BUTTON|INPUT/.test(n.parentNode.nodeName) && re.test(n.nodeValue)) nodes.push(n); re.lastIndex = 0; }
  nodes.forEach(function(node){ var span = document.createElement("span"); span.innerHTML = esc(node.nodeValue).replace(re, "<mark>$1</mark>"); node.parentNode.replaceChild(span, node); });
}

/* ---------- router ---------- */
var anchorPage = null;
function findPageForAnchor(a){
  if(anchorPage === null){
    anchorPage = {};
    P.forEach(function(p){ var src = (p.html || "") + (p.case || ""); src.replace(/\sid="([^"]+)"/g, function(m, id){ if(!anchorPage[id]) anchorPage[id] = p.id; return m; }); });
  }
  return anchorPage[a];
}
var pendingTerm = null;
function route(){
  var h = decodeURIComponent((location.hash || "#home").slice(1));
  if(pageIndex[h] !== undefined){ render(h, null, pendingTerm); }
  else { var pid = findPageForAnchor(h); if(pid) render(pid, h, pendingTerm); else render("home"); }
  pendingTerm = null;
}
window.addEventListener("hashchange", route);

/* ---------- search ---------- */
var index = P.map(function(p){
  var text = p.title + " " + strip((p.html || "") + " " + (p.case || ""));
  if(p.qids) p.qids.forEach(function(id){ var q = Q[id]; text += " " + strip(q.stem + " " + q.opts.join(" ") + " " + q.rat); });
  if(p.kind === "terms") D.terms.forEach(function(t){ text += " " + t.t + " " + t.d; });
  return {id:p.id, title:p.title, text:text};
});
var qIn = document.getElementById("q"), res = document.getElementById("results"), timer;
qIn.addEventListener("input", function(){
  clearTimeout(timer);
  timer = setTimeout(function(){
    var term = qIn.value.trim();
    if(term.length < 2){ res.innerHTML = ""; return; }
    var lo = term.toLowerCase(), out = [];
    index.forEach(function(e){
      var i = e.text.toLowerCase().indexOf(lo);
      if(i > -1){
        var count = e.text.toLowerCase().split(lo).length - 1;
        var s = Math.max(0, i - 50), snip = (s ? "…" : "") + e.text.slice(s, i + term.length + 70) + "…";
        var safe = esc(snip).replace(new RegExp("(" + esc(term).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi"), "<mark>$1</mark>");
        out.push('<li><a href="#' + e.id + '" data-term="' + esc(term) + '"><strong>' + esc(e.title) + " (" + count + ")</strong>" + safe + "</a></li>");
      }
    });
    res.innerHTML = out.length ? out.join("") : "<li>No matches.</li>";
    res.querySelectorAll("a").forEach(function(a){ a.addEventListener("click", function(){ pendingTerm = a.getAttribute("data-term"); if(location.hash === a.getAttribute("href")){ route(); } }); });
  }, 120);
});

route();
})();
