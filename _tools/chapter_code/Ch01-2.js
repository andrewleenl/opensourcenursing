
(function(){
"use strict";
var D = JSON.parse(document.getElementById("data").textContent);
var META = D.meta, PAGES = D.pages, QS = {}, TERMS = D.terms;
D.questions.forEach(function(q){ QS[q.id] = q; });
var byId = {}; PAGES.forEach(function(p, i){ byId[p.id] = i; });

/* ---------- storage (always wrapped) ---------- */
var STORE = META.store, state = {read:{}, ans:{}, learning:{}, theme:"auto"};
function load(){ try{ var s = localStorage.getItem(STORE); if(s){ var o = JSON.parse(s); for(var k in o) state[k] = o[k]; } }catch(e){} }
function save(){ try{ localStorage.setItem(STORE, JSON.stringify(state)); }catch(e){} }
load();

/* ---------- theme ---------- */
var themeBtn = document.getElementById("themeBtn");
function applyTheme(){
  var t = state.theme || "auto";
  if(t === "auto") document.documentElement.removeAttribute("data-theme");
  else document.documentElement.setAttribute("data-theme", t);
  themeBtn.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1);
  themeBtn.setAttribute("aria-label", "Colour theme: " + t + ". Activate to change.");
}
themeBtn.addEventListener("click", function(){
  var order = ["auto","light","dark"]; state.theme = order[(order.indexOf(state.theme || "auto") + 1) % 3]; save(); applyTheme();
});
applyTheme();

/* ---------- mobile menu ---------- */
var side = document.getElementById("side"), menuBtn = document.getElementById("menuBtn");
menuBtn.addEventListener("click", function(){
  var open = side.classList.toggle("open"); menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
});
function closeMenu(){ side.classList.remove("open"); menuBtn.setAttribute("aria-expanded","false"); }

/* ---------- helpers ---------- */
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]; }); }
function stripTags(h){ return h.replace(/<img[^>]*>/g," ").replace(/<[^>]+>/g," ").replace(/&nbsp;/g," ").replace(/&amp;/g,"&").replace(/\s+/g," "); }
function qPages(){ return PAGES.filter(function(p){ return p.qids && p.qids.length; }); }
function pageScore(p){ var c = 0; p.qids.forEach(function(id){ if(state.ans[id] && state.ans[id].ok) c++; }); return c; }

/* ---------- table of contents ---------- */
var GROUPS = {text:"Chapter", home:"Chapter", case:"Study", questions:"Study", terms:"Study", about:"Back matter"};
function groupOf(p){ if(p.id === "references" || p.id === "about") return "Back matter"; if(p.id === "summary") return "Study"; return GROUPS[p.kind] || "Chapter"; }
function buildToc(cur){
  var toc = document.getElementById("toc"), html = "", last = null;
  PAGES.forEach(function(p){
    var g = groupOf(p);
    if(g !== last){ if(last) html += "</ul>"; html += "<h2>" + g + "</h2><ul>"; last = g; }
    var badge = "";
    if(p.qids && p.qids.length) badge = pageScore(p) + "/" + p.qids.length;
    else if(state.read[p.id]) badge = "✓";
    html += "<li><a href=\"#" + p.id + "\"" + (p.id === cur ? " aria-current=\"page\"" : "") + "><span>" + esc(p.title) + "</span><span class=\"badge\"" + (badge === "✓" ? " aria-label=\"read\"" : "") + ">" + badge + "</span></a></li>";
  });
  html += "</ul>"; toc.innerHTML = html;
}
function updateProgress(){
  var textPages = PAGES.filter(function(p){ return !(p.qids && p.qids.length); });
  var r = textPages.filter(function(p){ return state.read[p.id]; }).length;
  var tot = D.questions.length, ok = D.questions.filter(function(q){ return state.ans[q.id] && state.ans[q.id].ok; }).length;
  document.getElementById("progText").textContent = r + " of " + textPages.length + " pages read · " + ok + " of " + tot + " questions correct";
  document.getElementById("progBar").style.width = Math.round(100 * (r + ok) / (textPages.length + tot)) + "%";
}

/* ---------- question rendering ---------- */
function renderQ(q){
  var type = q.multi ? "checkbox" : "radio", L = "abcdef";
  var h = "<div class=\"qcard\" id=\"card-" + q.id + "\" data-q=\"" + q.id + "\"><div class=\"qmeta\"><span>Question " + q.n + "</span><span" + (q.tag === "RN" ? " class=\"rn\"" : "") + ">" + q.tag + "</span><span>" + q.level + "</span>" + (q.multi ? "<span>Select all that apply</span>" : "") + "</div>";
  h += "<fieldset><legend>" + q.stem + "</legend>";
  q.opts.forEach(function(o, i){
    var oid = q.id + "-" + L[i];
    h += "<label class=\"opt\" for=\"" + oid + "\"><input type=\"" + type + "\" name=\"" + q.id + "\" id=\"" + oid + "\" value=\"" + L[i] + "\"><span><b>" + L[i].toUpperCase() + ".</b> " + o + "</span></label>";
  });
  h += "</fieldset><div class=\"btn-row\"><button type=\"button\" class=\"btn primary check\">Check answer</button><button type=\"button\" class=\"btn reset\">Try again</button></div><div class=\"feedback\" hidden aria-live=\"polite\"></div></div>";
  return h;
}
function showResult(card, q, chosen){
  var ok = chosen.slice().sort().join() === q.ans.slice().sort().join();
  card.querySelectorAll(".opt").forEach(function(lab){
    var v = lab.querySelector("input").value; lab.classList.remove("correct","wrong");
    if(q.ans.indexOf(v) > -1) lab.classList.add("correct"); else if(chosen.indexOf(v) > -1) lab.classList.add("wrong");
    lab.querySelector("input").checked = chosen.indexOf(v) > -1;
  });
  var fb = card.querySelector(".feedback"); fb.hidden = false; fb.className = "feedback " + (ok ? "ok" : "bad");
  fb.innerHTML = "<p class=\"verdict\">" + (ok ? "Correct." : "Not quite. The correct answer" + (q.ans.length > 1 ? "s are " : " is ") + q.ans.map(function(a){ return a.toUpperCase(); }).join(", ") + ".") + "</p>" + q.rat;
}
function wireQuestions(root){
  root.querySelectorAll(".qcard").forEach(function(card){
    var q = QS[card.getAttribute("data-q")];
    if(state.ans[q.id]) showResult(card, q, state.ans[q.id].chosen);
    card.querySelector(".check").addEventListener("click", function(){
      var chosen = []; card.querySelectorAll("input:checked").forEach(function(i){ chosen.push(i.value); });
      var fb = card.querySelector(".feedback");
      if(!chosen.length){ fb.hidden = false; fb.className = "feedback"; fb.innerHTML = "<p>Choose an answer first.</p>"; return; }
      var ok = chosen.slice().sort().join() === q.ans.slice().sort().join();
      state.ans[q.id] = {chosen: chosen, ok: ok}; save(); showResult(card, q, chosen); buildToc(current); updateProgress();
    });
    card.querySelector(".reset").addEventListener("click", function(){
      delete state.ans[q.id]; save();
      card.querySelectorAll(".opt").forEach(function(l){ l.classList.remove("correct","wrong"); l.querySelector("input").checked = false; });
      var fb = card.querySelector(".feedback"); fb.hidden = true; fb.innerHTML = ""; buildToc(current); updateProgress();
    });
  });
}

/* ---------- terms flashcards ---------- */
function renderTerms(el){
  var mode = "all", idx = 0, flipped = false, listView = false;
  function deck(){ return mode === "all" ? TERMS : TERMS.filter(function(t){ return state.learning[t.t]; }); }
  function draw(){
    var d = deck();
    var h = "<p>Tap or press Enter on a card to see its definition. Mark terms you are still learning to study them on their own.</p>";
    h += "<div class=\"deck-controls\" role=\"group\" aria-label=\"Choose deck\"><button type=\"button\" class=\"btn small\" data-mode=\"all\" aria-pressed=\"" + (mode === "all") + "\">All (" + TERMS.length + ")</button><button type=\"button\" class=\"btn small\" data-mode=\"learning\" aria-pressed=\"" + (mode === "learning") + "\">Still learning (" + TERMS.filter(function(t){ return state.learning[t.t]; }).length + ")</button><button type=\"button\" class=\"btn small\" data-list=\"1\" aria-pressed=\"" + listView + "\">Show all terms as a list</button></div>";
    if(listView){
      h += "<dl class=\"termlist\">" + TERMS.map(function(t){ return "<dt>" + esc(t.t) + "</dt><dd>" + t.d + "</dd>"; }).join("") + "</dl>";
    } else if(!d.length){
      h += "<p>No terms are marked as still learning yet. Switch to All to add some.</p>";
    } else {
      if(idx >= d.length) idx = 0; var t = d[idx];
      h += "<div class=\"card-stage\"><button type=\"button\" class=\"flash\" aria-live=\"polite\" aria-label=\"" + (flipped ? "Definition of " + esc(t.t) : "Term: " + esc(t.t) + ". Activate to show definition.") + "\">" + (flipped ? "<span>" + t.d + "<span class=\"hint\">Activate to show the term</span></span>" : "<span><span class=\"term\">" + esc(t.t) + "</span><span class=\"hint\">Activate to show the definition</span></span>") + "</button></div>";
      h += "<p class=\"card-count\">Card " + (idx + 1) + " of " + d.length + "</p><div class=\"btn-row\"><button type=\"button\" class=\"btn\" data-nav=\"-1\">← Previous card</button><button type=\"button\" class=\"btn\" data-learn=\"1\">" + (state.learning[t.t] ? "Remove from Still learning" : "Mark as Still learning") + "</button><button type=\"button\" class=\"btn\" data-nav=\"1\">Next card →</button></div>";
    }
    el.innerHTML = h;
    el.querySelectorAll("[data-mode]").forEach(function(b){ b.addEventListener("click", function(){ mode = b.getAttribute("data-mode"); listView = false; idx = 0; flipped = false; draw(); }); });
    var lb = el.querySelector("[data-list]"); lb.addEventListener("click", function(){ listView = !listView; draw(); });
    var f = el.querySelector(".flash"); if(f) f.addEventListener("click", function(){ flipped = !flipped; draw(); el.querySelector(".flash").focus(); });
    el.querySelectorAll("[data-nav]").forEach(function(b){ b.addEventListener("click", function(){ var n = deck().length; idx = (idx + parseInt(b.getAttribute("data-nav"), 10) + n) % n; flipped = false; draw(); }); });
    var lr = el.querySelector("[data-learn]"); if(lr) lr.addEventListener("click", function(){ var t = deck()[idx]; if(state.learning[t.t]) delete state.learning[t.t]; else state.learning[t.t] = 1; save(); if(mode === "learning" && idx >= deck().length) idx = 0; draw(); });
  }
  draw();
}

/* ---------- page rendering ---------- */
var current = null, main = document.getElementById("main");
function homeHtml(){
  var list = PAGES.filter(function(p){ return p.kind === "text" || p.kind === "case" || p.kind === "questions" || p.kind === "terms"; })
    .map(function(p){ return "<li><a href=\"#" + p.id + "\">" + esc(p.title) + "</a></li>"; }).join("");
  return "<div class=\"cover\"><p class=\"kicker\">" + esc(META.book) + "</p><h1>Chapter " + esc(META.chapter) + ": " + esc(META.title) + "</h1><p class=\"byline\">" + esc(META.author) + "</p><p class=\"byline\">" + esc(META.org) + " · " + esc(META.licence) + " · " + esc(META.version) + "</p><div class=\"btn-row\"><a class=\"btn primary\" href=\"#outcomes\">Start reading →</a><a class=\"btn\" href=\"#terms\">Key terms</a><a class=\"btn\" href=\"#case-1\">Anchor case</a></div></div>"
    + "<p>This chapter introduces medical-surgical nursing in Canada: the health system it works within, the regulation that shapes it, the clinical reasoning and safety practices it relies on, and the normal physiology that the rest of the book builds on. Read the sections in order, then test yourself with the two cases and two practice sets.</p><h2>In this chapter</h2><ul class=\"inchap\">" + list + "</ul>";
}
function aboutHtml(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function render(id, anchor){
  var i = byId[id]; if(i === undefined){ i = 0; id = PAGES[0].id; }
  var p = PAGES[i]; current = id;
  var h = "<article class=\"page\">";
  if(p.kind !== "home") h += "<p class=\"kicker\">Chapter " + esc(META.chapter) + "</p><h1 tabindex=\"-1\">" + esc(p.title) + "</h1>";
  if(p.kind === "home") h += homeHtml();
  else if(p.kind === "about") h += aboutHtml();
  else if(p.kind === "terms") h += "<div id=\"terms-root\"></div>";
  else if(p.kind === "case" || p.kind === "questions"){
    var body = p.case || "", used = {};
    body = body.replace(/<div class="qslot" data-qids="([^"]+)"><\/div>/g, function(m, ids){ return ids.split(",").map(function(qid){ used[qid] = 1; return renderQ(QS[qid]); }).join(""); });
    h += "<div class=\"case-body\">" + (p.html || "") + body + "</div>";
    p.qids.forEach(function(qid){ if(!used[qid]) h += renderQ(QS[qid]); });
  } else h += p.html;
  h += "</article>";
  var prev = PAGES[i-1], next = PAGES[i+1];
  h += "<nav class=\"pager\" aria-label=\"Page navigation\">" + (prev ? "<a class=\"prev\" href=\"#" + prev.id + "\"><small>← Previous</small><b>" + esc(prev.title) + "</b></a>" : "<span></span>") + (next ? "<a class=\"next\" href=\"#" + next.id + "\"><small>Next →</small><b>" + esc(next.title) + "</b></a>" : "") + "</nav>";
  main.innerHTML = h;
  if(p.kind === "terms") renderTerms(document.getElementById("terms-root"));
  wireQuestions(main);
  if(!(p.qids && p.qids.length)){ state.read[id] = 1; save(); }
  buildToc(id); updateProgress(); highlight();
  document.title = p.title + " · Chapter " + META.chapter + " · " + META.book;
  if(anchor){ var el = document.getElementById(anchor); if(el){ el.scrollIntoView(); return; } }
  window.scrollTo(0,0); var h1 = main.querySelector("h1"); if(h1) h1.focus({preventScroll:true});
}
function route(){
  var hash = decodeURIComponent(location.hash.replace(/^#/, "")) || PAGES[0].id;
  if(byId[hash] !== undefined){ render(hash); }
  else {
    var found = null;
    for(var i = 0; i < PAGES.length; i++){ var p = PAGES[i]; if(((p.html || "") + (p.case || "")).indexOf("id=\"" + hash + "\"") > -1){ found = p.id; break; } }
    if(found) render(found, hash); else if(hash === "figure-credits") render("references", hash); else render(PAGES[0].id);
  }
  closeMenu();
}
window.addEventListener("hashchange", route);

/* ---------- search ---------- */
var qInput = document.getElementById("q"), results = document.getElementById("results"), activeQ = "";
var INDEX = PAGES.map(function(p){
  var extra = "";
  if(p.qids) extra = p.qids.map(function(id){ var q = QS[id]; return q.stem + " " + q.opts.join(" ") + " " + q.rat; }).join(" ");
  if(p.kind === "terms") extra = TERMS.map(function(t){ return t.t + " " + t.d; }).join(" ");
  return {id: p.id, title: p.title, text: stripTags((p.html || "") + " " + (p.case || "") + " " + extra)};
});
qInput.addEventListener("input", function(){
  var v = qInput.value.trim(); activeQ = v.length > 1 ? v : "";
  if(!activeQ){ results.innerHTML = ""; highlight(); return; }
  var lv = activeQ.toLowerCase(), out = [];
  INDEX.forEach(function(e){
    var at = e.text.toLowerCase().indexOf(lv);
    if(at > -1 || e.title.toLowerCase().indexOf(lv) > -1){
      var s = Math.max(0, at - 40), snip = at > -1 ? e.text.substr(s, 110) : "";
      var re = new RegExp("(" + activeQ.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig");
      out.push("<li><a class=\"btn small\" href=\"#" + e.id + "\">" + esc(e.title) + "</a>" + (snip ? "<span class=\"snip\">…" + esc(snip).replace(re, "<mark>$1</mark>") + "…</span>" : "") + "</li>");
    }
  });
  results.innerHTML = out.length ? out.join("") : "<li>No matches.</li>";
  highlight();
});
function highlight(){
  main.querySelectorAll("mark.hl").forEach(function(m){ var t = document.createTextNode(m.textContent); m.parentNode.replaceChild(t, m); });
  main.normalize();
  if(!activeQ) return;
  var re = new RegExp(activeQ.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "ig");
  var walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, {acceptNode:function(n){ return n.parentNode.closest("script,style,button,input,textarea") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; }});
  var nodes = []; while(walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(function(n){
    if(!re.test(n.nodeValue)) return; re.lastIndex = 0;
    var frag = document.createDocumentFragment(), last = 0, m;
    while((m = re.exec(n.nodeValue))){ frag.appendChild(document.createTextNode(n.nodeValue.slice(last, m.index))); var mk = document.createElement("mark"); mk.className = "hl"; mk.textContent = m[0]; frag.appendChild(mk); last = m.index + m[0].length; }
    frag.appendChild(document.createTextNode(n.nodeValue.slice(last))); n.parentNode.replaceChild(frag, n);
  });
}

document.getElementById("sideBook").textContent = META.book;
document.getElementById("sideChap").textContent = "Chapter " + META.chapter + ": " + META.title;
route();
})();

