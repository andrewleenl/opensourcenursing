
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta, P=D.pages, Q={}, QL=D.questions;
QL.forEach(function(q){Q[q.id]=q;});
var KEY=M.store;
function load(){try{var s=localStorage.getItem(KEY);return s?JSON.parse(s):{};}catch(e){return {};}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
var S=load(); S.read=S.read||{}; S.ans=S.ans||{}; S.learn=S.learn||{};
var $=function(id){return document.getElementById(id);};
var pageEl=$("page"), pagerEl=$("pager");
var query="";
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function strip(h){var d=document.createElement("div");d.innerHTML=h.replace(/<img[^>]*>/g,"");return d.textContent||"";}
var TEXT={};
P.forEach(function(p){var h=p.html||"";if(p.case)h+=" "+p.case;(p.qids||[]).forEach(function(id){var q=Q[id];if(q)h+=" "+q.stem+" "+q.opts.join(" ")+" "+q.rat;});if(p.kind==="terms")D.terms.forEach(function(t){h+=" "+t.t+" "+t.d;});TEXT[p.id]=strip(h).toLowerCase();});
/* theme */
var themes=["auto","light","dark"];
function applyTheme(t){document.documentElement.setAttribute("data-theme",t);$("themeBtn").textContent="Theme: "+t.charAt(0).toUpperCase()+t.slice(1);}
var th="auto";try{th=localStorage.getItem("osn-theme")||"auto";}catch(e){}
applyTheme(th);
$("themeBtn").addEventListener("click",function(){th=themes[(themes.indexOf(th)+1)%3];applyTheme(th);try{localStorage.setItem("osn-theme",th);}catch(e){}});
/* menu */
$("menuBtn").addEventListener("click",function(){var o=$("side").classList.toggle("open");this.setAttribute("aria-expanded",o?"true":"false");});
/* sidebar */
$("sideBook").textContent=M.book;
$("sideChap").textContent="Chapter "+M.chapter+": "+M.title;
var GROUPS=[["Chapter",function(p){return ["home","text"].indexOf(p.kind)>-1&&["summary","references"].indexOf(p.id)<0;}],["Study",function(p){return p.id==="summary"||["terms","case","questions"].indexOf(p.kind)>-1;}],["Back matter",function(p){return p.id==="references"||p.kind==="about";}]];
function qScore(p){var c=0,n=(p.qids||[]).length;(p.qids||[]).forEach(function(id){if(S.ans[id]&&S.ans[id].ok)c++;});return [c,n];}
function buildToc(cur){var h="";GROUPS.forEach(function(g){var items=P.filter(g[1]);if(!items.length)return;h+="<h2>"+g[0]+"</h2><ul>";items.forEach(function(p){var st="";if(p.qids&&p.qids.length){var s=qScore(p);st=s[0]+"/"+s[1];}else if(S.read[p.id])st="✓";h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':"")+'><span>'+esc(p.title)+'</span><span class="st" aria-label="'+(st==="✓"?"read":st?"score "+st:"")+'">'+st+'</span></a></li>';});h+="</ul>";});$("toc").innerHTML=h;}
function meter(){var tp=P.filter(function(p){return !p.qids||!p.qids.length;}),r=tp.filter(function(p){return S.read[p.id];}).length,qc=QL.filter(function(q){return S.ans[q.id]&&S.ans[q.id].ok;}).length;$("meter").textContent=r+" of "+tp.length+" pages read · "+qc+" of "+QL.length+" questions correct";$("barFill").style.width=Math.round(100*(r+qc)/(tp.length+QL.length))+"%";}
/* search */
$("q").addEventListener("input",function(){query=this.value.trim();var ul=$("results");if(query.length<2){ul.innerHTML="";return;}var ql=query.toLowerCase(),hits=P.filter(function(p){return TEXT[p.id].indexOf(ql)>-1;});ul.innerHTML=hits.length?hits.map(function(p){var n=TEXT[p.id].split(ql).length-1;return '<li><a class="btn" href="#'+p.id+'">'+esc(p.title)+" ("+n+")</a></li>";}).join(""):'<li class="none">No matches.</li>';});
function highlight(root,q){if(!q||q.length<2)return;var re=new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi"),walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode&&/^(SCRIPT|STYLE|MARK|INPUT)$/.test(n.parentNode.nodeName)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT;}}),nodes=[],n,first=null;while((n=walker.nextNode()))if(re.test(n.nodeValue)){nodes.push(n);re.lastIndex=0;}nodes.forEach(function(t){var f=document.createDocumentFragment(),s=t.nodeValue,last=0;s.replace(re,function(m,i){f.appendChild(document.createTextNode(s.slice(last,i)));var mk=document.createElement("mark");mk.textContent=m;f.appendChild(mk);if(!first)first=mk;last=i+m.length;});f.appendChild(document.createTextNode(s.slice(last)));t.parentNode.replaceChild(f,t);});if(first)first.scrollIntoView({block:"center"});}
/* questions */
var L="abcdef";
function qHTML(q){var type=q.multi?"checkbox":"radio",h='<section class="q" id="'+q.id+'" aria-labelledby="'+q.id+'-h"><div class="q-head"><b id="'+q.id+'-h">Question '+q.n+'</b><span class="pill'+(q.tag==="RN"?" rn":"")+'">'+esc(q.tag)+'</span><span class="pill">'+esc(q.level)+'</span>'+(q.multi?'<span class="pill">Select all that apply</span>':"")+'</div><fieldset><legend>'+q.stem+'</legend>';q.opts.forEach(function(o,i){h+='<label class="opt" data-l="'+L[i]+'"><input type="'+type+'" name="'+q.id+'" value="'+L[i]+'"><span class="let">'+L[i].toUpperCase()+'.</span><span>'+o+'</span></label>';});h+='</fieldset><div class="q-actions"><button class="btn primary chk" type="button">Check answer</button><button class="btn rst" type="button" hidden>Try again</button></div><div class="fb" hidden aria-live="polite"></div></section>';return h;}
function wireQ(sec){var q=Q[sec.id],fb=sec.querySelector(".fb"),chk=sec.querySelector(".chk"),rst=sec.querySelector(".rst");
function show(sel){var ok=sel.length===q.ans.length&&sel.every(function(x){return q.ans.indexOf(x)>-1;});sec.querySelectorAll(".opt").forEach(function(o){var l=o.getAttribute("data-l"),inp=o.querySelector("input");inp.checked=sel.indexOf(l)>-1;inp.disabled=true;if(q.ans.indexOf(l)>-1)o.classList.add("correct");else if(sel.indexOf(l)>-1)o.classList.add("wrong");});fb.hidden=false;fb.className="fb "+(ok?"ok":"no");fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+" Answer: "+q.ans.map(function(a){return a.toUpperCase();}).join(", ")+'</p><p>'+q.rat+"</p>";chk.hidden=true;rst.hidden=false;return ok;}
chk.addEventListener("click",function(){var sel=[].slice.call(sec.querySelectorAll("input:checked")).map(function(i){return i.value;});if(!sel.length){fb.hidden=false;fb.className="fb";fb.innerHTML="<p>Choose "+(q.multi?"at least one answer":"an answer")+" first.</p>";return;}var ok=show(sel);S.ans[q.id]={sel:sel,ok:ok};save();meter();buildToc(cur);});
rst.addEventListener("click",function(){sec.querySelectorAll(".opt").forEach(function(o){o.classList.remove("correct","wrong");var i=o.querySelector("input");i.disabled=false;i.checked=false;});fb.hidden=true;chk.hidden=false;rst.hidden=true;delete S.ans[q.id];save();meter();buildToc(cur);});
if(S.ans[q.id])show(S.ans[q.id].sel);}
/* terms */
function termsHTML(){return '<p class="kicker">Study</p><h1>Key Terms</h1><p>Select the card (or press Enter) to flip it. Mark the terms you are still learning, then review only those.</p><div class="seg" role="group" aria-label="Which cards"><button class="btn" id="fAll" type="button" aria-pressed="true">All</button><button class="btn" id="fLearn" type="button" aria-pressed="false">Still learning</button></div><div class="fc-wrap"><div class="fc" id="fc" role="button" tabindex="0" aria-live="polite"></div><div class="fc-count" id="fcCount"></div><div class="fc-ctrl"><button class="btn" id="fcPrev" type="button">← Previous</button><button class="btn primary" id="fcFlip" type="button">Flip</button><button class="btn" id="fcNext" type="button">Next →</button></div><div class="fc-ctrl"><button class="btn" id="fcMark" type="button" aria-pressed="false">Still learning</button><button class="btn" id="fcList" type="button" aria-expanded="false">Show all terms as a list</button></div></div><dl class="terms" id="termList" hidden></dl>';}
function wireTerms(){var T=D.terms.slice().sort(function(a,b){return a.t.localeCompare(b.t);}),mode="all",i=0,flip=false;
function deck(){return mode==="all"?T:T.filter(function(t){return S.learn[t.t];});}
function draw(){var d=deck();if(!d.length){$("fc").innerHTML='<span>No cards marked “still learning” yet.</span>';$("fcCount").textContent="";$("fcMark").disabled=true;return;}$("fcMark").disabled=false;if(i>=d.length)i=0;var t=d[i];$("fc").innerHTML=flip?'<span>'+esc(t.d)+'</span><span class="hint">'+esc(t.t)+'</span>':'<span class="term">'+esc(t.t)+'</span><span class="hint">Select to show the definition</span>';$("fcCount").textContent="Card "+(i+1)+" of "+d.length;var m=!!S.learn[t.t];$("fcMark").setAttribute("aria-pressed",m?"true":"false");$("fcMark").textContent=m?"Still learning ✓":"Still learning";}
function f(){flip=!flip;draw();}
$("fc").addEventListener("click",f);$("fc").addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();f();}});$("fcFlip").addEventListener("click",f);
$("fcNext").addEventListener("click",function(){var d=deck();if(d.length){i=(i+1)%d.length;flip=false;draw();}});
$("fcPrev").addEventListener("click",function(){var d=deck();if(d.length){i=(i-1+d.length)%d.length;flip=false;draw();}});
$("fcMark").addEventListener("click",function(){var d=deck();if(!d.length)return;var t=d[i];if(S.learn[t.t])delete S.learn[t.t];else S.learn[t.t]=1;save();if(mode==="learn"&&!S.learn[t.t]){flip=false;}draw();});
$("fAll").addEventListener("click",function(){mode="all";i=0;flip=false;this.setAttribute("aria-pressed","true");$("fLearn").setAttribute("aria-pressed","false");draw();});
$("fLearn").addEventListener("click",function(){mode="learn";i=0;flip=false;this.setAttribute("aria-pressed","true");$("fAll").setAttribute("aria-pressed","false");draw();});
$("fcList").addEventListener("click",function(){var l=$("termList"),o=l.hidden;l.hidden=!o;this.setAttribute("aria-expanded",o?"true":"false");this.textContent=o?"Hide the list":"Show all terms as a list";if(o)l.innerHTML=T.map(function(t){return "<dt>"+esc(t.t)+"</dt><dd>"+esc(t.d)+"</dd>";}).join("");});
draw();}
/* generated pages */
function homeHTML(){var first=P.filter(function(p){return p.kind==="text";})[0],h='<div class="home-hero"><p class="kicker">'+esc(M.book)+'</p><h1>Chapter '+esc(M.chapter)+": "+esc(M.title)+'</h1><p>'+esc(M.author)+'<br>'+esc(M.org)+" · "+esc(M.version)+" · "+esc(M.licence)+'</p></div>'+(M.intro||"")+'<div class="home-actions"><a class="btn primary" href="#'+first.id+'">Start reading →</a><a class="btn" href="#terms">Key terms</a></div><h2>In this chapter</h2><ul class="inchap">';P.forEach(function(p){if(p.kind!=="home")h+='<li><a href="#'+p.id+'">'+esc(p.title)+"</a></li>";});return h+"</ul>";}
function aboutHTML(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function render(id){var p=P.filter(function(x){return x.id===id;})[0];if(!p)return false;cur=id;var h="";
if(p.kind==="home")h=homeHTML();else if(p.kind==="about")h=aboutHTML();else if(p.kind==="terms")h=termsHTML();
else if(p.kind==="case"||p.kind==="questions"){h='<p class="kicker">'+(p.kind==="case"?"Unfolding case study":"Practice questions")+'</p><h1>'+esc(p.title)+'</h1>'+(p.html||"");var c=p.case||"",used={};c=c.replace(/<div data-q="(q\d+)"><\/div>/g,function(m,qid){used[qid]=1;return Q[qid]?qHTML(Q[qid]):"";});h+=c;(p.qids||[]).forEach(function(qid){if(!used[qid]&&Q[qid])h+=qHTML(Q[qid]);});}
else h=p.html;
pageEl.innerHTML=h;
pageEl.querySelectorAll("section.q").forEach(wireQ);
if(p.kind==="terms")wireTerms();
if(!p.qids||!p.qids.length){S.read[id]=1;save();}
var i=P.indexOf(p),pr=P[i-1],nx=P[i+1];pagerEl.innerHTML=(pr?'<a class="prev" href="#'+pr.id+'"><small>← Previous</small><b>'+esc(pr.title)+"</b></a>":"<span></span>")+(nx?'<a class="next" href="#'+nx.id+'"><small>Next →</small><b>'+esc(nx.title)+"</b></a>":"");
document.title=p.title+" · Ch "+M.chapter+" · "+M.book;
buildToc(id);meter();return true;}
var cur="home";
function route(){var h=decodeURIComponent((location.hash||"#home").slice(1))||"home";$("side").classList.remove("open");$("menuBtn").setAttribute("aria-expanded","false");
if(render(h)){window.scrollTo(0,0);if(query.length>1)highlight(pageEl,query);else $("main").focus({preventScroll:true});return;}
var owner=P.filter(function(p){return (p.html||"").indexOf('id="'+h+'"')>-1||(p.case||"").indexOf('id="'+h+'"')>-1;})[0];
if(owner){render(owner.id);var t=document.getElementById(h);if(t){t.setAttribute("tabindex","-1");t.scrollIntoView({block:"start"});t.focus({preventScroll:true});}return;}
if(Q[h]){var op=P.filter(function(p){return (p.qids||[]).indexOf(h)>-1;})[0];if(op){render(op.id);var e=document.getElementById(h);if(e)e.scrollIntoView();}return;}
render("home");}
window.addEventListener("hashchange",route);route();
})();
