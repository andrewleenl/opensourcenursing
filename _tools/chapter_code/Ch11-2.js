
(function(){
"use strict";
var DATA=JSON.parse(document.getElementById("data").textContent);
var M=DATA.meta,P=DATA.pages,QM={};
DATA.questions.forEach(function(q){QM[q.id]=q;});
var LET="abcdefgh";
function load(){try{var v=localStorage.getItem(M.store);return v?JSON.parse(v):{};}catch(e){return {};}}
function save(){try{localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}
var S=load();S.read=S.read||{};S.ans=S.ans||{};S.learning=S.learning||{};S.theme=S.theme||"auto";
var $=function(s,r){return (r||document).querySelector(s);};
var main=$("#content"),side=$("#side");

/* Theme */
function applyTheme(){var r=document.documentElement;if(S.theme==="auto")r.removeAttribute("data-theme");else r.setAttribute("data-theme",S.theme);
  var b=$("#themeBtn");if(b){b.textContent="Theme: "+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);b.setAttribute("aria-label","Colour theme: "+S.theme+". Activate to change.");}}
$("#themeBtn").addEventListener("click",function(){S.theme={auto:"light",light:"dark",dark:"auto"}[S.theme];save();applyTheme();});
applyTheme();

/* Mobile menu */
var menuBtn=$("#menuBtn");
menuBtn.addEventListener("click",function(){var o=side.classList.toggle("open");menuBtn.setAttribute("aria-expanded",o?"true":"false");});
function closeMenu(){side.classList.remove("open");menuBtn.setAttribute("aria-expanded","false");}

/* Anchor index */
var ANCH={};
P.forEach(function(p){var src=(p.html||"")+(p.case||"");var re=/\sid="([^"]+)"/g,m;while((m=re.exec(src)))ANCH[m[1]]=p.id;});

function strip(h){var d=document.createElement("div");d.innerHTML=h||"";return (d.textContent||"").replace(/\s+/g," ").trim();}
var INDEX=P.map(function(p){var t=strip(p.html)+" "+strip(p.case);(p.qids||[]).forEach(function(id){var q=QM[id];if(q)t+=" "+strip(q.stem)+" "+q.opts.map(strip).join(" ");});
  if(p.kind==="terms")t+=" "+DATA.terms.map(function(x){return x.t+" "+x.d;}).join(" ");return {id:p.id,title:p.title,text:t};});

/* Progress */
function pageScore(p){var ids=p.qids||[];var c=0,d=0;ids.forEach(function(id){var a=S.ans[id];if(a&&a.done){d++;if(a.ok)c++;}});return {c:c,d:d,n:ids.length};}
function updateMeter(){var readable=P.length,read=P.filter(function(p){return S.read[p.id];}).length;
  var qn=DATA.questions.length,qc=DATA.questions.filter(function(q){return S.ans[q.id]&&S.ans[q.id].ok;}).length;
  $("#meterText").textContent=read+" of "+readable+" pages read · "+qc+" of "+qn+" questions correct";
  $("#meterBar").style.width=Math.round(100*read/readable)+"%";}

/* TOC */
function group(p){if(["terms","case","questions"].indexOf(p.kind)>-1)return "Study";if(["references","about"].indexOf(p.id)>-1||p.kind==="about")return "Back matter";return "Chapter";}
function buildToc(cur){var g={"Chapter":[],"Study":[],"Back matter":[]};P.forEach(function(p){g[group(p)].push(p);});
  var h="";Object.keys(g).forEach(function(k){h+="<h2>"+k+"</h2><ol>";g[k].forEach(function(p){var extra="";
    if(p.qids&&p.qids.length){var s=pageScore(p);extra='<span class="score" aria-label="'+s.c+' of '+s.n+' correct">'+s.c+"/"+s.n+"</span>";}
    else if(S.read[p.id])extra='<span class="tick" aria-label="read">✓</span>';
    h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':"")+"><span>"+p.title+"</span>"+extra+"</a></li>";});h+="</ol>";});
  $("#toc").innerHTML=h;}

/* Figures and text helpers */
function el(tag,attrs,html){var e=document.createElement(tag);if(attrs)Object.keys(attrs).forEach(function(k){e.setAttribute(k,attrs[k]);});if(html!=null)e.innerHTML=html;return e;}

/* Questions */
function qBlock(q){
  var wrap=el("div",{"class":"q",id:"q-"+q.id});
  var type=q.multi?"checkbox":"radio";
  var head='<div class="q-head"><span class="q-num">Question '+q.n+'</span><span class="tag'+(q.tag==="RN"?" rn":"")+'">'+(q.tag==="RN"?"RN complexity":"Core")+'</span><span class="tag">'+q.level+'</span>'+(q.multi?'<span class="tag">Select all that apply</span>':"")+"</div>";
  var opts=q.opts.map(function(o,i){var id=q.id+"-"+LET[i];return '<label class="opt" for="'+id+'"><input type="'+type+'" name="'+q.id+'" id="'+id+'" value="'+LET[i]+'"><span><span class="let">'+LET[i].toUpperCase()+'.</span> '+o+"</span></label>";}).join("");
  wrap.innerHTML=head+'<fieldset><legend>'+q.stem+"</legend>"+opts+'</fieldset><div class="q-actions"><button type="button" class="btn primary small chk">Check answer</button><button type="button" class="btn small rst" hidden>Try again</button></div><div class="fb" role="status" aria-live="polite" hidden></div>';
  var chk=wrap.querySelector(".chk"),rst=wrap.querySelector(".rst"),fb=wrap.querySelector(".fb");
  function inputs(){return Array.prototype.slice.call(wrap.querySelectorAll("input"));}
  function show(sel){var ans=q.ans.slice().sort().join(","),got=sel.slice().sort().join(",");var ok=ans===got;
    inputs().forEach(function(inp){var lab=inp.closest(".opt");lab.classList.remove("correct","wrong");inp.checked=sel.indexOf(inp.value)>-1;inp.disabled=true;
      if(q.ans.indexOf(inp.value)>-1)lab.classList.add("correct");else if(inp.checked)lab.classList.add("wrong");});
    fb.hidden=false;fb.className="fb "+(ok?"ok":"no");
    fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+" The answer is "+q.ans.map(function(x){return x.toUpperCase();}).join(", ")+".</p><div>"+q.rat+"</div>";
    chk.hidden=true;rst.hidden=false;return ok;}
  chk.addEventListener("click",function(){var sel=inputs().filter(function(i){return i.checked;}).map(function(i){return i.value;});
    if(!sel.length){fb.hidden=false;fb.className="fb";fb.innerHTML="<p class=\"verdict\">Choose "+(q.multi?"at least one option":"an option")+" first.</p>";return;}
    var ok=show(sel);S.ans[q.id]={sel:sel,done:true,ok:ok};save();updateMeter();buildToc(current);});
  rst.addEventListener("click",function(){delete S.ans[q.id];save();inputs().forEach(function(i){i.disabled=false;i.checked=false;i.closest(".opt").classList.remove("correct","wrong");});
    fb.hidden=true;chk.hidden=false;rst.hidden=true;updateMeter();buildToc(current);inputs()[0].focus();});
  var saved=S.ans[q.id];if(saved&&saved.done)show(saved.sel);
  return wrap;}

/* Flashcards */
function renderTerms(box){
  var terms=DATA.terms.slice().sort(function(a,b){return a.t.localeCompare(b.t);});
  var mode="all",i=0,flipped=false;
  box.innerHTML='<p>Tap or press Enter on the card to flip it. Mark terms you are still learning to practise them separately.</p>'+
   '<div class="deck-controls" role="group" aria-label="Deck filter"><button type="button" class="btn small" data-mode="all" aria-pressed="true">All</button><button type="button" class="btn small" data-mode="learning" aria-pressed="false">Still learning</button><span class="deck-count" aria-live="polite"></span></div>'+
   '<button type="button" class="card" aria-live="polite"></button>'+
   '<div class="deck-controls"><button type="button" class="btn small prv">← Previous</button><button type="button" class="btn small mark"></button><button type="button" class="btn small nxt">Next →</button></div>'+
   '<p><button type="button" class="btn small listbtn" aria-expanded="false" aria-controls="termList">Show all terms as a list</button></p><dl class="term-list" id="termList" hidden></dl>';
  var card=box.querySelector(".card"),count=box.querySelector(".deck-count"),markB=box.querySelector(".mark");
  function list(){return mode==="all"?terms:terms.filter(function(t){return S.learning[t.t];});}
  function draw(){var L=list();if(!L.length){card.innerHTML='<span class="def">No terms marked as still learning yet.</span>';count.textContent="0 of 0";markB.hidden=true;return;}
    markB.hidden=false;if(i>=L.length)i=0;var t=L[i];
    card.innerHTML=flipped?'<span class="face-label">Definition</span><span class="def">'+t.d+'</span>':'<span class="face-label">Term</span><span class="term">'+t.t+'</span>';
    card.setAttribute("aria-label",(flipped?"Definition of "+t.t+": "+t.d:"Term: "+t.t)+". Activate to flip.");
    count.textContent=(i+1)+" of "+L.length;markB.textContent=S.learning[t.t]?"✓ Got it now":"Still learning";}
  card.addEventListener("click",function(){flipped=!flipped;draw();});
  box.querySelector(".prv").addEventListener("click",function(){var L=list();if(!L.length)return;i=(i-1+L.length)%L.length;flipped=false;draw();});
  box.querySelector(".nxt").addEventListener("click",function(){var L=list();if(!L.length)return;i=(i+1)%L.length;flipped=false;draw();});
  markB.addEventListener("click",function(){var L=list();var t=L[i];if(!t)return;if(S.learning[t.t])delete S.learning[t.t];else S.learning[t.t]=1;save();draw();});
  Array.prototype.forEach.call(box.querySelectorAll("[data-mode]"),function(b){b.addEventListener("click",function(){mode=b.getAttribute("data-mode");i=0;flipped=false;
    Array.prototype.forEach.call(box.querySelectorAll("[data-mode]"),function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});draw();});});
  var lb=box.querySelector(".listbtn"),dl=box.querySelector("#termList");
  dl.innerHTML=terms.map(function(t){return "<dt>"+t.t+"</dt><dd>"+t.d+"</dd>";}).join("");
  lb.addEventListener("click",function(){var o=dl.hidden;dl.hidden=!o;lb.setAttribute("aria-expanded",o?"true":"false");lb.textContent=o?"Hide the term list":"Show all terms as a list";});
  draw();}

/* Home and About */
function homeHtml(){var ch=P.filter(function(p){return group(p)==="Chapter"&&p.id!=="home";});
  return '<div class="home-hero"><p class="kicker">Chapter '+M.chapter+'</p><h1 tabindex="-1">'+M.title+'</h1><p class="lead">'+M.book+'</p><p>'+M.author+' · '+M.version+'</p>'+
  '<p>This chapter explains how alcohol, opioids, stimulants, nicotine, and cannabis change the body and brain, and what RPNs and RNs do when clients who use substances are in hospital: predicting and treating withdrawal, responding to toxicity, starting or continuing opioid agonist treatment, and planning a safer discharge.</p>'+
  '<div class="home-actions"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#case-1">Anchor case</a><a class="btn" href="#terms">Key terms</a></div></div>'+
  '<h2 id="in-this-chapter">In this chapter</h2><ol class="in-this-chapter">'+ch.map(function(p){return '<li><a href="#'+p.id+'">'+p.title+"</a></li>";}).join("")+"</ol>"+
  '<h2 id="study-tools">Study tools</h2><ul class="in-this-chapter">'+P.filter(function(p){return group(p)==="Study";}).map(function(p){return '<li><a href="#'+p.id+'">'+p.title+"</a></li>";}).join("")+"</ul>"+
  '<p>Your reading progress and answers are saved in this browser only. Questions marked <strong>RN complexity</strong> extend beyond entry-level RPN practice.</p>';}
function aboutHtml(){ return DATA.pages.filter(function(p){return p.kind==="about";})[0].html; }

/* Highlight search terms */
function highlight(term){if(!term)return;var rx=new RegExp("("+term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")","gi");
  var w=document.createTreeWalker(main,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode&&!/^(SCRIPT|STYLE|MARK|BUTTON|INPUT)$/.test(n.parentNode.nodeName)&&rx.test(n.nodeValue)?1:2;}}),nodes=[],n;
  while((n=w.nextNode()))nodes.push(n);var first=null;
  nodes.forEach(function(t){var f=document.createDocumentFragment(),parts=t.nodeValue.split(rx);parts.forEach(function(s,k){if(k%2){var m=document.createElement("mark");m.textContent=s;f.appendChild(m);if(!first)first=m;}else if(s)f.appendChild(document.createTextNode(s));});t.parentNode.replaceChild(f,t);});
  if(first)first.scrollIntoView({block:"center"});}

/* Router */
var current=null,pendingHL=null;
function render(){
  var h=decodeURIComponent(location.hash.slice(1))||"home",target=null,pid=h;
  if(!P.some(function(p){return p.id===h;})){pid=ANCH[h]||"home";target=h;}
  var p=P.filter(function(x){return x.id===pid;})[0];current=p.id;
  var html="";
  if(p.kind==="home")html=homeHtml();
  else{html='<p class="kicker">Chapter '+M.chapter+" · "+M.title+'</p><h1 tabindex="-1">'+p.title+"</h1>";
    if(p.kind==="about")html+=aboutHtml();else html+=(p.html||"");}
  main.innerHTML='<article class="page">'+html+'<div id="dyn"></div><nav class="pager" aria-label="Previous and next page"></nav></article>';
  var dyn=$("#dyn");
  if(p.kind==="terms")renderTerms(dyn);
  if(p.kind==="case"){dyn.innerHTML=p.case;Array.prototype.forEach.call(dyn.querySelectorAll("[data-qs]"),function(slot){slot.getAttribute("data-qs").split(",").forEach(function(id){if(QM[id])slot.appendChild(qBlock(QM[id]));});});}
  if(p.kind==="questions"){(p.qids||[]).forEach(function(id){if(QM[id])dyn.appendChild(qBlock(QM[id]));});}
  var i=P.indexOf(p),pg=$(".pager"),ph="";
  if(i>0)ph+='<a class="pg prev" href="#'+P[i-1].id+'"><small>← Previous</small><b>'+P[i-1].title+"</b></a>";
  if(i<P.length-1)ph+='<a class="pg next" href="#'+P[i+1].id+'"><small>Next →</small><b>'+P[i+1].title+"</b></a>";
  pg.innerHTML=ph;
  S.read[p.id]=1;save();buildToc(p.id);updateMeter();closeMenu();
  document.title=p.title+" · Chapter "+M.chapter+": "+M.title+" · "+M.book;
  if(target&&document.getElementById(target)){document.getElementById(target).scrollIntoView();}
  else{window.scrollTo(0,0);var h1=main.querySelector("h1");if(h1&&render.count++)h1.focus({preventScroll:true});}
  if(pendingHL){highlight(pendingHL);pendingHL=null;}
}
render.count=0;
window.addEventListener("hashchange",render);

/* Search */
var q=$("#q"),res=$("#searchResults");
function esc(s){return s.replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
q.addEventListener("input",function(){var v=q.value.trim();if(v.length<2){res.innerHTML="";return;}var lv=v.toLowerCase(),out=[];
  INDEX.forEach(function(it){var t=it.text,ix=t.toLowerCase().indexOf(lv);if(ix>-1||it.title.toLowerCase().indexOf(lv)>-1){var s=Math.max(0,ix-50),snip=ix>-1?t.substr(s,v.length+110):"";
    var hl=esc(snip).replace(new RegExp(esc(v).replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi"),function(m){return "<mark>"+m+"</mark>";});
    var n=(t.toLowerCase().split(lv).length-1);out.push('<li><button type="button" data-id="'+it.id+'"><b>'+esc(it.title)+" ("+n+")</b><span class=\"snip\">"+(s>0?"…":"")+hl+"…</span></button></li>");}});
  res.innerHTML=out.length?out.join(""):'<li class="snip">No matches.</li>';});
res.addEventListener("click",function(e){var b=e.target.closest("button[data-id]");if(!b)return;pendingHL=q.value.trim();var id=b.getAttribute("data-id");
  if(location.hash==="#"+id)render();else location.hash=id;});

render();
})();
