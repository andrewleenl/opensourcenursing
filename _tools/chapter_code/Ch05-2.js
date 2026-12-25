
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta,P=D.pages,QS={};D.questions.forEach(function(q){QS[q.id]=q;});
var GROUP={home:"Chapter",text:"Chapter",terms:"Study",case:"Study",questions:"Study",about:"Back matter"};
function grp(p){if(p.id==="references")return "Back matter";if(p.id==="summary")return "Study";return GROUP[p.kind]||"Chapter";}
var LETTERS="abcdefghij";
/* ---------- storage (always guarded) ---------- */
var S={read:{},ans:{},learn:{},theme:"auto"};
function load(){try{var raw=localStorage.getItem(M.store);if(raw){var o=JSON.parse(raw);for(var k in S){if(o[k]!==undefined)S[k]=o[k];}}}catch(e){}}
function save(){try{localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}
load();
/* ---------- theme ---------- */
var themeBtn=document.getElementById("themeBtn");
function applyTheme(){var r=document.documentElement;if(S.theme==="auto")r.removeAttribute("data-theme");else r.setAttribute("data-theme",S.theme);themeBtn.textContent="Theme: "+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);}
themeBtn.addEventListener("click",function(){S.theme=S.theme==="auto"?"light":S.theme==="light"?"dark":"auto";save();applyTheme();});
applyTheme();
/* ---------- header / side ---------- */
var chLabel="Chapter "+M.chapter+": "+M.title;
document.getElementById("hdrBook").textContent=M.book;
document.getElementById("sideBook").textContent=M.book;
document.getElementById("sideCh").textContent=chLabel;
var side=document.getElementById("side"),menuBtn=document.getElementById("menuBtn");
function setHdr(){var h=document.querySelector(".osn-header").offsetHeight;document.documentElement.style.setProperty("--hdr",h+"px");}
setHdr();window.addEventListener("resize",setHdr);
menuBtn.addEventListener("click",function(){var o=side.classList.toggle("open");menuBtn.setAttribute("aria-expanded",o?"true":"false");if(o){var a=side.querySelector("a");if(a)a.focus();}});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&side.classList.contains("open")){side.classList.remove("open");menuBtn.setAttribute("aria-expanded","false");menuBtn.focus();}});
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function isReadable(p){return p.kind!=="case"&&p.kind!=="questions";}
function qPages(){return P.filter(function(p){return p.qids&&p.qids.length;});}
function pageScore(p){var c=0,n=p.qids.length,a=0;p.qids.forEach(function(id){var r=S.ans[id];if(r){a++;if(r.ok)c++;}});return{c:c,n:n,a:a};}
function progress(){
var rp=P.filter(isReadable),r=rp.filter(function(p){return S.read[p.id];}).length;
var c=0;D.questions.forEach(function(q){if(S.ans[q.id]&&S.ans[q.id].ok)c++;});
document.getElementById("progressText").textContent=r+" of "+rp.length+" pages read · "+c+" of "+D.questions.length+" questions correct";
document.getElementById("meterBar").style.width=Math.round(100*(r+c)/(rp.length+D.questions.length))+"%";
}
function buildToc(cur){
var groups={},order=["Chapter","Study","Back matter"];
P.forEach(function(p){var g=grp(p);(groups[g]=groups[g]||[]).push(p);});
var h="";order.forEach(function(g){if(!groups[g])return;h+='<h2 id="toc-'+g.replace(/\s/g,"")+'">'+g+'</h2><ul aria-labelledby="toc-'+g.replace(/\s/g,"")+'">';
groups[g].forEach(function(p){var b="";
if(p.qids&&p.qids.length){var s=pageScore(p);b='<span class="badge'+(s.a===s.n?" done":"")+'">'+s.c+"/"+s.n+'</span>';}
else if(S.read[p.id]){b='<span class="badge done" aria-label="read">✓</span>';}
h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':"")+'><span>'+esc(p.title)+"</span>"+b+"</a></li>";});
h+="</ul>";});
document.getElementById("toc").innerHTML=h;progress();
}
/* ---------- renderers ---------- */
var pageEl=document.getElementById("page");
function pager(i){
var prev=P[i-1],next=P[i+1],h='<nav class="pager" aria-label="Page navigation">';
h+=prev?'<a href="#'+prev.id+'" rel="prev"><small>Previous</small>'+esc(prev.title)+"</a>":"<span></span>";
h+=next?'<a href="#'+next.id+'" rel="next"><small>Next</small>'+esc(next.title)+"</a>":"<span></span>";
return h+"</nav>";
}
function renderHome(){
var h='<p class="kicker">'+esc(M.book)+'</p><h1>Chapter '+esc(M.chapter)+": "+esc(M.title)+'</h1>';
h+='<div class="hero"><p><strong>Author:</strong> '+esc(M.author)+'</p><p><strong>Organization:</strong> '+esc(M.org)+'</p><p><strong>Licence:</strong> '+esc(M.licence)+' · <strong>Version:</strong> '+esc(M.version)+'</p>';
h+='<p style="margin-top:.9rem"><a class="btn primary" href="#'+P[1].id+'">Start reading</a></p></div>';
h+="<h3>How to use this chapter</h3><p>Read the sections in order: each one builds on the normal physiology in the Introduction. Coloured boxes mark special features. <strong>Going Deeper</strong> boxes are required for RN students and optional for practical nursing students. Practice questions are tagged <strong>Core</strong> (all students) or <strong>RN</strong> (RN-level complexity). Your reading progress and answers are saved in this browser only.</p>";
h+='<h3>In this chapter</h3><ul class="grid-list">';P.slice(1).forEach(function(p){h+='<li><a href="#'+p.id+'">'+esc(p.title)+"</a></li>";});h+="</ul>";
return h;
}
function renderAbout(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function renderTerms(){
var T=D.terms.slice().sort(function(a,b){return a.t.localeCompare(b.t);});
var h="<h1>Key Terms</h1><p>Use the flashcards to review the bolded terms from this chapter. Select a card (or press Enter) to flip it. Mark terms as <em>Still learning</em> to practise them on their own.</p>";
h+='<div class="deck-controls"><span id="deckLbl">Show:</span><div class="seg" role="group" aria-labelledby="deckLbl"><button type="button" data-f="all" aria-pressed="true">All</button><button type="button" data-f="learn" aria-pressed="false">Still learning</button></div></div>';
h+='<div id="deck"></div><div class="allterms"><h3>Glossary</h3><dl>';
T.forEach(function(t){h+="<dt>"+esc(t.t)+"</dt><dd>"+esc(t.d)+"</dd>";});h+="</dl></div>";
pageEl.insertAdjacentHTML("beforeend",h);
var filter="all",idx=0,flipped=false,deck=document.getElementById("deck");
function list(){return filter==="all"?T:T.filter(function(t){return S.learn[t.t];});}
function draw(){var L=list();if(!L.length){deck.innerHTML="<p class=\"locked\">No terms marked as still learning yet.</p>";return;}
if(idx>=L.length)idx=0;var t=L[idx];
deck.innerHTML='<button type="button" class="flash" id="card" aria-live="polite" aria-label="'+(flipped?"Definition":"Term")+', card '+(idx+1)+" of "+L.length+'">'+(flipped?'<span class="def">'+esc(t.d)+'</span>':'<span class="term">'+esc(t.t)+'</span>')+'<span class="hint">'+(flipped?"Select to show term":"Select to show definition")+" · "+(idx+1)+" / "+L.length+"</span></button>"+
'<div class="deck-nav"><button type="button" class="btn" id="prevC">← Previous</button><span><button type="button" class="btn" id="gotC">Got it</button> <button type="button" class="btn" id="learnC" aria-pressed="'+(S.learn[t.t]?"true":"false")+'">'+(S.learn[t.t]?"✓ Still learning":"Still learning")+'</button></span><button type="button" class="btn" id="nextC">Next →</button></div>';
document.getElementById("card").onclick=function(){flipped=!flipped;draw();document.getElementById("card").focus();};
document.getElementById("prevC").onclick=function(){idx=(idx-1+L.length)%L.length;flipped=false;draw();};
document.getElementById("nextC").onclick=function(){idx=(idx+1)%L.length;flipped=false;draw();};
document.getElementById("gotC").onclick=function(){delete S.learn[t.t];save();if(filter==="all")idx=(idx+1)%L.length;flipped=false;draw();};
document.getElementById("learnC").onclick=function(){if(S.learn[t.t])delete S.learn[t.t];else S.learn[t.t]=1;save();draw();};
}
pageEl.querySelectorAll(".seg button").forEach(function(b){b.onclick=function(){filter=b.getAttribute("data-f");idx=0;flipped=false;pageEl.querySelectorAll(".seg button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});draw();};});
draw();
}
function renderQuestions(p){
var h="<h1>"+esc(p.title)+"</h1>";
if(p.kind==="case")h+='<p>This case unfolds across the questions below. New information appears in each question stem, so answer them in order.</p>';
else h+="<p>Answer each question, then select <em>Check answer</em> to see the rationale. Questions marked <em>Select all that apply</em> have more than one correct answer.</p>";
if(p.case)h+='<section class="case" aria-label="Case scenario">'+p.case+"</section>";
h+='<p class="scoreline" id="scoreline" aria-live="polite"></p><div id="qlist"></div>';
h+='<p><button type="button" class="btn" id="resetQ">Reset answers on this page</button></p>';
pageEl.insertAdjacentHTML("beforeend",h);
var ql=document.getElementById("qlist");
function score(){var s=pageScore(p);document.getElementById("scoreline").textContent="Score: "+s.c+" of "+s.n+" correct ("+s.a+" answered)";buildToc(p.id);}
function card(q,i){
var r=S.ans[q.id],multi=q.multi,typ=multi?"checkbox":"radio";
var h='<article class="qcard" id="card-'+q.id+'" aria-labelledby="h-'+q.id+'"><div class="qhead"><span class="qnum" id="h-'+q.id+'">Question '+q.n+'</span><span class="tag'+(q.tag==="RN"?" rn":"")+'">'+esc(q.tag)+"</span>"+(multi?'<span class="tag sata">Select all that apply</span>':"")+"</div>";
h+='<div class="qstem" id="s-'+q.id+'">'+q.stem+'</div><fieldset aria-describedby="s-'+q.id+'"><legend>Question '+q.n+" options</legend>";
q.opts.forEach(function(o,j){var L=LETTERS[j],chk=r&&r.sel.indexOf(L)>-1,cls="";
if(r){var isAns=q.ans.indexOf(L)>-1;if(isAns)cls=" correct";else if(chk)cls=" wrong";}
h+='<label class="opt'+cls+'"><input type="'+typ+'" name="'+q.id+'" value="'+L+'"'+(chk?" checked":"")+(r?" disabled":"")+'><span class="letter">'+L.toUpperCase()+'.</span><span>'+o+"</span></label>";});
h+='</fieldset><div class="qactions">'+(r?'<button type="button" class="btn" data-retry="'+q.id+'">Try again</button>':'<button type="button" class="btn primary" data-check="'+q.id+'">Check answer</button>')+"</div>";
if(r){h+='<div class="feedback '+(r.ok?"ok":"no")+'" role="status"><p class="verdict">'+(r.ok?"Correct.":"Not quite. The correct answer"+(q.ans.length>1?"s are ":" is ")+q.ans.map(function(x){return x.toUpperCase();}).join(", ")+".")+"</p>"+q.rat+"</div>";}
return h+"</article>";
}
function draw(focusId){
var h="",blocked=false;
p.qids.forEach(function(id,i){var q=QS[id];if(!q)return;
if(blocked){return;}
h+=card(q,i);
if(p.kind==="case"&&!S.ans[id]&&i<p.qids.length-1){blocked=true;h+='<p class="locked">Answer Question '+q.n+" to reveal the next part of the case.</p>";}
});
ql.innerHTML=h;score();
ql.querySelectorAll("[data-check]").forEach(function(b){b.onclick=function(){var id=b.getAttribute("data-check"),q=QS[id];
var sel=[].slice.call(ql.querySelectorAll('input[name="'+id+'"]:checked')).map(function(x){return x.value;});
if(!sel.length){b.textContent="Select an answer first";setTimeout(function(){b.textContent="Check answer";},1600);return;}
var ok=sel.length===q.ans.length&&sel.every(function(x){return q.ans.indexOf(x)>-1;});
S.ans[id]={sel:sel,ok:ok};save();draw(id);};});
ql.querySelectorAll("[data-retry]").forEach(function(b){b.onclick=function(){var id=b.getAttribute("data-retry");delete S.ans[id];save();draw(id);};});
if(focusId){var c=document.getElementById("card-"+focusId);if(c){var f=c.querySelector(".feedback")||c.querySelector("input");if(f){f.setAttribute("tabindex","-1");f.focus();}}}
}
document.getElementById("resetQ").onclick=function(){p.qids.forEach(function(id){delete S.ans[id];});save();draw();};
draw();
}
/* ---------- search ---------- */
function sp(h){return String(h||"").replace(/</g," <");}
var PLAIN={};P.forEach(function(p){var t=document.createElement("div");t.innerHTML=sp(p.html)+sp(p.case);var txt=t.textContent;
if(p.qids)p.qids.forEach(function(id){var q=QS[id];if(q){var d=document.createElement("div");d.innerHTML=sp(q.stem+" "+q.opts.join(" ")+" "+q.rat);txt+=" "+d.textContent;}});
if(p.kind==="terms")D.terms.forEach(function(x){txt+=" "+x.t+" "+x.d;});
PLAIN[p.id]=txt.replace(/\s+/g," ");});
var qEl=document.getElementById("q"),qTerm="";
function rx(t){return new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi");}
/* Results are listed under the search box, so the reader keeps their page and an open phone menu cannot cover them. */
function renderSearch(t){
var box=document.getElementById("results"),h="",n=0;
if(t.length>1)P.forEach(function(p){var s=PLAIN[p.id],i=s.toLowerCase().indexOf(t.toLowerCase());if(i<0)return;n++;
var sn=s.slice(Math.max(0,i-40),i+t.length+60);
h+='<li><a href="#'+p.id+'"><strong>'+esc(p.title)+"</strong>…"+esc(sn).replace(rx(esc(t)),function(m){return"<mark>"+m+"</mark>";})+"…</a></li>";});
box.innerHTML=h;document.getElementById("hitCount").textContent=t.length<2?"":n?n+(n===1?" page":" pages")+" found":"No matches. Try a shorter or different term.";
}
document.getElementById("results").addEventListener("click",function(e){var a=e.target.closest("a");if(!a)return;e.preventDefault();
qTerm=qEl.value.trim();var h=a.getAttribute("href");if(location.hash===h){route();qTerm="";}else location.hash=h;});
function highlight(root,t){if(!t||t.length<2)return;var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),nodes=[],n;
while((n=w.nextNode())){if(n.parentNode&&!/^(SCRIPT|STYLE|MARK|BUTTON)$/.test(n.parentNode.nodeName)&&n.nodeValue.toLowerCase().indexOf(t.toLowerCase())>-1)nodes.push(n);}
nodes.forEach(function(node){var f=document.createDocumentFragment(),parts=node.nodeValue.split(new RegExp("("+t.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")","gi"));
parts.forEach(function(s){if(s.toLowerCase()===t.toLowerCase()){var m=document.createElement("mark");m.textContent=s;f.appendChild(m);}else if(s)f.appendChild(document.createTextNode(s));});
node.parentNode.replaceChild(f,node);});
var first=root.querySelector("mark");if(first)first.scrollIntoView({block:"center"});}
var st;qEl.addEventListener("input",function(){clearTimeout(st);st=setTimeout(function(){renderSearch(qEl.value.trim());},200);});
/* ---------- router ---------- */
var endObs=null;
function route(){
var id=(location.hash||"#home").slice(1),i=-1;
for(var k=0;k<P.length;k++){if(P[k].id===id){i=k;break;}}
if(i<0)i=0;var p=P[i];
if(endObs){endObs.disconnect();endObs=null;}
pageEl.innerHTML="";
if(p.kind==="home")pageEl.innerHTML=renderHome();
else if(p.kind==="about")pageEl.innerHTML=renderAbout();
else if(p.kind==="terms")renderTerms();
else if(p.kind==="case"||p.kind==="questions")renderQuestions(p);
else{var kick=/^s\d/.test(p.id)?"Chapter "+M.chapter:"Chapter "+M.chapter+" · "+grp(p);pageEl.innerHTML='<p class="kicker">'+esc(kick)+"</p><h1>"+esc(p.title)+"</h1>"+p.html;}
pageEl.insertAdjacentHTML("beforeend",pager(i));
/* label boxes for screen readers and visual kicker */
pageEl.querySelectorAll("aside.box h4").forEach(function(h){var a=h.parentNode.getAttribute("aria-label");if(a)h.setAttribute("data-label",a);});
document.title=p.title+" · Chapter "+M.chapter+" · "+M.book;
if(isReadable(p)){var sent=document.createElement("div");sent.style.height="1px";pageEl.appendChild(sent);
if("IntersectionObserver" in window){endObs=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!S.read[p.id]){S.read[p.id]=1;save();buildToc(p.id);}});});endObs.observe(sent);}
else{S.read[p.id]=1;save();}}
buildToc(p.id);
if(qTerm&&qTerm.length>=2)highlight(pageEl,qTerm);else window.scrollTo(0,0);
if(side.classList.contains("open")){side.classList.remove("open");menuBtn.setAttribute("aria-expanded","false");}
var mainEl=document.getElementById("main");if(document.activeElement&&document.activeElement!==qEl)mainEl.focus({preventScroll:!!qTerm});
}
window.addEventListener("hashchange",function(){route();qTerm="";});
route();
})();
