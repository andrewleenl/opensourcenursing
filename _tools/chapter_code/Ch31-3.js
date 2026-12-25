
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta, P=D.pages, Q={}, LETTERS="abcdefgh";
D.questions.forEach(function(q){Q[q.id]=q;});
var store={read:{},ans:{},learn:{}};
function load(){try{var s=localStorage.getItem(M.store);if(s){var o=JSON.parse(s);store.read=o.read||{};store.ans=o.ans||{};store.learn=o.learn||{};}}catch(e){}}
function save(){try{localStorage.setItem(M.store,JSON.stringify(store));}catch(e){}}
function getPref(){try{return localStorage.getItem("osn-theme")||"auto";}catch(e){return "auto";}}
function setPref(v){try{localStorage.setItem("osn-theme",v);}catch(e){}}
load();
var main=document.getElementById("main");
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c];});}
function strip(h){var d=document.createElement("div");d.innerHTML=h;return (d.textContent||"").replace(/\s+/g," ");}
function group(p){if(p.kind==="terms"||p.kind==="case"||p.kind==="questions")return "Study";if(p.id==="references"||p.id==="about")return "Back matter";return "Chapter";}
function qScore(p){var c=0,n=(p.qids||[]).length;(p.qids||[]).forEach(function(id){var a=store.ans[id];if(a&&a.correct)c++;});return {c:c,n:n};}
function pageById(id){for(var i=0;i<P.length;i++)if(P[i].id===id)return P[i];return null;}
function idxOf(id){for(var i=0;i<P.length;i++)if(P[i].id===id)return i;return -1;}
document.getElementById("sideBook").textContent=M.book;
document.getElementById("sideChap").textContent="Chapter "+M.chapter+": "+M.title;
document.title="Chapter "+M.chapter+": "+M.title+" | "+M.book;
function renderTOC(cur){
  var groups={"Chapter":[],"Study":[],"Back matter":[]};
  P.forEach(function(p){groups[group(p)].push(p);});
  var h="";
  Object.keys(groups).forEach(function(g){
    h+="<h2>"+g+"</h2><ul>";
    groups[g].forEach(function(p){
      var st="";
      if(p.qids&&p.qids.length){var s=qScore(p);st=s.c+"/"+s.n;}
      else if(store.read[p.id])st="✓";
      h+="<li><a href=\"#"+p.id+"\""+(p.id===cur?" aria-current=\"page\"":"")+"><span>"+esc(p.title)+"</span><span class=\"st\" aria-label=\""+(st==="✓"?"read":(st?"score "+st:""))+"\">"+st+"</span></a></li>";
    });
    h+="</ul>";
  });
  document.getElementById("toc").innerHTML=h;
}
function renderMeter(){
  var readable=P.filter(function(p){return !(p.qids&&p.qids.length);});
  var r=readable.filter(function(p){return store.read[p.id];}).length;
  var total=D.questions.length, c=0;
  D.questions.forEach(function(q){var a=store.ans[q.id];if(a&&a.correct)c++;});
  document.getElementById("meterText").textContent=r+" of "+readable.length+" pages read · "+c+" of "+total+" questions correct";
  document.getElementById("barFill").style.width=Math.round(100*(r+c)/(readable.length+total))+"%";
}
function qHTML(q){
  var name="opt-"+q.id, type=q.multi?"checkbox":"radio", a=store.ans[q.id];
  var h="<div class=\"q\" id=\"box-"+q.id+"\"><div class=\"q-head\"><strong>Question "+q.n+"</strong><span class=\"pill"+(q.tag==="RN"?" rn":"")+"\">"+esc(q.tag)+"</span><span class=\"pill\">"+esc(q.level)+"</span>"+(q.multi?"<span class=\"pill\">Select all that apply</span>":"")+"</div>";
  h+="<fieldset><legend>"+q.stem+"</legend>";
  q.opts.forEach(function(o,i){var L=LETTERS[i];var checked=a&&a.sel.indexOf(L)>-1?" checked":"";
    h+="<label class=\"opt\" data-l=\""+L+"\"><input type=\""+type+"\" name=\""+name+"\" value=\""+L+"\""+checked+"><span class=\"letter\">"+L.toUpperCase()+".</span><span>"+o+"</span></label>";});
  h+="</fieldset><div class=\"q-actions\"><button class=\"btn\" type=\"button\" data-check=\""+q.id+"\">Check answer</button><button class=\"btn secondary\" type=\"button\" data-reset=\""+q.id+"\">Try again</button></div><div class=\"fb\" id=\"fb-"+q.id+"\" aria-live=\"polite\"></div></div>";
  return h;
}
function showFeedback(q){
  var a=store.ans[q.id], box=document.getElementById("box-"+q.id); if(!box)return;
  var fb=document.getElementById("fb-"+q.id);
  box.querySelectorAll(".opt").forEach(function(l){l.classList.remove("correct","wrong");});
  if(!a){fb.innerHTML="";return;}
  box.querySelectorAll(".opt").forEach(function(l){var L=l.getAttribute("data-l");
    if(q.ans.indexOf(L)>-1)l.classList.add("correct");else if(a.sel.indexOf(L)>-1)l.classList.add("wrong");});
  var key=q.ans.map(function(x){return x.toUpperCase();}).join(", ");
  fb.innerHTML="<div class=\"feedback "+(a.correct?"ok":"no")+"\"><p class=\"verdict\">"+(a.correct?"Correct.":"Not quite. Correct answer: "+key+".")+"</p><div>"+q.rat+"</div></div>";
}
function bindQuestions(){
  main.querySelectorAll("[data-check]").forEach(function(b){b.addEventListener("click",function(){
    var q=Q[b.getAttribute("data-check")];var sel=[];
    document.querySelectorAll("input[name=\"opt-"+q.id+"\"]:checked").forEach(function(i){sel.push(i.value);});
    if(!sel.length){document.getElementById("fb-"+q.id).innerHTML="<div class=\"feedback\"><p class=\"verdict\">Choose an answer first.</p></div>";return;}
    sel.sort();var ok=sel.join(",")===q.ans.slice().sort().join(",");
    store.ans[q.id]={sel:sel,correct:ok};save();showFeedback(q);renderTOC(current);renderMeter();});});
  main.querySelectorAll("[data-reset]").forEach(function(b){b.addEventListener("click",function(){
    var id=b.getAttribute("data-reset");delete store.ans[id];save();
    document.querySelectorAll("input[name=\"opt-"+id+"\"]").forEach(function(i){i.checked=false;});
    showFeedback(Q[id]);renderTOC(current);renderMeter();});});
  main.querySelectorAll(".q").forEach(function(box){var id=box.id.slice(4);if(store.ans[id])showFeedback(Q[id]);});
}
function homeHTML(){
  var h="<p class=\"kicker\">Chapter "+esc(M.chapter)+"</p><h1>"+esc(M.title)+"</h1>";
  h+="<div class=\"hero\"><p><em>"+esc(M.book)+"</em></p><p>"+esc(M.author)+"</p><p>"+esc(M.org)+" · "+esc(M.version)+" · "+esc(M.licence)+"</p></div>";
  h+="<p>This chapter is interactive. Read the sections in order, or use the menu to jump to any page. Your progress and answers are saved in this browser only.</p>";
  h+="<p><a class=\"btn\" href=\"#"+P[1].id+"\">Start reading</a></p><h2>In this chapter</h2><div class=\"cards\">";
  P.slice(1).forEach(function(p){var sub=p.kind==="case"?"Unfolding case":(p.kind==="questions"?"Practice questions":(p.kind==="terms"?"Flashcards":""));
    h+="<a href=\"#"+p.id+"\"><strong>"+esc(p.title)+"</strong>"+(sub?"<br><small>"+sub+"</small>":"")+"</a>";});
  return h+"</div>";
}
function aboutHTML(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
var fc={i:0,filter:"all",flipped:false};
function termList(){return fc.filter==="all"?D.terms:D.terms.filter(function(t){return store.learn[t.t];});}
function termsHTML(){
  var h="<h1>Key Terms</h1><p>Select the card, or press Space or Enter, to flip it. Mark terms you are still learning, then switch to <em>Still learning</em> to review only those.</p>";
  h+="<div class=\"fc-controls\" role=\"group\" aria-label=\"Card filter\"><button class=\"btn secondary\" type=\"button\" id=\"fcAll\" aria-pressed=\""+(fc.filter==="all")+"\">All</button><button class=\"btn secondary\" type=\"button\" id=\"fcLearn\" aria-pressed=\""+(fc.filter==="learn")+"\">Still learning</button><span class=\"fc-count\" id=\"fcCount\" aria-live=\"polite\"></span></div>";
  h+="<div id=\"fcWrap\"></div><div class=\"fc-controls\"><button class=\"btn secondary\" type=\"button\" id=\"fcPrev\">← Previous</button><button class=\"btn secondary\" type=\"button\" id=\"fcMark\"></button><button class=\"btn secondary\" type=\"button\" id=\"fcNext\">Next →</button></div>";
  h+="<details class=\"alllist\"><summary>Show all terms as a list</summary><dl class=\"term-list\">"+D.terms.map(function(t){return "<dt>"+esc(t.t)+"</dt><dd>"+esc(t.d)+"</dd>";}).join("")+"</dl></details>";
  return h;
}
function drawCard(){
  var L=termList(), wrap=document.getElementById("fcWrap"); if(!wrap)return;
  if(!L.length){wrap.innerHTML="<p>No cards marked as still learning. Switch to <em>All</em>.</p>";document.getElementById("fcCount").textContent="0 cards";document.getElementById("fcMark").style.display="none";return;}
  document.getElementById("fcMark").style.display="";
  if(fc.i>=L.length)fc.i=0; var t=L[fc.i];
  wrap.innerHTML="<button class=\"flashcard\" id=\"card\" type=\"button\" aria-label=\""+(fc.flipped?"Definition of "+esc(t.t)+". Select to show the term.":"Term: "+esc(t.t)+". Select to show the definition.")+"\">"+(fc.flipped?"<span class=\"def\">"+esc(t.d)+"</span>":"<span class=\"term\">"+esc(t.t)+"</span>")+"</button>";
  document.getElementById("card").addEventListener("click",function(){fc.flipped=!fc.flipped;drawCard();document.getElementById("card").focus();});
  document.getElementById("fcCount").textContent="Card "+(fc.i+1)+" of "+L.length;
  document.getElementById("fcMark").textContent=store.learn[t.t]?"Got it (remove from Still learning)":"Mark as still learning";
}
function bindTerms(){
  document.getElementById("fcAll").onclick=function(){fc.filter="all";fc.i=0;fc.flipped=false;render();};
  document.getElementById("fcLearn").onclick=function(){fc.filter="learn";fc.i=0;fc.flipped=false;render();};
  document.getElementById("fcPrev").onclick=function(){var n=termList().length;if(n){fc.i=(fc.i-1+n)%n;fc.flipped=false;drawCard();}};
  document.getElementById("fcNext").onclick=function(){var n=termList().length;if(n){fc.i=(fc.i+1)%n;fc.flipped=false;drawCard();}};
  document.getElementById("fcMark").onclick=function(){var L=termList();if(!L.length)return;var t=L[fc.i];if(store.learn[t.t])delete store.learn[t.t];else store.learn[t.t]=1;save();if(fc.filter==="learn"){fc.flipped=false;}drawCard();};
  drawCard();
}
function caseHTML(p){
  var wrap=document.createElement("div");wrap.innerHTML=p.case||"";
  var placed={};
  wrap.querySelectorAll(".q-slot").forEach(function(s){var id=s.getAttribute("data-q");if(Q[id]){s.outerHTML=qHTML(Q[id]);placed[id]=1;}});
  var rest=(p.qids||[]).filter(function(id){return !placed[id]&&Q[id];}).map(function(id){return qHTML(Q[id]);}).join("");
  return "<h1>"+esc(p.title)+"</h1>"+(p.html||"")+"<div class=\"case-text\">"+wrap.innerHTML+"</div>"+rest;
}
function questionsHTML(p){return "<h1>"+esc(p.title)+"</h1>"+(p.html||"<p>Answer each question, then check your answer to see the rationale. Questions tagged RN reflect unstable or complex clients.</p>")+(p.qids||[]).map(function(id){return Q[id]?qHTML(Q[id]):"";}).join("");}
var current="home", highlight="";
function pager(i){var h="<nav class=\"pager\" aria-label=\"Page navigation\">";
  h+=i>0?"<a href=\"#"+P[i-1].id+"\">← "+esc(P[i-1].title)+"</a>":"<span></span>";
  h+=i<P.length-1?"<a href=\"#"+P[i+1].id+"\">"+esc(P[i+1].title)+" →</a>":"<span></span>";return h+"</nav>";}
function markText(root,term){
  if(!term)return; var re=new RegExp("("+term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")","gi");
  var walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),nodes=[],n;
  while((n=walker.nextNode())){if(n.parentNode&&!/^(SCRIPT|STYLE|MARK|BUTTON)$/.test(n.parentNode.nodeName)&&re.test(n.nodeValue))nodes.push(n);re.lastIndex=0;}
  var first=null;
  nodes.forEach(function(t){var span=document.createElement("span");span.innerHTML=esc(t.nodeValue).replace(re,"<mark>$1</mark>");t.parentNode.replaceChild(span,t);if(!first)first=span.querySelector("mark");});
  if(first)first.scrollIntoView({block:"center"});
}
function render(){
  var raw=decodeURIComponent((location.hash||"#home").slice(1));
  var p=pageById(raw), anchor=null;
  if(!p){ // inner anchor such as s31-3-meds
    for(var i=0;i<P.length;i++){if(P[i].html&&P[i].html.indexOf("id=\""+raw+"\"")>-1){p=P[i];anchor=raw;break;}}
    if(!p)p=P[0];
  }
  current=p.id; var i=idxOf(p.id), h="";
  if(p.kind==="home")h=homeHTML();
  else if(p.kind==="about")h=aboutHTML();
  else if(p.kind==="terms")h=termsHTML();
  else if(p.kind==="case")h=caseHTML(p);
  else if(p.kind==="questions")h=questionsHTML(p);
  else h="<h1>"+esc(p.title)+"</h1>"+p.html;
  main.innerHTML=h+pager(i);
  if(p.kind==="terms")bindTerms();
  if(p.qids&&p.qids.length)bindQuestions();
  if(!(p.qids&&p.qids.length)){store.read[p.id]=1;save();}
  renderTOC(current);renderMeter();
  document.body.classList.remove("nav-open");document.getElementById("menuBtn").setAttribute("aria-expanded","false");
  if(highlight){markText(main,highlight);highlight="";}
  else if(anchor){var el=document.getElementById(anchor);if(el)el.scrollIntoView();}
  else{window.scrollTo(0,0);main.focus({preventScroll:true});}
}
// search
var idx=P.map(function(p){var txt=p.kind==="case"?strip((p.html||"")+" "+(p.case||"")):strip(p.html||"");
  if(p.qids)p.qids.forEach(function(id){var q=Q[id];if(q)txt+=" "+strip(q.stem+" "+q.opts.join(" ")+" "+q.rat);});
  if(p.kind==="terms")D.terms.forEach(function(t){txt+=" "+t.t+" "+t.d;});
  return {p:p,t:txt};});
var qi=document.getElementById("q"), res=document.getElementById("results");
qi.addEventListener("input",function(){
  var v=qi.value.trim(); if(v.length<2){res.innerHTML="";return;}
  var lv=v.toLowerCase(), out=[];
  idx.forEach(function(o){var k=o.t.toLowerCase().indexOf(lv);if(k>-1){var count=o.t.toLowerCase().split(lv).length-1;
    var s=o.t.slice(Math.max(0,k-50),k+v.length+60);out.push({p:o.p,s:s,c:count});}});
  if(!out.length){res.innerHTML="<li>No matches.</li>";return;}
  var re=new RegExp("("+v.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")","gi");
  res.innerHTML=out.map(function(o){return "<li><a href=\"#"+o.p.id+"\" data-hl=\""+esc(v)+"\">"+esc(o.p.title)+"</a> <small>("+o.c+")</small><span class=\"snip\">…"+esc(o.s).replace(re,"<mark>$1</mark>")+"…</span></li>";}).join("");
});
res.addEventListener("click",function(e){var a=e.target.closest("a[data-hl]");if(a){highlight=a.getAttribute("data-hl");if(location.hash===a.getAttribute("href")){e.preventDefault();render();}}});
// theme
var themeBtn=document.getElementById("themeBtn");
function applyTheme(v){if(v==="auto")document.documentElement.removeAttribute("data-theme");else document.documentElement.setAttribute("data-theme",v);
  themeBtn.textContent="Theme: "+v.charAt(0).toUpperCase()+v.slice(1);themeBtn.setAttribute("aria-label","Theme: "+v+". Select to change.");}
applyTheme(getPref());
themeBtn.addEventListener("click",function(){var order=["auto","light","dark"],v=order[(order.indexOf(getPref())+1)%3];setPref(v);applyTheme(v);});
document.getElementById("menuBtn").addEventListener("click",function(){var o=document.body.classList.toggle("nav-open");this.setAttribute("aria-expanded",String(o));if(o){window.scrollTo(0,0);document.getElementById("q").focus({preventScroll:true});}});
window.addEventListener("hashchange",render);
render();
})();
