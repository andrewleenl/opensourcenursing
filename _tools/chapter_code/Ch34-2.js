
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta, P=D.pages, QS={}, TERMS=D.terms;
D.questions.forEach(function(q){QS[q.id]=q;});
var S={read:{},ans:{},learn:{},theme:"auto"};
function load(){try{var r=localStorage.getItem(M.store);if(r){var o=JSON.parse(r);for(var k in o){S[k]=o[k];}}}catch(e){}}
function save(){try{localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}
load();
var $=function(id){return document.getElementById(id);};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function strip(h){var d=document.createElement("div");d.innerHTML=h;return d.textContent||"";}
var GROUPS=[["Chapter",function(p){return ["home","outcomes","introduction"].indexOf(p.id)>-1||/^s\d/.test(p.id);}],["Study",function(p){return ["summary","terms"].indexOf(p.id)>-1||p.kind==="case"||p.kind==="questions";}],["Back matter",function(p){return ["references","about"].indexOf(p.id)>-1;}]];
/* Theme */
function applyTheme(){var t=S.theme||"auto";if(t==="auto"){document.documentElement.removeAttribute("data-theme");}else{document.documentElement.setAttribute("data-theme",t);}$("themeBtn").textContent="Theme: "+t.charAt(0).toUpperCase()+t.slice(1);}
$("themeBtn").addEventListener("click",function(){var o=["auto","light","dark"];S.theme=o[(o.indexOf(S.theme||"auto")+1)%3];save();applyTheme();});
applyTheme();
/* Menu */
$("menuBtn").addEventListener("click",function(){var s=$("side"),o=s.classList.toggle("open");this.setAttribute("aria-expanded",o?"true":"false");});
function closeMenu(){$("side").classList.remove("open");$("menuBtn").setAttribute("aria-expanded","false");}
/* Scores */
function pageScore(p){if(!p.qids)return null;var c=0,a=0;p.qids.forEach(function(id){var r=S.ans[id];if(r){a++;if(r.ok)c++;}});return {c:c,a:a,n:p.qids.length};}
function progress(){var textPages=P.filter(function(p){return p.kind!=="questions"&&p.kind!=="case";});var r=textPages.filter(function(p){return S.read[p.id];}).length;var n=D.questions.length,c=0;D.questions.forEach(function(q){if(S.ans[q.id]&&S.ans[q.id].ok)c++;});
$("progress").innerHTML=r+" of "+textPages.length+" pages read &middot; "+c+" of "+n+" questions correct<div class=\"meter\" aria-hidden=\"true\"><span style=\"width:"+Math.round(100*r/textPages.length)+"%\"></span></div>";}
function toc(cur){var h="";GROUPS.forEach(function(g){var list=P.filter(g[1]);if(!list.length)return;h+="<h3>"+g[0]+"</h3><ul>";list.forEach(function(p){var badge="";var sc=pageScore(p);if(sc){badge=sc.c+"/"+sc.n;}else if(S.read[p.id]){badge="&#10003;<span class=\"sr\" style=\"position:absolute;left:-999px\"> read</span>";}
h+="<li><a href=\"#"+p.id+"\""+(p.id===cur?" aria-current=\"page\"":"")+"><span>"+esc(p.title)+"</span><span class=\"badge\">"+badge+"</span></a></li>";});h+="</ul>";});$("toc").innerHTML=h;}
/* Renderers */
function renderHome(p){var h="<div class=\"hero\"><p class=\"eyebrow\">Chapter "+esc(M.chapter)+"</p><h1>"+esc(M.title)+"</h1><p class=\"meta\">"+esc(M.book)+"<br>"+esc(M.author)+" &middot; "+esc(M.version)+" &middot; "+esc(M.licence)+"</p>"+(p.html||"")+"<div class=\"btn-row\"><a class=\"btn primary\" href=\"#outcomes\">Start reading &rarr;</a><a class=\"btn\" href=\"#terms\">Key terms</a><a class=\"btn\" href=\"#case-1\">Case study</a></div></div>";
h+="<h2>In this chapter</h2><ul class=\"in-chapter\">";P.forEach(function(x){if(x.id!=="home")h+="<li><a href=\"#"+x.id+"\">"+esc(x.title)+"</a></li>";});h+="</ul>";return h;}
function renderQuestion(q){var r=S.ans[q.id];var type=q.multi?"checkbox":"radio";var h="";if(q.pre)h+="<div class=\"stage\">"+q.pre+"</div>";
h+="<div class=\"q\" id=\"q-"+q.id+"\"><div class=\"qmeta\"><span class=\"chip\">Question "+q.n+"</span><span class=\"chip"+(q.tag==="RN"?" rn":"")+"\">"+q.tag+"</span><span class=\"chip\">"+q.level+"</span>"+(q.multi?"<span class=\"chip\">Select all that apply</span>":"")+"</div><fieldset><legend>"+q.stem+"</legend>";
q.opts.forEach(function(o,i){var L="abcdef"[i];var chk=r&&r.sel.indexOf(L)>-1?" checked":"";var cls="";if(r){var isAns=q.ans.indexOf(L)>-1;if(isAns)cls=" correct";else if(r.sel.indexOf(L)>-1)cls=" wrong";}
h+="<label class=\"opt"+cls+"\"><input type=\""+type+"\" name=\"n-"+q.id+"\" value=\""+L+"\""+chk+(r?" disabled":"")+"><span class=\"letter\">"+L.toUpperCase()+".</span><span>"+o+"</span></label>";});
h+="</fieldset><div class=\"btn-row\">"+(r?"<button type=\"button\" class=\"btn\" data-reset=\""+q.id+"\">Try again</button>":"<button type=\"button\" class=\"btn primary\" data-check=\""+q.id+"\">Check answer</button>")+"</div>";
if(r){h+="<div class=\"feedback "+(r.ok?"ok":"no")+"\" role=\"status\"><p class=\"verdict\">"+(r.ok?"Correct.":"Not quite. Correct answer: "+q.ans.join(", ").toUpperCase()+".")+"</p>"+q.rat+"</div>";}
h+="</div>";return h;}
function renderQPage(p){var h="<p class=\"eyebrow\">Chapter "+esc(M.chapter)+" &middot; "+(p.kind==="case"?"Unfolding case":"Practice questions")+"</p><h1>"+esc(p.title)+"</h1>";if(p.html)h+=p.html;if(p.case)h+="<section class=\"case\" aria-label=\"Case details\">"+p.case+"</section>";var sc=pageScore(p);h+="<p class=\"progress\">Score: "+sc.c+" of "+sc.n+" correct ("+sc.a+" answered)</p>";p.qids.forEach(function(id){h+=renderQuestion(QS[id]);});return h;}
var flashIdx=0,flashFilter="all",listView=false;
function renderTerms(p){var list=TERMS.filter(function(t){return flashFilter==="all"||S.learn[t.t];});var h="<p class=\"eyebrow\">Chapter "+esc(M.chapter)+" &middot; Study</p><h1>"+esc(p.title)+"</h1><p>Tap or click a card to flip it. Mark terms you are still learning to review them on their own.</p>";
h+="<div class=\"flash-controls\"><div class=\"seg\" role=\"group\" aria-label=\"Filter cards\"><button type=\"button\" class=\"btn small\" data-filter=\"all\" aria-pressed=\""+(flashFilter==="all")+"\">All ("+TERMS.length+")</button><button type=\"button\" class=\"btn small\" data-filter=\"learn\" aria-pressed=\""+(flashFilter==="learn")+"\">Still learning ("+TERMS.filter(function(t){return S.learn[t.t];}).length+")</button></div><button type=\"button\" class=\"btn small\" data-listview=\"1\">"+(listView?"Show as flashcards":"Show all terms as a list")+"</button></div>";
if(listView){h+="<dl class=\"terms\">";TERMS.forEach(function(t){h+="<dt>"+esc(t.t)+"</dt><dd>"+t.d+"</dd>";});h+="</dl>";return h;}
if(!list.length){h+="<p>No terms marked as still learning yet.</p>";return h;}
if(flashIdx>=list.length)flashIdx=0;var t=list[flashIdx];
h+="<div class=\"flash\"><button type=\"button\" class=\"card\" id=\"card\" aria-live=\"polite\" data-side=\"front\"><span class=\"term\">"+esc(t.t)+"</span><span class=\"hint\">Card "+(flashIdx+1)+" of "+list.length+" &middot; select to show definition</span></button>";
h+="<div class=\"flash-controls\"><button type=\"button\" class=\"btn\" data-flash=\"-1\">&larr; Previous</button><button type=\"button\" class=\"btn\" data-learn=\""+esc(t.t)+"\" aria-pressed=\""+(!!S.learn[t.t])+"\">"+(S.learn[t.t]?"Remove from still learning":"Mark as still learning")+"</button><button type=\"button\" class=\"btn primary\" data-flash=\"1\">Next &rarr;</button></div></div>";
return h;}
function renderAbout(p){return "<p class=\"eyebrow\">Back matter</p><h1>"+esc(p.title)+"</h1>"+(p.html||"");}
function pager(i){var prev=P[i-1],next=P[i+1],h="<nav class=\"pager\" aria-label=\"Page navigation\">";if(prev)h+="<a class=\"prev\" href=\"#"+prev.id+"\"><small>&larr; Previous</small>"+esc(prev.title)+"</a>";else h+="<span></span>";if(next)h+="<a class=\"next\" href=\"#"+next.id+"\"><small>Next &rarr;</small>"+esc(next.title)+"</a>";return h+"</nav>";}
var current=null;
function show(id,focusMain,hl){var i=-1;P.forEach(function(p,k){if(p.id===id)i=k;});var anchor=null;
if(i<0){var el=null;P.forEach(function(p,k){if(i<0&&p.html&&p.html.indexOf("id=\""+id+"\"")>-1){i=k;anchor=id;}});if(i<0)i=0;}
var p=P[i];current=p.id;var h;
if(p.kind==="home")h=renderHome(p);else if(p.kind==="case"||p.kind==="questions")h=renderQPage(p);else if(p.kind==="terms")h=renderTerms(p);else if(p.kind==="about")h=renderAbout(p);else h="<p class=\"eyebrow\">Chapter "+esc(M.chapter)+" &middot; "+esc(M.title)+"</p><h1>"+esc(p.title)+"</h1>"+p.html;
$("page").innerHTML=h+pager(i);
if(p.kind!=="case"&&p.kind!=="questions"){S.read[p.id]=true;save();}
toc(p.id);progress();document.title=p.title+" | Ch "+M.chapter+" "+M.title;
if(hl)highlight(hl);
if(anchor){var a=document.getElementById(anchor);if(a){a.scrollIntoView();}}else if(focusMain!==false){window.scrollTo(0,0);}
if(focusMain)$("main").focus({preventScroll:true});closeMenu();}
function route(){var id=(location.hash||"#home").slice(1)||"home";show(decodeURIComponent(id),true);}
window.addEventListener("hashchange",route);
/* Events */
document.addEventListener("click",function(e){var t=e.target.closest("[data-check],[data-reset],[data-flash],[data-learn],[data-filter],[data-listview],#card");if(!t)return;
if(t.dataset.check){var q=QS[t.dataset.check];var sel=[].slice.call(document.querySelectorAll("input[name=\"n-"+q.id+"\"]:checked")).map(function(x){return x.value;});if(!sel.length){alertMsg(t,"Choose an answer first.");return;}var ok=sel.length===q.ans.length&&sel.every(function(s){return q.ans.indexOf(s)>-1;});S.ans[q.id]={sel:sel,ok:ok};save();rerender(q.id);}
else if(t.dataset.reset){delete S.ans[t.dataset.reset];save();rerender(t.dataset.reset);}
else if(t.dataset.flash){var n=TERMS.filter(function(x){return flashFilter==="all"||S.learn[x.t];}).length;flashIdx=(flashIdx+parseInt(t.dataset.flash,10)+n)%Math.max(n,1);show("terms",false);var c=$("card");if(c)c.focus();}
else if(t.dataset.learn){var k=t.dataset.learn;if(S.learn[k])delete S.learn[k];else S.learn[k]=true;save();show("terms",false);}
else if(t.dataset.filter){flashFilter=t.dataset.filter;flashIdx=0;show("terms",false);}
else if(t.dataset.listview){listView=!listView;show("terms",false);}
else if(t.id==="card"){var list=TERMS.filter(function(x){return flashFilter==="all"||S.learn[x.t];});var tt=list[flashIdx];if(t.dataset.side==="front"){t.dataset.side="back";t.innerHTML="<span>"+tt.d+"</span><span class=\"hint\">"+esc(tt.t)+" &middot; select to show term</span>";}else{t.dataset.side="front";t.innerHTML="<span class=\"term\">"+esc(tt.t)+"</span><span class=\"hint\">Card "+(flashIdx+1)+" of "+list.length+" &middot; select to show definition</span>";}}
});
function alertMsg(btn,msg){var s=btn.parentNode.querySelector(".msg");if(!s){s=document.createElement("span");s.className="msg";s.setAttribute("role","alert");s.style.alignSelf="center";btn.parentNode.appendChild(s);}s.textContent=msg;}
function rerender(qid){var y=window.scrollY;show(current,false);window.scrollTo(0,y);var b=document.querySelector("#q-"+qid+" button");if(b)b.focus({preventScroll:true});}
/* Search */
var IDX=P.map(function(p){var txt=p.title+" "+strip(p.html||"")+" "+strip(p.case||"");if(p.qids)p.qids.forEach(function(id){var q=QS[id];txt+=" "+strip((q.pre||"")+" "+q.stem+" "+q.opts.join(" ")+" "+q.rat);});if(p.kind==="terms")TERMS.forEach(function(t){txt+=" "+t.t+" "+strip(t.d);});return {id:p.id,title:p.title,txt:txt};});
var qTimer;$("q").addEventListener("input",function(){clearTimeout(qTimer);var v=this.value.trim();qTimer=setTimeout(function(){search(v);},150);});
function search(v){var out=$("results");if(v.length<2){out.innerHTML="";return;}var lv=v.toLowerCase(),h="",count=0;IDX.forEach(function(x){var i=x.txt.toLowerCase().indexOf(lv);if(i>-1){var n=x.txt.toLowerCase().split(lv).length-1;count++;var snip=x.txt.substr(Math.max(0,i-40),110).replace(/\s+/g," ");h+="<li><button type=\"button\" data-go=\""+x.id+"\">"+esc(x.title)+" ("+n+")<small>&hellip;"+esc(snip)+"&hellip;</small></button></li>";}});out.innerHTML=count?h:"<li>No matches.</li>";}
$("results").addEventListener("click",function(e){var b=e.target.closest("[data-go]");if(!b)return;var id=b.dataset.go;var v=$("q").value.trim();if(location.hash==="#"+id){show(id,true,v);}else{pendingHL=v;location.hash=id;}});
var pendingHL=null;window.addEventListener("hashchange",function(){if(pendingHL){var v=pendingHL;pendingHL=null;highlight(v);}});
function highlight(v){if(!v)return;var root=$("page"),lv=v.toLowerCase(),first=null;var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),nodes=[],n;while((n=w.nextNode()))nodes.push(n);nodes.forEach(function(node){var t=node.nodeValue,lt=t.toLowerCase(),i=lt.indexOf(lv);if(i<0||!node.parentNode||/^(SCRIPT|STYLE|MARK)$/.test(node.parentNode.nodeName))return;var frag=document.createDocumentFragment(),pos=0;while(i>-1){frag.appendChild(document.createTextNode(t.slice(pos,i)));var m=document.createElement("mark");m.textContent=t.substr(i,v.length);frag.appendChild(m);if(!first)first=m;pos=i+v.length;i=lt.indexOf(lv,pos);}frag.appendChild(document.createTextNode(t.slice(pos)));node.parentNode.replaceChild(frag,node);});if(first)first.scrollIntoView({block:"center"});}
$("sideTitle").textContent="Chapter "+M.chapter+": "+M.title;
route();
})();
