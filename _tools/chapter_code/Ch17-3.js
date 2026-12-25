
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta,P=D.pages,QS={},TERMS=D.terms;
D.questions.forEach(function(q){QS[q.id]=q;});
var KEY=M.store;
var S={read:{},ans:{},still:{},theme:"auto"};
try{var raw=localStorage.getItem(KEY);if(raw){var o=JSON.parse(raw);for(var k in o)S[k]=o[k];}}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
var $=function(id){return document.getElementById(id);};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function strip(h){var d=document.createElement("div");d.innerHTML=h;return d.textContent||"";}
var GROUPS=[["Chapter",["home","text"]],["Study",["terms","case","questions"]],["Back matter",["back"]]];
function group(p){if(p.id==="references"||p.id==="about")return"Back matter";if(p.kind==="terms"||p.kind==="case"||p.kind==="questions")return"Study";return"Chapter";}
/* Theme */
function applyTheme(){var r=document.documentElement;if(S.theme==="auto")r.removeAttribute("data-theme");else r.setAttribute("data-theme",S.theme);$("themeBtn").textContent="Theme: "+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);}
$("themeBtn").addEventListener("click",function(){S.theme=S.theme==="auto"?"light":S.theme==="light"?"dark":"auto";applyTheme();save();});
applyTheme();
/* Menu */
$("menuBtn").addEventListener("click",function(){var s=$("side"),o=!s.classList.contains("open");s.classList.toggle("open",o);this.setAttribute("aria-expanded",String(o));if(o)$("q").focus();});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&$("side").classList.contains("open")){$("side").classList.remove("open");$("menuBtn").setAttribute("aria-expanded","false");$("menuBtn").focus();}});
/* Progress */
var readable=P.filter(function(p){return p.kind!=="home";});
function qScore(p){var c=0;(p.qids||[]).forEach(function(id){if(S.ans[id]&&S.ans[id].ok)c++;});return c;}
function progress(){var r=readable.filter(function(p){return S.read[p.id];}).length;var tq=D.questions.length,cq=D.questions.filter(function(q){return S.ans[q.id]&&S.ans[q.id].ok;}).length;
$("progressText").textContent=r+" of "+readable.length+" pages read · "+cq+" of "+tq+" questions correct";$("meterBar").style.width=Math.round(100*r/readable.length)+"%";}
/* TOC */
function buildToc(cur){var h="",g=null;P.forEach(function(p){var gg=group(p);if(gg!==g){if(g!==null)h+="</ul>";h+="<h2>"+gg+"</h2><ul>";g=gg;}
var badge="";if(p.qids&&p.qids.length)badge=qScore(p)+"/"+p.qids.length;else if(S.read[p.id])badge="✓";
h+="<li><a href=\"#"+p.id+"\""+(p.id===cur?" aria-current=\"page\"":"")+"><span>"+esc(p.title)+"</span>"+(badge?"<span class=\"badge\""+(badge==="✓"?" aria-label=\"read\"":" aria-label=\""+badge.replace("/"," of ")+" correct\"")+">"+badge+"</span>":"")+"</a></li>";});
h+="</ul>";$("toc").innerHTML=h;}
/* Renderers */
function promoteH1(html){return html.replace(/<h2([^>]*)>/,"<h1$1>").replace(/<\/h2>/,"</h1>");}
function renderHome(){var list=P.filter(function(p){return p.kind!=="home";}).map(function(p){return"<li><a href=\"#"+p.id+"\">"+esc(p.title)+"</a></li>";}).join("");
var nq=D.questions.length;
return"<section class=\"hero\"><p class=\"eyebrow\">Chapter "+esc(M.chapter)+"</p><h1>"+esc(M.title)+"</h1><p class=\"byline\">"+esc(M.author)+"</p><p class=\"ver\">"+esc(M.book)+" · "+esc(M.version)+"</p>"+
"<div class=\"hero-actions\"><a class=\"btn btn-primary\" href=\"#outcomes\">Start reading →</a><a class=\"btn\" href=\"#terms\">Key terms</a><a class=\"btn\" href=\"#case-1\">Anchor case</a></div></section>"+
"<p>This chapter follows coronary artery disease from the arterial wall to the bedside: how plaque forms, why it ruptures, how to recognize and treat an acute coronary syndrome, and how nurses detect complications and prepare clients for recovery. It includes "+(D.figcount||0)+" figures, two unfolding cases and "+nq+" practice questions with full rationales.</p>"+
"<h2>In this chapter</h2><ul class=\"inchap\">"+list+"</ul>";}
function renderTerms(){return"<h1>Key Terms</h1><p>Use the flashcards to study the "+TERMS.length+" key terms from this chapter. Select a card to flip it. Mark the terms you are still learning, then choose <em>Still learning</em> to review only those.</p>"+
"<div class=\"deck-controls\" role=\"group\" aria-label=\"Choose cards\"><button type=\"button\" class=\"btn\" id=\"fAll\" aria-pressed=\"true\">All</button><button type=\"button\" class=\"btn\" id=\"fStill\" aria-pressed=\"false\">Still learning</button><span class=\"counter\" id=\"counter\" aria-live=\"polite\"></span></div>"+
"<button type=\"button\" class=\"card\" id=\"card\" aria-pressed=\"false\" aria-describedby=\"cardhelp\"></button><span id=\"cardhelp\" class=\"sr-only\">Select to flip between term and definition.</span>"+
"<div class=\"deck-controls\"><button type=\"button\" class=\"btn\" id=\"cPrev\">← Previous</button><button type=\"button\" class=\"btn\" id=\"cStill\" aria-pressed=\"false\">Still learning</button><button type=\"button\" class=\"btn btn-primary\" id=\"cNext\">Next →</button></div>"+
"<details><summary>Show all terms as a list</summary><dl class=\"termlist\">"+TERMS.map(function(t){return"<dt>"+esc(t.t)+"</dt><dd>"+esc(t.d)+"</dd>";}).join("")+"</dl></details>";}
function initDeck(){var mode="all",i=0,flipped=false;function list(){return mode==="all"?TERMS:TERMS.filter(function(t){return S.still[t.t];});}
function draw(){var L=list(),c=$("card");if(!L.length){c.innerHTML="<span class=\"side-label\">No cards</span>No terms are marked as still learning yet.";$("counter").textContent="0 cards";$("cStill").disabled=true;return;}$("cStill").disabled=false;if(i>=L.length)i=0;var t=L[i];
c.innerHTML=flipped?"<span class=\"side-label\">Definition</span>"+esc(t.d):"<span class=\"side-label\">Term</span><span class=\"term\">"+esc(t.t)+"</span>";c.setAttribute("aria-pressed",String(flipped));
$("counter").textContent="Card "+(i+1)+" of "+L.length;var st=!!S.still[t.t];$("cStill").setAttribute("aria-pressed",String(st));$("cStill").textContent=st?"Still learning ✓":"Still learning";}
$("card").onclick=function(){flipped=!flipped;draw();};
$("cNext").onclick=function(){i=(i+1)%Math.max(1,list().length);flipped=false;draw();};
$("cPrev").onclick=function(){var n=Math.max(1,list().length);i=(i-1+n)%n;flipped=false;draw();};
$("cStill").onclick=function(){var L=list();if(!L.length)return;var t=L[i];if(S.still[t.t])delete S.still[t.t];else S.still[t.t]=true;save();if(mode==="still"&&!S.still[t.t]){flipped=false;}draw();};
$("fAll").onclick=function(){mode="all";i=0;flipped=false;this.setAttribute("aria-pressed","true");$("fStill").setAttribute("aria-pressed","false");draw();};
$("fStill").onclick=function(){mode="still";i=0;flipped=false;this.setAttribute("aria-pressed","true");$("fAll").setAttribute("aria-pressed","false");draw();};
draw();}
var LET="abcdef";
function qHtml(q){var type=q.multi?"checkbox":"radio";var h="";if(q.pre)h+="<div class=\"pre\">"+q.pre+"</div>";
h+="<section class=\"q\" id=\"qcard-"+q.id+"\" aria-labelledby=\"qh-"+q.id+"\"><h3 class=\"qh\" id=\"qh-"+q.id+"\">Question "+q.n+" <span class=\"tag"+(q.tag==="RN"?" rn":"")+"\">"+q.tag+"</span><span class=\"lvl\">"+q.level+"</span>"+(q.multi?"<span class=\"lvl\">Select all</span>":"")+"</h3>";
h+="<p class=\"stem\">"+q.stem+"</p><fieldset><legend class=\"sr-only\">Answer options for question "+q.n+"</legend>";
q.opts.forEach(function(o,j){var L=LET[j];h+="<label class=\"opt\" data-l=\""+L+"\"><input type=\""+type+"\" name=\""+q.id+"\" value=\""+L+"\"><span class=\"ol\">"+L.toUpperCase()+".</span><span>"+o+"</span></label>";});
h+="</fieldset><div class=\"qactions\"><button type=\"button\" class=\"btn btn-primary\" data-check=\""+q.id+"\">Check answer</button><button type=\"button\" class=\"btn\" data-reset=\""+q.id+"\">Try again</button></div><div class=\"fb\" id=\"fb-"+q.id+"\" aria-live=\"polite\"></div></section>";return h;}
function renderQs(p){var c=qScore(p);var h="<h1>"+esc(p.title)+"</h1><p class=\"score\" id=\"score\">Score: "+c+" of "+p.qids.length+" correct</p>";
if(p.case)h+="<div class=\"case-intro\">"+p.case+"</div>";else h+="<p>Each question below is written to the chapter's REx-PN and NCLEX-RN style standards. Choose your answer, then select <em>Check answer</em> to see the rationale for every option.</p>";
p.qids.forEach(function(id){h+=qHtml(QS[id]);});return h;}
function showFb(q,sel,reveal){var fb=$("fb-"+q.id),card=$("qcard-"+q.id);var ok=sel.length===q.ans.length&&sel.every(function(s){return q.ans.indexOf(s)>=0;});
card.querySelectorAll(".opt").forEach(function(l){var L=l.getAttribute("data-l");l.classList.remove("correct","wrong");if(q.ans.indexOf(L)>=0)l.classList.add("correct");else if(sel.indexOf(L)>=0)l.classList.add("wrong");});
fb.className="fb "+(ok?"ok":"no");fb.innerHTML="<p class=\"verdict\">"+(ok?"Correct.":"Not quite.")+" Correct answer"+(q.ans.length>1?"s":"")+": "+q.ans.map(function(a){return a.toUpperCase();}).join(", ")+"</p><div class=\"rat\">"+q.rat+"</div>";return ok;}
function initQs(p){var root=$("content");p.qids.forEach(function(id){var q=QS[id];var st=S.ans[id];if(st&&st.sel){st.sel.forEach(function(L){var i=root.querySelector("input[name='"+id+"'][value='"+L+"']");if(i)i.checked=true;});showFb(q,st.sel);}});
root.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var id=b.getAttribute("data-check")||b.getAttribute("data-reset");if(!id)return;var q=QS[id];
if(b.hasAttribute("data-check")){var sel=[].map.call(root.querySelectorAll("input[name='"+id+"']:checked"),function(i){return i.value;});if(!sel.length){var fb=$("fb-"+id);fb.className="fb no";fb.innerHTML="<p class=\"verdict\">Choose an answer first.</p>";return;}
var ok=showFb(q,sel);S.ans[id]={sel:sel,ok:ok};save();}
else{delete S.ans[id];save();root.querySelectorAll("input[name='"+id+"']").forEach(function(i){i.checked=false;});$("qcard-"+id).querySelectorAll(".opt").forEach(function(l){l.classList.remove("correct","wrong");});$("fb-"+id).className="fb";$("fb-"+id).innerHTML="";}
$("score").textContent="Score: "+qScore(p)+" of "+p.qids.length+" correct";buildToc(p.id);progress();});}
/* Router */
var lastHighlight="";
function findPage(id){for(var i=0;i<P.length;i++)if(P[i].id===id)return{p:P[i]};for(var j=0;j<P.length;j++){var x=P[j];var blob=(x.html||"")+(x.case||"")+(x.qids||[]).map(function(q){return(QS[q].pre||"");}).join("");if(blob.indexOf("id=\""+id+"\"")>=0)return{p:x,anchor:id};}return null;}
function route(quiet){quiet=quiet===true;var h=decodeURIComponent(location.hash.slice(1))||"home";var f=findPage(h)||{p:P[0]};var p=f.p;var html;
if(p.kind==="home")html=renderHome();else if(p.kind==="terms")html=renderTerms();else if(p.kind==="case"||p.kind==="questions")html=renderQs(p);else html=promoteH1(p.html);
var crumb=p.kind==="home"?"":"<p class=\"crumb\">Chapter "+esc(M.chapter)+" · "+esc(M.title)+"</p>";
$("content").innerHTML=crumb+html;
if(p.kind==="terms")initDeck();if(p.qids)initQs(p);
S.read[p.id]=true;save();buildToc(p.id);progress();
var idx=P.indexOf(p),pg="";if(idx>0)pg+="<a class=\"prev\" href=\"#"+P[idx-1].id+"\"><span class=\"dir\">← Previous</span><b>"+esc(P[idx-1].title)+"</b></a>";if(idx<P.length-1)pg+="<a class=\"next\" href=\"#"+P[idx+1].id+"\"><span class=\"dir\">Next →</span><b>"+esc(P[idx+1].title)+"</b></a>";$("pager").innerHTML=pg;
document.title=(p.kind==="home"?"":p.title+" · ")+"Chapter "+M.chapter+": "+M.title+" · OpenSourceNursing.ca";
if(!quiet&&$("side").classList.contains("open")){$("side").classList.remove("open");$("menuBtn").setAttribute("aria-expanded","false");}
if(lastHighlight)highlight(lastHighlight);
if(f.anchor){var el=document.getElementById(f.anchor);if(el){el.scrollIntoView();if(!el.hasAttribute("tabindex"))el.setAttribute("tabindex","-1");el.focus({preventScroll:true});}}
else if(!quiet){window.scrollTo(0,0);if(route.started)$("main").focus({preventScroll:true});}route.started=true;}
window.addEventListener("hashchange",route);
/* Search */
var IDX=P.map(function(p){var t=p.title+" ";if(p.kind==="home")t+="";else if(p.kind==="terms")t+=TERMS.map(function(x){return x.t+" "+x.d;}).join(" ");else if(p.qids)t+=strip(p.case||"")+" "+p.qids.map(function(id){var q=QS[id];return strip((q.pre||"")+" "+q.stem+" "+q.opts.join(" ")+" "+q.rat);}).join(" ");else t+=strip(p.html.replace(/<img[^>]*>/g,""));return{p:p,t:t.replace(/\s+/g," ")};});
function highlight(term){if(!term||term.length<2)return;var root=$("content");var src=term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&");var re=new RegExp(src,"gi"),re1=new RegExp(src,"i");var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){var pn=n.parentNode.nodeName;return(pn==="SCRIPT"||pn==="STYLE"||pn==="MARK"||!re1.test(n.nodeValue))?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT;}});var nodes=[];while(w.nextNode())nodes.push(w.currentNode);
nodes.forEach(function(n){re.lastIndex=0;var f=document.createDocumentFragment(),s=n.nodeValue,last=0,m;while((m=re.exec(s))){f.appendChild(document.createTextNode(s.slice(last,m.index)));var mk=document.createElement("mark");mk.textContent=m[0];f.appendChild(mk);last=m.index+m[0].length;}f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n);});}
var tmr;$("q").addEventListener("input",function(){clearTimeout(tmr);var v=this.value.trim();tmr=setTimeout(function(){search(v);},150);});
function search(v){var out=$("results");lastHighlight=v.length>=2?v:"";if(v.length<2){out.innerHTML="";route(true);return;}var lv=v.toLowerCase(),hits=[];
IDX.forEach(function(e){var i=e.t.toLowerCase().indexOf(lv);if(i>=0){var a=Math.max(0,i-50),snip=(a>0?"…":"")+e.t.slice(a,i+v.length+70)+"…";var count=e.t.toLowerCase().split(lv).length-1;hits.push({p:e.p,s:snip,c:count});}});
if(!hits.length){out.innerHTML="<li class=\"none\">No results for “"+esc(v)+"”.</li>";}
else out.innerHTML=hits.map(function(h){var s=esc(h.s).replace(new RegExp(esc(v).replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi"),function(m){return"<mark>"+m+"</mark>";});return"<li><a class=\"res\" href=\"#"+h.p.id+"\"><b>"+esc(h.p.title)+" ("+h.c+")</b>"+s+"</a></li>";}).join("");
route(true);}
$("sideTitle").textContent="Chapter "+M.chapter+": "+M.title;
route();
})();
