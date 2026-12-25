
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta, P=D.pages, QS={}, LET="abcdefghij";
D.questions.forEach(function(q){QS[q.id]=q;});
var byId={}; P.forEach(function(p,i){p.i=i;byId[p.id]=p;});

/* ---------- storage (always guarded) ---------- */
var S={read:{},ans:{},learn:{},theme:"auto"};
try{var raw=localStorage.getItem(M.store);if(raw){var o=JSON.parse(raw);for(var k in o){S[k]=o[k];}}}catch(e){}
function save(){try{localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}

/* ---------- helpers ---------- */
function el(tag,attrs,html){var e=document.createElement(tag);if(attrs){for(var a in attrs){if(a==="class")e.className=attrs[a];else e.setAttribute(a,attrs[a]);}}if(html!=null)e.innerHTML=html;return e;}
function strip(h){var d=document.createElement("div");d.innerHTML=h||"";return (d.textContent||"").replace(/\s+/g," ").trim();}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function group(p){if(/^(terms|case-|practice-)/.test(p.id))return "Study";if(p.id==="references"||p.id==="about")return "Back matter";return "Chapter";}
function qPages(){return P.filter(function(p){return p.qids&&p.qids.length;});}
function score(p){var c=0;(p.qids||[]).forEach(function(id){if(S.ans[id]&&S.ans[id].ok)c++;});return c;}

/* ---------- static text ---------- */
var chLabel="Chapter "+M.chapter+": "+M.title;
document.title=chLabel+" | "+M.book;
document.getElementById("hdrBook").textContent=M.book;
document.getElementById("sideBook").textContent=M.book;
document.getElementById("sideCh").textContent=chLabel;

/* ---------- theme ---------- */
var themeBtn=document.getElementById("themeBtn");
function applyTheme(){var r=document.documentElement;if(S.theme==="auto")r.removeAttribute("data-theme");else r.setAttribute("data-theme",S.theme);themeBtn.textContent="Theme: "+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);}
themeBtn.addEventListener("click",function(){S.theme={auto:"light",light:"dark",dark:"auto"}[S.theme]||"auto";save();applyTheme();});
applyTheme();

/* ---------- menu ---------- */
var side=document.getElementById("side"),menuBtn=document.getElementById("menuBtn");
menuBtn.addEventListener("click",function(){var open=side.classList.toggle("open");menuBtn.setAttribute("aria-expanded",open?"true":"false");if(open){var c=side.querySelector('[aria-current="page"]');(c||side.querySelector("a")).focus();}});
function closeMenu(){side.classList.remove("open");menuBtn.setAttribute("aria-expanded","false");}
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&side.classList.contains("open")){closeMenu();menuBtn.focus();}});

/* ---------- TOC ---------- */
var toc=document.getElementById("toc");
function buildToc(cur){
  toc.innerHTML="";var groups={};var order=["Chapter","Study","Back matter"];
  P.forEach(function(p){var g=group(p);(groups[g]=groups[g]||[]).push(p);});
  order.forEach(function(g){if(!groups[g])return;var h=el("h2",null,g);var ul=el("ul");
    groups[g].forEach(function(p){var li=el("li");var a=el("a",{href:"#"+p.id});a.appendChild(el("span",null,esc(p.title)));
      var st="";if(p.qids&&p.qids.length){var done=p.qids.filter(function(id){return S.ans[id];}).length;if(done)st=score(p)+"/"+p.qids.length;}else if(S.read[p.id])st="✓";
      if(st){var s=el("span",{class:"st"},st);s.setAttribute("aria-label",p.qids&&p.qids.length?st+" correct":"read");a.appendChild(s);}
      if(p.id===cur)a.setAttribute("aria-current","page");li.appendChild(a);ul.appendChild(li);});
    toc.appendChild(h);toc.appendChild(ul);});
}
function meter(){
  var n=P.length,r=P.filter(function(p){return S.read[p.id];}).length;
  var tq=D.questions.length,c=D.questions.filter(function(q){return S.ans[q.id]&&S.ans[q.id].ok;}).length;
  document.getElementById("meterText").textContent=r+" of "+n+" pages read · "+c+" of "+tq+" questions correct";
  document.getElementById("meterFill").style.width=Math.round(100*(r/n))+"%";
}

/* ---------- questions ---------- */
function sameSet(a,b){if(a.length!==b.length)return false;var x=a.slice().sort().join(),y=b.slice().sort().join();return x===y;}
function renderQ(q,onChange){
  var card=el("section",{class:"qcard",id:"q-"+q.id,"aria-labelledby":"lg-"+q.id});
  var fs=el("fieldset");var lg=el("legend",{id:"lg-"+q.id});
  lg.innerHTML='<span class="qn">Q'+q.n+'.</span>'+q.stem+' <span class="badge'+(q.tag==="RN"?" rn":"")+'">'+esc(q.tag)+'</span>'+(q.level?' <span class="badge lvl">'+esc(q.level)+'</span>':"");
  fs.appendChild(lg);
  var type=q.multi?"checkbox":"radio";var labels=[];
  q.opts.forEach(function(o,i){var L=LET[i];var id=q.id+"-"+L;var lab=el("label",{class:"opt",for:id});
    var inp=el("input",{type:type,name:q.id,id:id,value:L});lab.appendChild(inp);lab.appendChild(el("span",{class:"lt","aria-hidden":"true"},L.toUpperCase()+"."));lab.appendChild(el("span",null,o));fs.appendChild(lab);labels.push(lab);});
  card.appendChild(fs);
  var act=el("div",{class:"qactions"});var chk=el("button",{type:"button",class:"btn"},"Check answer");var rst=el("button",{type:"button",class:"btn alt"},"Try again");rst.hidden=true;
  act.appendChild(chk);act.appendChild(rst);card.appendChild(act);
  var fb=el("div",{class:"fb","aria-live":"polite"});fb.hidden=true;card.appendChild(fb);
  function sel(){return Array.prototype.filter.call(fs.querySelectorAll("input"),function(i){return i.checked;}).map(function(i){return i.value;});}
  function show(s){
    var ok=sameSet(s,q.ans);
    labels.forEach(function(lab,i){var L=LET[i];lab.classList.remove("right","wrong");lab.querySelector("input").checked=s.indexOf(L)>-1;lab.querySelector("input").disabled=true;
      if(q.ans.indexOf(L)>-1)lab.classList.add("right");else if(s.indexOf(L)>-1)lab.classList.add("wrong");});
    fb.className="fb "+(ok?"ok":"no");fb.hidden=false;
    fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+' Answer: '+q.ans.map(function(a){return a.toUpperCase();}).join(", ")+'</p><p>'+q.rat+'</p>';
    chk.hidden=true;rst.hidden=false;
  }
  chk.addEventListener("click",function(){var s=sel();if(!s.length){fb.className="fb";fb.hidden=false;fb.innerHTML="<p>Choose an answer first.</p>";return;}
    S.ans[q.id]={sel:s,ok:sameSet(s,q.ans)};save();show(s);if(onChange)onChange();});
  rst.addEventListener("click",function(){delete S.ans[q.id];save();labels.forEach(function(lab){lab.classList.remove("right","wrong");var i=lab.querySelector("input");i.checked=false;i.disabled=false;});fb.hidden=true;chk.hidden=false;rst.hidden=true;if(onChange)onChange();labels[0].querySelector("input").focus();});
  if(S.ans[q.id])show(S.ans[q.id].sel);
  return card;
}

/* ---------- page renderers ---------- */
function renderHome(box){
  var h='<div class="hero"><p class="eyebrow">'+esc(M.book)+'</p><h1>Chapter '+esc(M.chapter)+': '+esc(M.title)+'</h1><p class="by">'+esc(M.author)+' · '+esc(M.org)+' · '+esc(M.version)+'</p>'+
    '<div class="btnrow"><a class="btn" href="#outcomes">Start reading</a><a class="btn alt" href="#case-1">Go to the anchor case</a><a class="btn alt" href="#terms">Key terms</a></div></div>';
  h+='<p>This chapter explains how the body controls blood pressure, what goes wrong in primary and secondary hypertension, how high pressure damages the heart, brain, kidneys, eyes and arteries, and how nurses measure, monitor, treat and teach. Content is aligned with current Canadian guidelines and with CNO entry-to-practice competencies for RNs and RPNs.</p>';
  h+='<p>Your reading progress and answers are saved in this browser only. Boxes marked <strong>Going Deeper</strong> are required for RN students and optional for PN students; questions tagged <span class="badge rn">RN</span> reach RN-level complexity.</p>';
  h+='<h2>In this chapter</h2><ul class="cards">';
  P.forEach(function(p){if(p.id==="home")return;var t=strip((p.html||p.case||"").replace(/<h2[^>]*>[\s\S]*?<\/h2>/,"")).slice(0,110);h+='<li><a href="#'+p.id+'"><strong>'+esc(p.title)+'</strong>'+(t?esc(t)+(t.length>=110?"…":""):(p.kind==="terms"?"Flashcards and glossary":"About this book"))+'</a></li>';});
  box.innerHTML=h+"</ul>";
}
function renderTerms(box){
  var terms=D.terms.slice().sort(function(a,b){return a.t.localeCompare(b.t);});
  box.innerHTML='<h2>Key Terms</h2><p>Use the flashcards to test yourself. Select a card (or press Enter or Space) to flip it. Mark terms you are still learning to review them on their own.</p>';
  var filt=el("div",{class:"fc-filter",role:"group","aria-label":"Which cards to show"});
  var bAll=el("button",{type:"button",class:"btn alt","aria-pressed":"true"},"All");var bL=el("button",{type:"button",class:"btn alt","aria-pressed":"false"},"Still learning");
  filt.appendChild(bAll);filt.appendChild(bL);box.appendChild(filt);
  var card=el("button",{type:"button",class:"flash","aria-live":"polite"});box.appendChild(card);
  var count=el("p",{class:"fc-count"});box.appendChild(count);
  var nav=el("div",{class:"fc-nav"});var prev=el("button",{type:"button",class:"btn alt"},"← Previous");var mark=el("button",{type:"button",class:"btn alt"},"");var got=el("button",{type:"button",class:"btn alt"},"Got it");var next=el("button",{type:"button",class:"btn"},"Next →");
  [prev,mark,got,next].forEach(function(b){nav.appendChild(b);});box.appendChild(nav);
  var only=false,idx=0,flipped=false;
  function list(){return only?terms.filter(function(t){return S.learn[t.t];}):terms;}
  function draw(){var L=list();if(!L.length){card.innerHTML='<span class="def">No cards marked “Still learning” yet.</span>';count.textContent="";mark.hidden=got.hidden=true;return;}
    mark.hidden=got.hidden=false;if(idx>=L.length)idx=0;var t=L[idx];
    card.innerHTML=flipped?'<span class="side-lbl">Definition</span><span class="def">'+esc(t.d)+'</span>':'<span class="side-lbl">Term</span><span class="term">'+esc(t.t)+'</span>';
    card.setAttribute("aria-label",(flipped?"Definition: "+t.d:"Term: "+t.t)+". Select to flip.");
    count.textContent="Card "+(idx+1)+" of "+L.length+(S.learn[t.t]?" · marked still learning":"");
    mark.textContent=S.learn[t.t]?"Unmark":"Still learning";}
  card.addEventListener("click",function(){flipped=!flipped;draw();});
  next.addEventListener("click",function(){idx=(idx+1)%Math.max(1,list().length);flipped=false;draw();});
  prev.addEventListener("click",function(){var n=Math.max(1,list().length);idx=(idx-1+n)%n;flipped=false;draw();});
  mark.addEventListener("click",function(){var t=list()[idx];if(!t)return;if(S.learn[t.t])delete S.learn[t.t];else S.learn[t.t]=1;save();draw();});
  got.addEventListener("click",function(){var t=list()[idx];if(t&&S.learn[t.t]){delete S.learn[t.t];save();}idx=(idx+1)%Math.max(1,list().length);flipped=false;draw();});
  function setF(v){only=v;idx=0;flipped=false;bAll.setAttribute("aria-pressed",v?"false":"true");bL.setAttribute("aria-pressed",v?"true":"false");draw();}
  bAll.addEventListener("click",function(){setF(false);});bL.addEventListener("click",function(){setF(true);});
  draw();
  box.appendChild(el("h3",null,"Glossary"));var dl=el("dl",{class:"gloss"});
  terms.forEach(function(t){dl.appendChild(el("dt",null,esc(t.t)));dl.appendChild(el("dd",null,esc(t.d)));});box.appendChild(dl);
}
function renderQuestions(box,p){
  box.innerHTML="<h2>"+esc(p.title)+"</h2>";
  var line=el("p",{class:"scoreline","aria-live":"polite"});
  function upd(){var done=p.qids.filter(function(id){return S.ans[id];}).length;line.textContent="Score: "+score(p)+" of "+p.qids.length+" correct ("+done+" answered)";buildToc(p.id);meter();}
  box.appendChild(line);
  var body=el("div");body.innerHTML=p.case||p.html||"";box.appendChild(body);
  var placed={};
  Array.prototype.forEach.call(body.querySelectorAll(".qslot"),function(slot){(slot.getAttribute("data-q")||"").split(",").forEach(function(id){id=id.trim();if(QS[id]){slot.appendChild(renderQ(QS[id],upd));placed[id]=1;}});});
  p.qids.forEach(function(id){if(!placed[id]&&QS[id])box.appendChild(renderQ(QS[id],upd));});
  upd();
}
function renderAbout(box){ box.innerHTML=D.pages.filter(function(p){return p.kind==="about";})[0].html; }

/* ---------- router ---------- */
var pageBox=document.getElementById("page"),pager=document.getElementById("pager"),mainEl=document.getElementById("main");
var pendingMark="";
function go(){
  var id=decodeURIComponent((location.hash||"#home").slice(1));var p=byId[id];
  if(!p){var t=document.getElementById(id);if(t&&pageBox.contains(t)){t.scrollIntoView();return;}p=byId.home;}
  pageBox.innerHTML="";
  var crumb=el("p",{class:"crumb"},esc(chLabel)+" · "+esc(group(p)));
  var box=el("div");
  if(p.kind==="home")renderHome(box);
  else if(p.kind==="terms")renderTerms(box);
  else if(p.kind==="case"||p.kind==="questions")renderQuestions(box,p);
  else if(p.kind==="about")renderAbout(box);
  else box.innerHTML=p.html;
  if(p.kind!=="home")pageBox.appendChild(crumb);
  pageBox.appendChild(box);
  S.read[p.id]=1;save();
  var prev=P[p.i-1],next=P[p.i+1];pager.innerHTML=(prev?'<a href="#'+prev.id+'" rel="prev"><small>Previous</small>'+esc(prev.title)+'</a>':'<span></span>')+(next?'<a href="#'+next.id+'" rel="next"><small>Next</small>'+esc(next.title)+'</a>':'');
  buildToc(p.id);meter();closeMenu();
  document.title=p.title+" | "+chLabel;
  if(pendingMark){highlight(pageBox,pendingMark);var m=pageBox.querySelector("mark");if(m)m.scrollIntoView({block:"center"});pendingMark="";}
  else window.scrollTo(0,0);
  mainEl.focus({preventScroll:true});
}
window.addEventListener("hashchange",go);

/* ---------- search ---------- */
var IDX=P.map(function(p){var txt=strip(p.html)+" "+strip(p.case||"");
  if(p.qids)txt+=" "+p.qids.map(function(id){var q=QS[id];return q?strip(q.stem)+" "+q.opts.map(strip).join(" ")+" "+strip(q.rat):"";}).join(" ");
  if(p.kind==="terms")txt+=" "+D.terms.map(function(t){return t.t+" "+t.d;}).join(" ");
  return {p:p,t:txt};});
var qIn=document.getElementById("q"),res=document.getElementById("results");
function rxEsc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,"\\$&");}
qIn.addEventListener("input",function(){
  var v=qIn.value.trim();res.innerHTML="";if(v.length<2)return;
  var rx=new RegExp(rxEsc(v),"i"),n=0;
  IDX.forEach(function(it){var m=it.t.search(rx);if(m<0)return;n++;
    var s=Math.max(0,m-40),snip=it.t.slice(s,m+v.length+60);
    var li=el("li");var a=el("a",{href:"#"+it.p.id});
    a.innerHTML="<strong>"+esc(it.p.title)+"</strong>"+(s>0?"…":"")+esc(snip).replace(new RegExp(rxEsc(esc(v)),"ig"),function(x){return "<mark>"+x+"</mark>";})+"…";
    a.addEventListener("click",function(e){pendingMark=v;if(location.hash==="#"+it.p.id){e.preventDefault();go();}});
    li.appendChild(a);res.appendChild(li);});
  if(!n)res.appendChild(el("li",null,'<span class="note">No matches.</span>'));
});
function highlight(root,term){
  var rx=new RegExp(rxEsc(term),"ig"),rt=new RegExp(rxEsc(term),"i");var walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode&&/^(SCRIPT|STYLE|MARK|INPUT|BUTTON)$/.test(n.parentNode.nodeName)?NodeFilter.FILTER_REJECT:(rt.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_SKIP);}});
  var nodes=[];while(walker.nextNode())nodes.push(walker.currentNode);
  nodes.forEach(function(n){rx.lastIndex=0;var f=document.createDocumentFragment(),last=0,m,s=n.nodeValue;
    while((m=rx.exec(s))){f.appendChild(document.createTextNode(s.slice(last,m.index)));var mk=document.createElement("mark");mk.textContent=m[0];f.appendChild(mk);last=m.index+m[0].length;}
    f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n);});
}

go();
})();
