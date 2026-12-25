
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var META=D.meta,PAGES=D.pages,QS={},TERMS=D.terms;
D.questions.forEach(function(q){QS[q.id]=q;});
var STORE_KEY=META.store,S={read:{},ans:{},learning:{},theme:"auto"};
try{var raw=localStorage.getItem(STORE_KEY);if(raw){var o=JSON.parse(raw);for(var k in o){S[k]=o[k];}}}catch(e){}
function save(){try{localStorage.setItem(STORE_KEY,JSON.stringify(S));}catch(e){}}
var LETTERS="abcdefgh";
var main=document.getElementById("content"),tocEl=document.getElementById("toc"),meter=document.getElementById("meter");
document.getElementById("sideChap").textContent="Chapter "+META.chapter+": "+META.title;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function strip(h){var d=document.createElement("div");d.innerHTML=h;return (d.textContent||"").replace(/\s+/g," ").trim();}
var GROUPS=[["Chapter",["home","outcomes","introduction"].concat(PAGES.filter(function(p){return /^s\d/.test(p.id);}).map(function(p){return p.id;})).concat(["summary"])],["Study",["terms"].concat(PAGES.filter(function(p){return p.kind==="case"||p.kind==="questions";}).map(function(p){return p.id;}))],["Back matter",["references","about"]]];
var BYID={};PAGES.forEach(function(p,i){p.idx=i;BYID[p.id]=p;});
function pageScore(p){if(!p.qids)return null;var c=0;p.qids.forEach(function(id){var a=S.ans[id];if(a&&a.correct)c++;});return c+"/"+p.qids.length;}
function totalCorrect(){var c=0,n=0;D.questions.forEach(function(q){n++;var a=S.ans[q.id];if(a&&a.correct)c++;});return [c,n];}
function buildToc(cur){var h="";GROUPS.forEach(function(g){h+="<h2>"+g[0]+"</h2><ul>";g[1].forEach(function(id){var p=BYID[id];if(!p)return;var st=pageScore(p);var mark=st?st:(S.read[id]?"✓":"");h+="<li><a href=\"#"+id+"\""+(id===cur?" aria-current=\"page\"":"")+"><span>"+esc(p.title)+"</span><span class=\"st\">"+(mark?"<span aria-hidden=\"true\">"+mark+"</span><span class=\"sr-only\">"+(st?st+" correct":"read")+"</span>":"")+"</span></a></li>";});h+="</ul>";});tocEl.innerHTML=h;}
function buildMeter(){var r=PAGES.filter(function(p){return S.read[p.id];}).length;var t=totalCorrect();var pct=Math.round(100*r/PAGES.length);meter.innerHTML=r+" of "+PAGES.length+" pages read · "+t[0]+" of "+t[1]+" questions correct<div class=\"bar\" role=\"progressbar\" aria-label=\"Pages read\" aria-valuemin=\"0\" aria-valuemax=\"100\" aria-valuenow=\""+pct+"\"><span style=\"width:"+pct+"%\"></span></div>";}
function homeHtml(){var secs=PAGES.filter(function(p){return p.kind!=="home";});var li=secs.map(function(p){return "<li><a href=\"#"+p.id+"\">"+esc(p.title)+"</a></li>";}).join("");return "<div class=\"hero\"><p class=\"kicker\">Chapter "+esc(META.chapter)+"</p><h1>"+esc(META.title)+"</h1><p class=\"by\">"+esc(META.author)+" · "+esc(META.version)+"</p><p>"+META.intro+"</p><ul class=\"stats\"><li>"+META.figcount+" figures</li><li>"+D.questions.length+" review questions</li><li>"+TERMS.length+" key terms</li><li>2 unfolding cases</li></ul><div class=\"actions\"><a class=\"btn btn-primary\" href=\"#outcomes\">Start reading →</a><a class=\"btn\" href=\"#terms\">Key terms</a><a class=\"btn\" href=\"#case-1\">Anchor case</a></div></div><h2>In this chapter</h2><ul class=\"inchapter\">"+li+"</ul>";}
function qHtml(q){var h="";if(q.preHtml){h+="<div class=\"case\">"+q.preHtml+"</div>";}
var name="opt-"+q.id;var type=q.multi?"checkbox":"radio";
h+="<section class=\"q\" id=\""+q.id+"\" aria-labelledby=\""+q.id+"-h\"><h3 id=\""+q.id+"-h\">Question "+q.n+" <span class=\"tag"+(q.tag==="RN"?" rn":"")+"\">"+esc(q.tag)+"</span><span class=\"tag\">"+esc(q.level)+"</span>"+(q.multi?"<span class=\"tag\">Select all that apply</span>":"")+"</h3><p>"+q.stem+"</p><fieldset><legend>Answer options for question "+q.n+"</legend>";
q.opts.forEach(function(o,i){var L=LETTERS[i];h+="<label class=\"opt\" data-l=\""+L+"\"><input type=\""+type+"\" name=\""+name+"\" value=\""+L+"\"><span><strong>"+L.toUpperCase()+".</strong> "+o+"</span></label>";});
h+="</fieldset><div class=\"qbtns\"><button type=\"button\" class=\"btn btn-primary\" data-check=\""+q.id+"\">Check answer</button><button type=\"button\" class=\"btn\" data-reset=\""+q.id+"\">Try again</button></div><div class=\"fb\" id=\"fb-"+q.id+"\" aria-live=\"polite\"></div></section>";return h;}
function termsHtml(){return "<p>Study the key terms as flashcards. Select a card to flip it. Mark cards you are still learning to review them on their own.</p><div class=\"fc-wrap\"><div class=\"fc-filter\" role=\"group\" aria-label=\"Which cards to show\"><button type=\"button\" class=\"btn\" id=\"fcAll\" aria-pressed=\"true\">All</button><button type=\"button\" class=\"btn\" id=\"fcLearn\" aria-pressed=\"false\">Still learning</button></div><button type=\"button\" class=\"flashcard\" id=\"fcCard\" aria-live=\"polite\"></button><div class=\"fc-nav\"><button type=\"button\" class=\"btn\" id=\"fcPrev\">← Previous</button><button type=\"button\" class=\"btn\" id=\"fcFlip\">Flip</button><button type=\"button\" class=\"btn\" id=\"fcNext\">Next →</button><button type=\"button\" class=\"btn\" id=\"fcMark\" aria-pressed=\"false\">Still learning</button><span class=\"fc-count\" id=\"fcCount\"></span></div><p><button type=\"button\" class=\"btn\" id=\"fcList\" aria-expanded=\"false\" aria-controls=\"termList\">Show all terms as a list</button></p><dl class=\"termlist\" id=\"termList\" hidden></dl></div>";}
function initTerms(){var sorted=TERMS.slice().sort(function(a,b){return a.t.localeCompare(b.t);});var filter="all",idx=0,flipped=false;
var card=document.getElementById("fcCard"),cnt=document.getElementById("fcCount"),mk=document.getElementById("fcMark");
function deck(){return filter==="all"?sorted:sorted.filter(function(t){return S.learning[t.t];});}
function draw(){var d=deck();if(!d.length){card.innerHTML="<span class=\"side-label\">No cards</span>No cards are marked as still learning.";cnt.textContent="";mk.disabled=true;return;}mk.disabled=false;if(idx>=d.length)idx=0;if(idx<0)idx=d.length-1;var t=d[idx];card.innerHTML=flipped?"<span class=\"side-label\">Definition</span>"+esc(t.d):"<span class=\"side-label\">Term</span><span class=\"term\">"+esc(t.t)+"</span>";card.setAttribute("aria-label",(flipped?"Definition of "+t.t+": "+t.d:"Term: "+t.t)+". Activate to flip.");cnt.textContent="Card "+(idx+1)+" of "+d.length;var L=!!S.learning[t.t];mk.setAttribute("aria-pressed",L?"true":"false");mk.textContent=L?"Marked: still learning":"Still learning";}
card.onclick=function(){flipped=!flipped;draw();};document.getElementById("fcFlip").onclick=card.onclick;
document.getElementById("fcPrev").onclick=function(){idx--;flipped=false;draw();};document.getElementById("fcNext").onclick=function(){idx++;flipped=false;draw();};
mk.onclick=function(){var d=deck();if(!d.length)return;var t=d[idx];if(S.learning[t.t])delete S.learning[t.t];else S.learning[t.t]=true;save();draw();};
var bA=document.getElementById("fcAll"),bL=document.getElementById("fcLearn");
bA.onclick=function(){filter="all";idx=0;flipped=false;bA.setAttribute("aria-pressed","true");bL.setAttribute("aria-pressed","false");draw();};
bL.onclick=function(){filter="learning";idx=0;flipped=false;bL.setAttribute("aria-pressed","true");bA.setAttribute("aria-pressed","false");draw();};
var lb=document.getElementById("fcList"),tl=document.getElementById("termList");tl.innerHTML=sorted.map(function(t){return "<dt>"+esc(t.t)+"</dt><dd>"+esc(t.d)+"</dd>";}).join("");
lb.onclick=function(){var open=tl.hidden;tl.hidden=!open;lb.setAttribute("aria-expanded",open?"true":"false");lb.textContent=open?"Hide the list":"Show all terms as a list";};draw();}
function showFeedback(q,sel){var correct=q.ans.slice().sort().join()===sel.slice().sort().join();var fb=document.getElementById("fb-"+q.id);var sec=document.getElementById(q.id);
sec.querySelectorAll(".opt").forEach(function(l){var L=l.getAttribute("data-l");l.classList.remove("correct","wrong");if(q.ans.indexOf(L)>-1)l.classList.add("correct");else if(sel.indexOf(L)>-1)l.classList.add("wrong");l.querySelector("input").checked=sel.indexOf(L)>-1;});
fb.className="fb show "+(correct?"ok":"no");fb.innerHTML="<p class=\"verdict\">"+(correct?"Correct.":"Not quite.")+" The correct answer"+(q.ans.length>1?"s are ":" is ")+q.ans.map(function(a){return a.toUpperCase();}).join(", ")+".</p><div>"+q.rat+"</div>";return correct;}
function initQs(p){p.qids.forEach(function(id){var q=QS[id];var a=S.ans[id];if(a){showFeedback(q,a.sel);}});
main.querySelectorAll("[data-check]").forEach(function(b){b.onclick=function(){var id=b.getAttribute("data-check"),q=QS[id];var sel=Array.prototype.map.call(document.querySelectorAll("#"+id+" input:checked"),function(i){return i.value;});var fb=document.getElementById("fb-"+id);if(!sel.length){fb.className="fb show no";fb.innerHTML="<p class=\"verdict\">Choose an answer first.</p>";return;}var ok=showFeedback(q,sel);S.ans[id]={sel:sel,correct:ok};save();buildToc(p.id);buildMeter();};});
main.querySelectorAll("[data-reset]").forEach(function(b){b.onclick=function(){var id=b.getAttribute("data-reset");delete S.ans[id];save();var sec=document.getElementById(id);sec.querySelectorAll(".opt").forEach(function(l){l.classList.remove("correct","wrong");l.querySelector("input").checked=false;});var fb=document.getElementById("fb-"+id);fb.className="fb";fb.innerHTML="";buildToc(p.id);buildMeter();};});}
var lastQuery="";
function highlight(q){if(!q||q.length<2)return;var re=new RegExp("("+q.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")","gi");var w=document.createTreeWalker(main,NodeFilter.SHOW_TEXT,{acceptNode:function(n){if(!n.nodeValue.trim())return NodeFilter.FILTER_REJECT;var pe=n.parentNode;if(/^(SCRIPT|STYLE|MARK|BUTTON|INPUT|TEXTAREA)$/.test(pe.nodeName))return NodeFilter.FILTER_REJECT;return re.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT;}});var nodes=[];while(w.nextNode())nodes.push(w.currentNode);var first=null;nodes.forEach(function(n){re.lastIndex=0;var span=document.createElement("span");span.innerHTML=esc(n.nodeValue).replace(re,"<mark>$1</mark>");n.parentNode.replaceChild(span,n);if(!first)first=span.querySelector("mark");});if(first)first.scrollIntoView({block:"center"});}
function render(){var h=decodeURIComponent((location.hash||"#home").slice(1));var target=null;var p=BYID[h];
if(!p){PAGES.forEach(function(pg){if(!p&&pg.html&&pg.html.indexOf("id=\""+h+"\"")>-1){p=pg;target=h;}});if(!p){D.questions.forEach(function(q){if(!p&&q.id===h){PAGES.forEach(function(pg){if(pg.qids&&pg.qids.indexOf(h)>-1)p=pg;});target=h;}});}}
if(!p){p=BYID.home;}
var html="<article class=\"page\">";
if(p.kind==="home"){html+=homeHtml();}
else{html+="<p class=\"kicker\">Chapter "+esc(META.chapter)+(p.kind==="case"||p.kind==="questions"?" · Study":"")+"</p><h1>"+esc(p.title)+"</h1>";
if(p.kind==="terms"){html+=termsHtml();}
else if(p.kind==="case"||p.kind==="questions"){if(p.case)html+="<div class=\"case\">"+p.case+"</div>";if(p.html)html+=p.html;html+=p.qids.map(function(id){return qHtml(QS[id]);}).join("");}
else{html+=p.html;}}
html+="</article>";
var prev=PAGES[p.idx-1],next=PAGES[p.idx+1];html+="<nav class=\"pager\" aria-label=\"Previous and next page\">";if(prev)html+="<a class=\"prev\" href=\"#"+prev.id+"\"><small>Previous</small>← "+esc(prev.title)+"</a>";else html+="<span></span>";if(next)html+="<a class=\"next\" href=\"#"+next.id+"\"><small>Next</small>"+esc(next.title)+" →</a>";html+="</nav>";
main.innerHTML=html;document.title=(p.kind==="home"?"":p.title+" | ")+"Chapter "+META.chapter+": "+META.title+" | "+META.book;
if(p.kind==="terms")initTerms();if(p.qids)initQs(p);
S.read[p.id]=true;save();buildToc(p.id);buildMeter();
document.getElementById("side").classList.remove("open");document.getElementById("menuBtn").setAttribute("aria-expanded","false");
if(target){var el=document.getElementById(target);if(el){el.scrollIntoView({block:"start"});}}else{window.scrollTo(0,0);main.focus({preventScroll:true});}
if(lastQuery){highlight(lastQuery);lastQuery="";}}
var IDX=PAGES.map(function(p){var t=p.title+" "+strip(p.html||"")+" "+strip(p.case||"");if(p.qids)t+=" "+p.qids.map(function(id){var q=QS[id];return strip((q.preHtml||"")+" "+q.stem+" "+q.opts.join(" ")+" "+q.rat);}).join(" ");if(p.kind==="terms")t+=" "+TERMS.map(function(x){return x.t+" "+x.d;}).join(" ");return {id:p.id,title:p.title,text:t};});
var qIn=document.getElementById("q"),res=document.getElementById("results"),timer;
qIn.addEventListener("input",function(){clearTimeout(timer);timer=setTimeout(function(){var q=qIn.value.trim();if(q.length<2){res.innerHTML="";return;}var lq=q.toLowerCase();var out=[];IDX.forEach(function(e){var i=e.text.toLowerCase().indexOf(lq);if(i>-1){var s=Math.max(0,i-40);var snip=(s>0?"…":"")+e.text.slice(s,i+q.length+60)+"…";var re=new RegExp("("+q.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")","gi");out.push("<li><a href=\"#"+e.id+"\" data-q=\""+esc(q)+"\">"+esc(e.title)+"<small>"+esc(snip).replace(re,"<mark>$1</mark>")+"</small></a></li>");}});res.innerHTML=out.length?out.join(""):"<li><small>No matches.</small></li>";},180);});
res.addEventListener("click",function(e){var a=e.target.closest("a");if(!a)return;lastQuery=a.getAttribute("data-q");if(location.hash===a.getAttribute("href")){e.preventDefault();render();}});
var themeBtn=document.getElementById("themeBtn");function applyTheme(){var t=S.theme||"auto";if(t==="auto")document.documentElement.removeAttribute("data-theme");else document.documentElement.setAttribute("data-theme",t);var lbl=t.charAt(0).toUpperCase()+t.slice(1);themeBtn.textContent="Theme: "+lbl;themeBtn.setAttribute("aria-label","Theme: "+lbl+". Activate to change theme.");}
themeBtn.onclick=function(){S.theme={auto:"light",light:"dark",dark:"auto"}[S.theme||"auto"];save();applyTheme();};applyTheme();
var mb=document.getElementById("menuBtn"),side=document.getElementById("side");mb.onclick=function(){var o=side.classList.toggle("open");mb.setAttribute("aria-expanded",o?"true":"false");if(o)side.querySelector("a").focus();};
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&side.classList.contains("open")){side.classList.remove("open");mb.setAttribute("aria-expanded","false");mb.focus();}});
window.addEventListener("hashchange",render);render();
})();
