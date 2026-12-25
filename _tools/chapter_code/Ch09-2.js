
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta, PAGES=D.pages, QS={}, LET="abcdefghij";
D.questions.forEach(function(q){QS[q.id]=q;});
var S={read:{},ans:{},learn:{},theme:"auto"};
function load(){try{var r=localStorage.getItem(M.store);if(r){var o=JSON.parse(r);for(var k in o)S[k]=o[k];}}catch(e){}}
function save(){try{localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}
load();
var $=function(id){return document.getElementById(id);};
var main=$("main"), toc=$("toc");
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function strip(h){var d=document.createElement("div");d.innerHTML=h;return d.textContent||"";}

/* theme */
function applyTheme(){var r=document.documentElement;if(S.theme==="auto")r.removeAttribute("data-theme");else r.setAttribute("data-theme",S.theme);
$("themeBtn").textContent="Theme: "+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);}
$("themeBtn").addEventListener("click",function(){S.theme={auto:"light",light:"dark",dark:"auto"}[S.theme]||"auto";applyTheme();save();});
applyTheme();

/* mobile menu */
var side=$("side"),mb=$("menuBtn");
mb.addEventListener("click",function(){var o=side.classList.toggle("open");mb.setAttribute("aria-expanded",o);if(o){var a=side.querySelector("a");if(a)a.focus();}});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&side.classList.contains("open")){side.classList.remove("open");mb.setAttribute("aria-expanded","false");mb.focus();}});

$("sbBook").textContent=M.book;
$("sbTitle").textContent="Chapter "+M.chapter+": "+M.title;

/* scoring */
function qScore(ids){var c=0;ids.forEach(function(id){if(S.ans[id]&&S.ans[id].correct)c++;});return c;}
function progress(){
var n=PAGES.length,r=0;PAGES.forEach(function(p){if(S.read[p.id])r++;});
var tq=D.questions.length,c=qScore(D.questions.map(function(q){return q.id;}));
$("mRead").textContent=r+" of "+n+" pages read";$("bRead").style.width=(100*r/n)+"%";
$("mQ").textContent=c+" of "+tq+" questions correct";$("bQ").style.width=(100*c/tq)+"%";
}
function buildToc(cur){
var groups={},order=[];PAGES.forEach(function(p){if(!groups[p.group]){groups[p.group]=[];order.push(p.group);}groups[p.group].push(p);});
var h="";order.forEach(function(g){h+="<h2>"+esc(g)+"</h2><ul>";groups[g].forEach(function(p){
var st="";if(p.qids){st=qScore(p.qids)+"/"+p.qids.length;}else if(S.read[p.id]){st="✓";}
h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':"")+'><span>'+esc(p.title)+'</span>'+(st?'<span class="st" aria-label="'+(p.qids?st.replace("/"," of ")+" correct":"read")+'">'+st+"</span>":"")+"</a></li>";});
h+="</ul>";});
toc.innerHTML=h;
}

/* renderers */
function pager(i){var h='<nav class="pager" aria-label="Previous and next">';
if(i>0)h+='<a class="prev" href="#'+PAGES[i-1].id+'"><span>Previous</span>'+esc(PAGES[i-1].title)+"</a>";
if(i<PAGES.length-1)h+='<a class="next" href="#'+PAGES[i+1].id+'"><span>Next</span>'+esc(PAGES[i+1].title)+"</a>";
return h+"</nav>";}
function homeHtml(){
var h='<div class="hero"><p class="kicker">Chapter '+esc(M.chapter)+"</p><h1>"+esc(M.title)+'</h1><p>'+esc(M.author)+"<br>"+esc(M.book)+" · "+esc(M.version)+"</p>";
h+='<p>Two in five people in Canada will be told they have cancer, and nurses in every setting care for them. This chapter starts with the normal controls on cell growth and shows how losing them produces a tumour that can invade and spread. It then covers prevention and screening in Canada, how each kind of treatment works and why it causes the effects it does, the complications and emergencies you must recognize early, and the nursing care that carries people through treatment and beyond.</p>';
h+='<p><a class="btn" href="#outcomes">Start reading</a></p></div>';
h+='<div class="grid2"><div class="card"><h3>How to use this chapter</h3><ul><li>Read the sections in order; each builds on the normal baseline.</li><li>Look for <strong>bold</strong> key terms, then review them as flashcards.</li><li>Work through the two unfolding cases and practice sets.</li><li>Your progress is saved in this browser.</li></ul></div>';
h+='<div class="card"><h3>Callout boxes</h3><ul><li>Going Deeper (RN required, PN optional)</li><li>Scope in Practice · Canadian Context</li><li>Clinical Judgment · Clinical Safety</li><li>Medications · Patient Education</li><li>Lifespan Considerations · Practice Story</li></ul></div></div>';
h+="<h2>Contents</h2><ul>";PAGES.forEach(function(p){if(p.id!=="home")h+='<li><a href="#'+p.id+'">'+esc(p.title)+"</a></li>";});
return h+"</ul>";}
function qHtml(q){
var a=S.ans[q.id],multi=q.multi,type=multi?"checkbox":"radio";
var h='<div class="qcard" id="card-'+q.id+'"><fieldset><legend><div class="qhead"><span class="qnum">Question '+q.n+'</span><span class="tag'+(q.tag==="RN"?" rn":"")+'">'+esc(q.tag)+"</span>"+(multi?'<span class="tag sata">Select all</span>':"")+"</div>"+q.stem+"</legend>";
q.opts.forEach(function(o,i){var L=LET[i],id=q.id+"-"+L,chk=a&&a.sel.indexOf(L)>-1;
var cls="";if(a&&a.done){if(q.ans.indexOf(L)>-1)cls=" correct";else if(chk)cls=" wrong";}
h+='<label class="opt'+cls+'" for="'+id+'"><input type="'+type+'" name="'+q.id+'" id="'+id+'" value="'+L+'"'+(chk?" checked":"")+(a&&a.done?" disabled":"")+'><span class="ltr">'+L.toUpperCase()+'.</span><span>'+o+"</span></label>";});
h+='</fieldset><div class="qactions">'+(a&&a.done?'<button type="button" class="btn secondary" data-retry="'+q.id+'">Try again</button>':'<button type="button" class="btn" data-check="'+q.id+'">Check answer</button>')+"</div>";
h+='<div class="fb'+(a&&a.done?(" show "+(a.correct?"ok":"no")):"")+'" id="fb-'+q.id+'" role="status" aria-live="polite">';
if(a&&a.done){h+='<p class="verdict">'+(a.correct?"Correct.":"Not quite. The correct answer"+(q.ans.length>1?"s are ":" is ")+q.ans.map(function(x){return x.toUpperCase();}).join(", ")+".")+"</p>"+q.rat;}
return h+"</div></div>";}
function qsetHtml(p){
var h="";if(p.case)h+='<div class="casebox" role="region" aria-label="Case scenario">'+p.case+"</div>";
h+='<p class="score" id="score-'+p.id+'">Score: '+qScore(p.qids)+" of "+p.qids.length+" correct</p>";
p.qids.forEach(function(id){if(QS[id])h+=qHtml(QS[id]);});
return h;}
var fc={mode:"all",i:0,flip:false};
function termList(){return D.terms.filter(function(t){return fc.mode==="all"||S.learn[t.t];});}
function termsHtml(){
var list=termList();if(fc.i>=list.length)fc.i=0;
var h='<p>Use the flashcards to review the key terms. Select a card to flip it. Mark terms you are still learning to build a shorter deck.</p>';
h+='<div class="tabs" role="group" aria-label="Deck"><button type="button" data-mode="all" aria-pressed="'+(fc.mode==="all")+'">All ('+D.terms.length+')</button><button type="button" data-mode="learn" aria-pressed="'+(fc.mode==="learn")+'">Still learning ('+D.terms.filter(function(t){return S.learn[t.t];}).length+")</button></div>";
if(!list.length){h+='<p class="card">No terms marked as still learning yet. Switch to <em>All</em> and mark terms you want to review.</p>';}
else{var t=list[fc.i];
h+='<button type="button" class="flash" id="flash" aria-label="'+(fc.flip?"Definition of "+esc(t.t):"Term: "+esc(t.t)+". Select to show definition")+'"><span aria-live="polite">'+(fc.flip?'<span class="back"><strong>'+esc(t.t)+"</strong><br>"+esc(t.d)+"</span>":'<span class="front">'+esc(t.t)+"</span>")+"<small>Card "+(fc.i+1)+" of "+list.length+" · select to flip</small></span></button>";
h+='<div class="fctl"><button type="button" class="btn secondary" data-fc="prev">Previous</button><button type="button" class="btn secondary" data-fc="learn" aria-pressed="'+(!!S.learn[t.t])+'">'+(S.learn[t.t]?"Remove from Still learning":"Mark Still learning")+'</button><button type="button" class="btn secondary" data-fc="next">Next</button></div>';}
h+='<h2>All key terms</h2><dl class="glist">';D.terms.forEach(function(t){h+="<dt>"+esc(t.t)+"</dt><dd>"+esc(t.d)+"</dd>";});
return h+"</dl>";}

var current=null;
function find(id){for(var i=0;i<PAGES.length;i++)if(PAGES[i].id===id)return i;return -1;}
function render(id,anchor,hl){
var i=find(id);if(i<0)i=0;var p=PAGES[i];current=p.id;
var body;
if(p.kind==="home")body=homeHtml();
else{body='<p class="kicker">Chapter '+esc(M.chapter)+": "+esc(M.title)+"</p><h1>"+esc(p.title)+"</h1>";
if(p.kind==="terms")body+=termsHtml();else if(p.kind==="case"||p.kind==="questions")body+=qsetHtml(p);else body+=p.html;}
main.innerHTML=body+pager(i);
document.title=p.title+" | Chapter "+M.chapter+": "+M.title;
S.read[p.id]=true;save();buildToc(p.id);progress();
if(hl)highlight(hl);
if(anchor){var el=document.getElementById(anchor);if(el){el.scrollIntoView();el.setAttribute("tabindex","-1");el.focus({preventScroll:true});return;}}
window.scrollTo(0,0);main.focus({preventScroll:true});
}
function route(){
var h=decodeURIComponent(location.hash.slice(1));side.classList.remove("open");mb.setAttribute("aria-expanded","false");
if(!h){render("home");return;}
if(find(h)>-1){render(h);return;}
for(var i=0;i<PAGES.length;i++){if(PAGES[i].html&&PAGES[i].html.indexOf('id="'+h+'"')>-1){render(PAGES[i].id,h);return;}}
render("home");
}
window.addEventListener("hashchange",route);

/* interactions */
main.addEventListener("click",function(e){
var t=e.target.closest("button");if(!t)return;
if(t.dataset.check){var q=QS[t.dataset.check],sel=[].slice.call(main.querySelectorAll('input[name="'+q.id+'"]:checked')).map(function(x){return x.value;});
if(!sel.length){var fb=$("fb-"+q.id);fb.className="fb show no";fb.innerHTML='<p class="verdict">Choose '+(q.multi?"at least one answer":"an answer")+" first.</p>";return;}
var ok=sel.length===q.ans.length&&sel.every(function(x){return q.ans.indexOf(x)>-1;});
S.ans[q.id]={sel:sel,done:true,correct:ok};save();rerenderQ(q.id);}
else if(t.dataset.retry){delete S.ans[t.dataset.retry];save();rerenderQ(t.dataset.retry);}
else if(t.dataset.mode){fc.mode=t.dataset.mode;fc.i=0;fc.flip=false;render("terms");focusSel('[data-mode="'+fc.mode+'"]');}
else if(t.id==="flash"){fc.flip=!fc.flip;render("terms");focusSel("#flash");}
else if(t.dataset.fc){var list=termList();
if(t.dataset.fc==="next"){fc.i=(fc.i+1)%list.length;fc.flip=false;}
else if(t.dataset.fc==="prev"){fc.i=(fc.i-1+list.length)%list.length;fc.flip=false;}
else{var term=list[fc.i].t;if(S.learn[term])delete S.learn[term];else S.learn[term]=true;save();}
render("terms");focusSel('[data-fc="'+t.dataset.fc+'"]')||focusSel("#flash");}
});
function focusSel(s){var el=main.querySelector(s);if(el){el.focus();return true;}return false;}
function rerenderQ(id){var card=$("card-"+id);if(!card)return;var tmp=document.createElement("div");tmp.innerHTML=qHtml(QS[id]);card.replaceWith(tmp.firstChild);
var p=PAGES[find(current)];if(p&&p.qids){var sc=$("score-"+p.id);if(sc)sc.textContent="Score: "+qScore(p.qids)+" of "+p.qids.length+" correct";}
buildToc(current);progress();var f=$("fb-"+id);var b=$("card-"+id).querySelector("button");if(S.ans[id]&&f){f.setAttribute("tabindex","-1");f.focus();}else if(b){var r=$("card-"+id).querySelector("input");if(r)r.focus();}}

/* search */
var INDEX=PAGES.map(function(p){var t=p.html||"";if(p.qids)t=(p.case||"")+p.qids.map(function(id){var q=QS[id];return q?q.stem+" "+q.opts.join(" ")+" "+q.rat:"";}).join(" ");
if(p.kind==="terms")t=D.terms.map(function(x){return x.t+" "+x.d;}).join(" ");return{id:p.id,title:p.title,text:strip(t).replace(/\s+/g," ")};});
var qin=$("q"),timer;
qin.addEventListener("input",function(){clearTimeout(timer);timer=setTimeout(doSearch,180);});
qin.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();doSearch();}});
function rx(s){return new RegExp(s.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi");}
function doSearch(){
/* Results are listed under the search box, so the reader keeps their page and an open phone menu cannot cover them. */
var s=qin.value.trim();if(s.length<2){$("results").innerHTML="";$("hitCount").textContent="";return;}
var re=rx(s),hits=[];
INDEX.forEach(function(x){var m,count=0,first=-1;re.lastIndex=0;while((m=re.exec(x.text))){if(first<0)first=m.index;count++;}
if(re.test(x.title))count+=5;if(count)hits.push({x:x,count:count,first:first});});
hits.sort(function(a,b){return b.count-a.count;});
var h="";
hits.forEach(function(r){var st=Math.max(0,r.first-40),snip=r.first<0?"":r.x.text.slice(st,st+120);
h+='<li><a href="#'+r.x.id+'" data-hl="'+esc(s)+'"><strong>'+esc(r.x.title)+"</strong>"+(snip?(st>0?"…":"")+esc(snip).replace(rx(esc(s)),function(m){return"<mark>"+m+"</mark>";})+"…":"")+"</a></li>";});
$("results").innerHTML=h;$("hitCount").textContent=hits.length?hits.length+(hits.length===1?" page":" pages")+" found":"No matches. Try a shorter or different term.";
}
$("results").addEventListener("click",function(e){var a=e.target.closest("a[data-hl]");if(!a)return;e.preventDefault();var id=a.getAttribute("href").slice(1),term=a.dataset.hl;
side.classList.remove("open");mb.setAttribute("aria-expanded","false");history.pushState(null,"","#"+id);render(id,null,term);var m=main.querySelector("mark");if(m)m.scrollIntoView({block:"center"});});
function highlight(term){var re=rx(term),w=document.createTreeWalker(main,NodeFilter.SHOW_TEXT,null),nodes=[],n;
while((n=w.nextNode())){if(n.parentNode.closest("script,mark,.pager"))continue;re.lastIndex=0;if(re.test(n.nodeValue))nodes.push(n);}
nodes.forEach(function(node){var f=document.createDocumentFragment(),txt=node.nodeValue,last=0,m;re.lastIndex=0;
while((m=re.exec(txt))){f.appendChild(document.createTextNode(txt.slice(last,m.index)));var mk=document.createElement("mark");mk.textContent=m[0];f.appendChild(mk);last=m.index+m[0].length;}
f.appendChild(document.createTextNode(txt.slice(last)));node.parentNode.replaceChild(f,node);});}

route();
})();
