
(function(){
"use strict";
var D = JSON.parse(document.getElementById("data").textContent);
var M = D.meta, P = D.pages, Q = {}, TERMS = D.terms || [];
D.questions.forEach(function(q){ Q[q.id] = q; });
var STORE = M.store, LETTERS = "abcdefgh";

/* ---------- storage (always safe) ---------- */
var mem = {read:{}, ans:{}, theme:"auto", learn:{}};
function load(){ try{ var s = localStorage.getItem(STORE); if(s){ var o = JSON.parse(s); for(var k in o){ mem[k] = o[k]; } } }catch(e){} }
function save(){ try{ localStorage.setItem(STORE, JSON.stringify(mem)); }catch(e){} }
load();

function $(id){ return document.getElementById(id); }
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]; }); }
function strip(h){ var d = document.createElement("div"); d.innerHTML = h; return d.textContent || ""; }

/* ---------- theme ---------- */
var root = document.documentElement;
function applyTheme(){
if(mem.theme === "light" || mem.theme === "dark"){ root.setAttribute("data-theme", mem.theme); }
else { root.removeAttribute("data-theme"); }
$("themeBtn").textContent = "Theme: " + ({auto:"Auto", light:"Light", dark:"Dark"})[mem.theme || "auto"];
}
$("themeBtn").addEventListener("click", function(){
var order = ["auto","light","dark"];
mem.theme = order[(order.indexOf(mem.theme || "auto") + 1) % 3];
save(); applyTheme();
});
applyTheme();

/* ---------- menu ---------- */
var side = $("side"), menuBtn = $("menuBtn");
function closeMenu(){ side.classList.remove("open"); menuBtn.setAttribute("aria-expanded","false"); }
menuBtn.addEventListener("click", function(){
var open = side.classList.toggle("open");
menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
if(open){ var a = side.querySelector("a"); if(a) a.focus(); }
});
document.addEventListener("keydown", function(e){ if(e.key === "Escape" && side.classList.contains("open")){ closeMenu(); menuBtn.focus(); } });

/* ---------- static text ---------- */
$("sideBook").textContent = M.book;
$("sideCh").textContent = "Chapter " + M.chapter + ": " + M.title;

/* ---------- scoring ---------- */
function isRight(q, picked){
if(!picked || !picked.length) return false;
var a = q.ans.slice().sort().join(","), b = picked.slice().sort().join(",");
return a === b;
}
function pageScore(p){
if(!p.qids) return null;
var c = 0, n = 0;
p.qids.forEach(function(id){ var r = mem.ans[id]; if(r && r.done){ n++; if(r.ok) c++; } });
return {c:c, n:n, t:p.qids.length};
}
function updateMeter(){
var total = P.length, read = 0;
P.forEach(function(p){ if(mem.read[p.id]) read++; });
var qt = D.questions.length, qc = 0;
D.questions.forEach(function(q){ var r = mem.ans[q.id]; if(r && r.ok) qc++; });
var pct = Math.round(read / total * 100);
$("bar").style.width = pct + "%";
$("barWrap").setAttribute("aria-valuenow", pct);
$("meterText").textContent = read + " of " + total + " pages read · " + qc + " of " + qt + " questions correct";
}

/* ---------- TOC ---------- */
function groupOf(p){
if(p.kind === "terms" || p.kind === "case" || p.kind === "questions") return "Study";
if(p.id === "references" || p.kind === "about") return "Back matter";
return "Chapter";
}
function buildToc(cur){
var groups = {"Chapter":[], "Study":[], "Back matter":[]};
P.forEach(function(p){ groups[groupOf(p)].push(p); });
var h = "";
["Chapter","Study","Back matter"].forEach(function(g){
h += "<h2>" + g + "</h2><ul>";
groups[g].forEach(function(p){
var st = "", s = pageScore(p);
if(s && s.n){ st = s.c + "/" + s.t; }
else if(mem.read[p.id]){ st = "✓<span class=\"sr-only\"> read</span>"; }
h += "<li><a href=\"#" + p.id + "\"" + (p.id === cur ? " aria-current=\"page\"" : "") + "><span>" + esc(p.title) + "</span><span class=\"st\">" + st + "</span></a></li>";
});
h += "</ul>";
});
$("toc").innerHTML = h;
}

/* ---------- renderers ---------- */
function renderHome(){
var h = "<div class=\"hero\"><p class=\"kick\">" + esc(M.book) + "</p><h1>Chapter " + esc(M.chapter) + ": " + esc(M.title) + "</h1><p class=\"by\">" + esc(M.author) + " · " + esc(M.version) + "</p>";
h += "<p>This chapter explains why acute illness behaves differently in older adults: how aging narrows physiological reserve, and how that narrowing leads to atypical presentation, adverse drug events, delirium, falls and fractures, functional decline, pressure injuries, aspiration and dehydration. It also shows where nursing care can interrupt the cascade to dependency. Read the sections in order, then test yourself with the two unfolding cases and practice sets.</p>";
h += "<p><a class=\"btn\" href=\"#" + P[1].id + "\">Start reading</a></p></div>";
h += "<div class=\"cards\">";
P.slice(1).forEach(function(p){
var sub = p.kind === "case" ? "Unfolding case · " + p.qids.length + " questions" : p.kind === "questions" ? "Practice · " + p.qids.length + " questions" : p.kind === "terms" ? TERMS.length + " flashcards" : groupOf(p);
h += "<a class=\"card\" href=\"#" + p.id + "\"><strong>" + esc(p.title) + "</strong><span>" + sub + "</span></a>";
});
h += "</div>";
return h;
}
function renderAbout(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function qHtml(q){
var r = mem.ans[q.id] || {}, picked = r.picked || [], type = q.multi ? "checkbox" : "radio";
var h = "<div class=\"q\" id=\"" + q.id + "\"><div class=\"meta\"><span>Question " + q.n + "</span><span class=\"tag" + (q.tag === "RN" ? " rn" : "") + "\">" + esc(q.tag) + "</span>" + (q.multi ? "<span>Select all that apply</span>" : "") + "</div>";
h += "<fieldset><legend>" + q.stem + "</legend>";
q.opts.forEach(function(o, i){
var L = LETTERS[i], ck = picked.indexOf(L) > -1, cls = "";
if(r.done){ if(q.ans.indexOf(L) > -1) cls = " right"; else if(ck) cls = " wrong"; }
h += "<label class=\"opt" + cls + "\"><input type=\"" + type + "\" name=\"" + q.id + "\" value=\"" + L + "\"" + (ck ? " checked" : "") + (r.done ? " disabled" : "") + "><span><strong>" + L.toUpperCase() + ".</strong> " + o + "</span></label>";
});
h += "</fieldset><div class=\"qactions\"><button type=\"button\" class=\"btn\" data-check=\"" + q.id + "\"" + (r.done ? " disabled" : "") + ">Check answer</button><button type=\"button\" class=\"btn ghost\" data-reset=\"" + q.id + "\">Try again</button></div>";
h += "<div class=\"fb-wrap\" aria-live=\"polite\">";
if(r.done){
h += "<div class=\"fb " + (r.ok ? "ok" : "no") + "\"><p class=\"verdict\">" + (r.ok ? "Correct." : "Not quite. Correct answer: " + q.ans.map(function(a){ return a.toUpperCase(); }).join(", ") + ".") + "</p><p>" + q.rat + "</p></div>";
}
h += "</div></div>";
return h;
}
function renderQuestions(p){
var h = "<h2>" + esc(p.title) + "</h2>";
if(p.kind === "case" && p.case){ h += "<div class=\"case\"><h3 style=\"margin-top:0\">Case information</h3>" + p.case + "</div>"; }
else { h += "<p>Answer each question, then check it to see the rationale. Questions tagged <span class=\"tag\">Core</span> are for all students; <span class=\"tag rn\">RN</span> questions reach RN-level complexity.</p>"; }
var s = pageScore(p);
h += "<p class=\"score\" id=\"pscore\">Score: " + s.c + " of " + s.t + " correct" + (s.n < s.t ? " (" + (s.t - s.n) + " not yet answered)" : "") + "</p>";
p.qids.forEach(function(id){ if(Q[id]) h += qHtml(Q[id]); });
h += "<p><button type=\"button\" class=\"btn ghost\" id=\"resetAll\">Reset all questions on this page</button></p>";
return h;
}
var deck = {i:0, mode:"all", flipped:false};
function deckList(){ return deck.mode === "learn" ? TERMS.filter(function(t){ return mem.learn[t.t]; }) : TERMS; }
function renderTerms(){
var h = "<h2>Key Terms</h2><p>Use the flashcards to review the " + TERMS.length + " key terms. Select a card to flip it. Mark terms you are still learning to build a focused deck.</p>";
h += "<div class=\"deck-controls\" role=\"group\" aria-label=\"Deck\"><button type=\"button\" class=\"btn ghost\" data-mode=\"all\" aria-pressed=\"" + (deck.mode === "all") + "\">All</button><button type=\"button\" class=\"btn ghost\" data-mode=\"learn\" aria-pressed=\"" + (deck.mode === "learn") + "\">Still learning</button></div>";
h += "<div id=\"deck\"></div>";
h += "<h3>All terms</h3><dl class=\"allterms\">";
TERMS.slice().sort(function(a,b){ return a.t.toLowerCase().localeCompare(b.t.toLowerCase()); }).forEach(function(t){ h += "<dt>" + esc(t.t) + "</dt><dd>" + esc(t.d) + "</dd>"; });
return h + "</dl>";
}
function drawDeck(){
var el = $("deck"); if(!el) return;
var L = deckList();
if(!L.length){ el.innerHTML = "<p>No terms marked as still learning yet. Switch to <strong>All</strong> and mark the terms you want to practise.</p>"; return; }
if(deck.i >= L.length) deck.i = 0;
var t = L[deck.i], learning = !!mem.learn[t.t];
el.innerHTML = "<button type=\"button\" class=\"flash\" id=\"flashCard\" aria-live=\"polite\" aria-label=\"" + esc(deck.flipped ? "Definition of " + t.t + ": " + t.d : "Term: " + t.t + ". Select to show definition.") + "\">" +
(deck.flipped ? "<span class=\"def\">" + esc(t.d) + "</span><span class=\"hint\">" + esc(t.t) + "</span>" : "<span class=\"term\">" + esc(t.t) + "</span><span class=\"hint\">Select to flip</span>") + "</button>" +
"<div class=\"deck-nav\"><button type=\"button\" class=\"btn ghost\" id=\"prevCard\">← Previous</button><span>" + (deck.i + 1) + " / " + L.length + "</span><button type=\"button\" class=\"btn ghost\" id=\"learnCard\" aria-pressed=\"" + learning + "\">" + (learning ? "Marked: still learning" : "Mark: still learning") + "</button><button type=\"button\" class=\"btn ghost\" id=\"nextCard\">Next →</button></div>";
$("flashCard").onclick = function(){ deck.flipped = !deck.flipped; drawDeck(); $("flashCard").focus(); };
$("prevCard").onclick = function(){ deck.i = (deck.i - 1 + L.length) % L.length; deck.flipped = false; drawDeck(); };
$("nextCard").onclick = function(){ deck.i = (deck.i + 1) % L.length; deck.flipped = false; drawDeck(); };
$("learnCard").onclick = function(){ if(mem.learn[t.t]) delete mem.learn[t.t]; else mem.learn[t.t] = 1; save(); drawDeck(); $("learnCard") && $("learnCard").focus(); };
}

/* ---------- search ---------- */
var INDEX = P.map(function(p){
var txt = strip(p.html || "") + " " + strip(p.case || "");
if(p.qids) p.qids.forEach(function(id){ var q = Q[id]; if(q) txt += " " + strip(q.stem) + " " + q.opts.map(strip).join(" ") + " " + strip(q.rat); });
if(p.kind === "terms") TERMS.forEach(function(t){ txt += " " + t.t + " " + t.d; });
return {id:p.id, title:p.title, text:txt.replace(/\s+/g," ")};
});
var hl = "";
$("q").addEventListener("input", function(){
var term = this.value.trim(), out = $("results");
hl = term.length > 1 ? term : "";
if(term.length < 2){ out.innerHTML = ""; return; }
var low = term.toLowerCase(), h = "", count = 0;
INDEX.forEach(function(e){
var i = e.text.toLowerCase().indexOf(low);
if(i < 0 && e.title.toLowerCase().indexOf(low) < 0) return;
count++;
var a = Math.max(0, i - 40), snip = i < 0 ? "" : (a ? "…" : "") + e.text.substr(a, 110) + "…";
var re = new RegExp("(" + term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&") + ")","ig");
h += "<li><a href=\"#" + e.id + "\"><span class=\"rt\">" + esc(e.title) + "</span><span class=\"snip\">" + esc(snip).replace(re,"<mark>$1</mark>") + "</span></a></li>";
});
out.innerHTML = count ? h : "<li><span class=\"snip\">No matches.</span></li>";
});
function highlight(el, term){
if(!term) return null;
var re = new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"), "ig"), first = null;
var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, {acceptNode:function(n){ return n.parentNode.closest("button,script,style,mark") ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; }});
var nodes = [], n; while((n = walker.nextNode())) nodes.push(n);
nodes.forEach(function(node){
var s = node.nodeValue; re.lastIndex = 0; if(!re.test(s)) return; re.lastIndex = 0;
var frag = document.createDocumentFragment(), last = 0, m;
while((m = re.exec(s))){ frag.appendChild(document.createTextNode(s.slice(last, m.index))); var mk = document.createElement("mark"); mk.textContent = m[0]; frag.appendChild(mk); if(!first) first = mk; last = m.index + m[0].length; }
frag.appendChild(document.createTextNode(s.slice(last)));
node.parentNode.replaceChild(frag, node);
});
return first;
}

/* ---------- router ---------- */
var pageIds = P.map(function(p){ return p.id; });
function findPage(hash){
var id = decodeURIComponent((hash || "").replace(/^#/,""));
if(pageIds.indexOf(id) > -1) return {p:P[pageIds.indexOf(id)], anchor:null};
for(var i = 0; i < P.length; i++){ var p = P[i]; if((p.html && p.html.indexOf("id=\"" + id + "\"") > -1) || (p.qids && p.qids.indexOf(id) > -1)) return {p:p, anchor:id}; }
return {p:P[0], anchor:null};
}
function render(){
var f = findPage(location.hash), p = f.p, el = $("page"), h;
if(p.kind === "home") h = renderHome();
else if(p.kind === "about") h = renderAbout();
else if(p.kind === "terms") h = renderTerms();
else if(p.kind === "case" || p.kind === "questions") h = renderQuestions(p);
else h = p.html;
el.innerHTML = h;
document.title = p.title + " · Chapter " + M.chapter + ": " + M.title + " · " + M.book;
if(p.kind === "terms") drawDeck();
mem.read[p.id] = 1; save();
var i = pageIds.indexOf(p.id), prev = P[i - 1], next = P[i + 1];
$("pager").innerHTML = (prev ? "<a href=\"#" + prev.id + "\" rel=\"prev\"><span class=\"dir\">Previous</span>" + esc(prev.title) + "</a>" : "<span></span>") + (next ? "<a href=\"#" + next.id + "\" rel=\"next\" style=\"text-align:right\"><span class=\"dir\">Next</span>" + esc(next.title) + "</a>" : "<span></span>");
buildToc(p.id); updateMeter(); closeMenu();
var target = null;
if(hl){ target = highlight(el, hl); }
if(f.anchor){ target = document.getElementById(f.anchor) || target; }
if(target){ target.scrollIntoView({block:"center"}); }
else { window.scrollTo(0,0); }
var hd = el.querySelector("h1,h2"); if(hd){ hd.setAttribute("tabindex","-1"); hd.focus({preventScroll:!!target}); }
}
window.addEventListener("hashchange", render);

/* ---------- question + deck events ---------- */
$("page").addEventListener("click", function(e){
var b = e.target.closest("button"); if(!b) return;
var id;
if((id = b.getAttribute("data-check"))){
var q = Q[id], picked = [].slice.call(document.querySelectorAll("input[name=\"" + id + "\"]:checked")).map(function(x){ return x.value; });
if(!picked.length){ var fw = $(id).querySelector(".fb-wrap"); fw.innerHTML = "<div class=\"fb\"><p class=\"verdict\">Choose an answer first.</p></div>"; return; }
mem.ans[id] = {picked:picked, done:true, ok:isRight(q, picked)}; save(); rerenderQ(id);
} else if((id = b.getAttribute("data-reset"))){
delete mem.ans[id]; save(); rerenderQ(id);
} else if(b.id === "resetAll"){
var p = findPage(location.hash).p; (p.qids || []).forEach(function(x){ delete mem.ans[x]; }); save(); render();
} else if(b.getAttribute("data-mode")){
deck.mode = b.getAttribute("data-mode"); deck.i = 0; deck.flipped = false;
[].forEach.call(document.querySelectorAll("[data-mode]"), function(x){ x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
drawDeck();
}
});
function rerenderQ(id){
var old = $(id), tmp = document.createElement("div"); tmp.innerHTML = qHtml(Q[id]);
old.parentNode.replaceChild(tmp.firstChild, old);
var p = findPage(location.hash).p, s = pageScore(p), ps = $("pscore");
if(ps) ps.textContent = "Score: " + s.c + " of " + s.t + " correct" + (s.n < s.t ? " (" + (s.t - s.n) + " not yet answered)" : "");
var fb = $(id).querySelector(".fb"); var btn = $(id).querySelector(mem.ans[id] ? "[data-reset]" : "input");
if(btn) btn.focus();
buildToc(p.id); updateMeter();
}

render();
})();
