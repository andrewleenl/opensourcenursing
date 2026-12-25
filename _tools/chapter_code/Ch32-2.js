(function(){
"use strict";
var DATA=JSON.parse(document.getElementById("data").textContent);
var META=DATA.meta, PAGES=DATA.pages, QS={}, TERMS=DATA.terms;
DATA.questions.forEach(function(q){QS[q.id]=q;});
var KEY=META.store;
var state={read:{},ans:{},learn:{},theme:"auto"};
function load(){try{var s=localStorage.getItem(KEY);if(s){var o=JSON.parse(s);for(var k in o)state[k]=o[k];}}catch(e){}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){}}
load();

/* ---------- theme ---------- */
var themeBtn=document.getElementById("themeBtn");
function applyTheme(){
  var r=document.documentElement;
  if(state.theme==="light"||state.theme==="dark"){r.setAttribute("data-theme",state.theme);}else{r.removeAttribute("data-theme");}
  themeBtn.textContent="Theme: "+(state.theme==="auto"?"Auto":state.theme==="light"?"Light":"Dark");
}
themeBtn.addEventListener("click",function(){state.theme=state.theme==="auto"?"light":state.theme==="light"?"dark":"auto";save();applyTheme();});
applyTheme();

/* ---------- anchor index ---------- */
var anchorPage={};
PAGES.forEach(function(p){
  anchorPage[p.id]=p.id;
  var re=/\sid="([^"]+)"/g,m,src=(p.html||"")+(p.case||"");
  while((m=re.exec(src))){anchorPage[m[1]]=p.id;}
});
anchorPage["figure-credits"]="references";

/* ---------- helpers ---------- */
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function strip(h){var d=document.createElement("div");d.innerHTML=h;return (d.textContent||"").replace(/\s+/g," ");}
function pageIndex(id){for(var i=0;i<PAGES.length;i++)if(PAGES[i].id===id)return i;return 0;}
var GROUPS=[["Chapter",["home","outcomes","introduction","s32-1","s32-2","s32-3","s32-4","s32-5","s32-6","s32-7","s32-8","s32-9"]],["Study",["summary","terms","case-1","practice-2","case-3","practice-4"]],["Back matter",["references","about"]]];
function qPages(){return PAGES.filter(function(p){return p.qids&&p.qids.length;});}
function scoreFor(p){var c=0;p.qids.forEach(function(id){var a=state.ans[id];if(a&&a.ok)c++;});return c;}

/* ---------- sidebar ---------- */
var toc=document.getElementById("toc");
function renderToc(cur){
  var h="";
  GROUPS.forEach(function(g){
    h+="<h3>"+g[0]+"</h3><ul>";
    g[1].forEach(function(id){
      var p=PAGES[pageIndex(id)];
      var st="";
      if(p.qids&&p.qids.length){st=scoreFor(p)+"/"+p.qids.length;}
      else if(state.read[id]){st="✓";}
      h+="<li><a href=\"#"+id+"\""+(id===cur?" aria-current=\"page\"":"")+"><span>"+esc(p.title)+"</span><span class=\"st\""+(st==="✓"?" aria-label=\"read\"":"")+">"+st+"</span></a></li>";
    });
    h+="</ul>";
  });
  toc.innerHTML=h;
  var textPages=PAGES.filter(function(p){return !(p.qids&&p.qids.length);});
  var readN=textPages.filter(function(p){return state.read[p.id];}).length;
  var qTotal=DATA.questions.length, qOk=DATA.questions.filter(function(q){return state.ans[q.id]&&state.ans[q.id].ok;}).length;
  document.getElementById("meter").textContent=readN+" of "+textPages.length+" pages read · "+qOk+" of "+qTotal+" questions correct";
  document.getElementById("barfill").style.width=Math.round(100*(readN+qOk)/(textPages.length+qTotal))+"%";
}

/* ---------- search ---------- */
var INDEX=PAGES.map(function(p){
  var txt=p.title+" "+strip(p.html||"")+" "+strip(p.case||"");
  if(p.qids){p.qids.forEach(function(id){var q=QS[id];txt+=" "+strip(q.stem)+" "+q.opts.map(strip).join(" ");});}
  if(p.kind==="terms"){TERMS.forEach(function(t){txt+=" "+t.t+" "+t.d;});}
  return {id:p.id,title:p.title,txt:txt};
});
var qbox=document.getElementById("q"),results=document.getElementById("results"),currentQuery="";
qbox.addEventListener("input",function(){
  var v=qbox.value.trim();currentQuery=v;
  if(v.length<2){results.innerHTML="";highlight(document.getElementById("content"),"");return;}
  var lv=v.toLowerCase(),out="",n=0;
  INDEX.forEach(function(it){
    var i=it.txt.toLowerCase().indexOf(lv);
    if(i>-1&&n<12){n++;
      var s=it.txt.slice(Math.max(0,i-40),i+v.length+50);
      out+="<li><a href=\"#"+it.id+"\">"+esc(it.title)+"<span class=\"snip\">…"+esc(s)+"…</span></a></li>";
    }
  });
  results.innerHTML=out||"<li class=\"small\">No matches</li>";
  highlight(document.getElementById("content"),v);
});
function highlight(root,term){
  root.querySelectorAll("mark.hl").forEach(function(m){var t=document.createTextNode(m.textContent);m.parentNode.replaceChild(t,m);});
  root.normalize();
  if(!term||term.length<2)return;
  var lv=term.toLowerCase(),walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),nodes=[],n;
  while((n=walker.nextNode())){if(n.parentNode&&/^(SCRIPT|STYLE|TEXTAREA)$/.test(n.parentNode.nodeName))continue;if(n.nodeValue.toLowerCase().indexOf(lv)>-1)nodes.push(n);}
  nodes.forEach(function(node){
    var val=node.nodeValue,low=val.toLowerCase(),frag=document.createDocumentFragment(),pos=0,i;
    while((i=low.indexOf(lv,pos))>-1){frag.appendChild(document.createTextNode(val.slice(pos,i)));var m=document.createElement("mark");m.className="hl";m.textContent=val.slice(i,i+term.length);frag.appendChild(m);pos=i+term.length;}
    frag.appendChild(document.createTextNode(val.slice(pos)));node.parentNode.replaceChild(frag,node);
  });
}

/* ---------- renderers ---------- */
var content=document.getElementById("content");
function pager(i){
  var h="<nav class=\"pager\" aria-label=\"Page navigation\">";
  if(i>0){var p=PAGES[i-1];h+="<a class=\"prev\" href=\"#"+p.id+"\"><small>← Previous</small><b>"+esc(p.title)+"</b></a>";}else{h+="<span></span>";}
  if(i<PAGES.length-1){var n=PAGES[i+1];h+="<a class=\"next\" href=\"#"+n.id+"\"><small>Next →</small><b>"+esc(n.title)+"</b></a>";}
  return h+"</nav>";
}
function renderHome(){
  var list=PAGES.filter(function(p){return p.id!=="home";}).map(function(p){return "<li><a href=\"#"+p.id+"\">"+esc(p.title)+"</a></li>";}).join("");
  return "<div class=\"hero\"><p class=\"kicker\">"+esc(META.book)+"</p><h1 tabindex=\"-1\">Chapter "+esc(META.chapter)+": "+esc(META.title)+"</h1>"+
  "<p class=\"meta\">"+esc(META.author)+" · "+esc(META.org)+" · "+esc(META.version)+" · "+esc(META.licence)+"</p>"+
  "<p>This chapter covers traumatic brain injury, spinal cord injury, and the chronic neurological disorders nurses meet most often in acute, rehabilitation, and community care: multiple sclerosis, Parkinson disease, myasthenia gravis, amyotrophic lateral sclerosis, Huntington disease, and Alzheimer disease. It builds on Chapter 30 (Neurologic Assessment and Increased ICP) and Chapter 31 (Stroke).</p>"+
  "<div class=\"btn-row\"><a class=\"btn primary\" href=\"#outcomes\">Start reading</a><a class=\"btn\" href=\"#terms\">Key terms</a><a class=\"btn\" href=\"#case-1\">Anchor case</a></div></div>"+
  "<h2>In this chapter</h2><ul class=\"inchap\">"+list+"</ul>";
}
function renderQuestion(q){
  var a=state.ans[q.id],type=q.multi?"checkbox":"radio",L="abcdef";
  var h="<div class=\"q\" id=\"qq-"+q.id+"\"><div class=\"qmeta\"><span class=\"pill\">Question "+q.n+"</span><span class=\"pill\">"+esc(q.tag)+"</span><span class=\"pill\">"+esc(q.level)+"</span>"+(q.multi?"<span class=\"pill\">Select all that apply</span>":"")+"</div><fieldset><legend>"+q.stem+"</legend>";
  q.opts.forEach(function(o,i){
    var l=L[i],checked=a&&a.sel.indexOf(l)>-1,cls="opt";
    if(a&&a.done){if(q.ans.indexOf(l)>-1)cls+=" correct";else if(checked)cls+=" wrong";}
    h+="<label class=\""+cls+"\"><input type=\""+type+"\" name=\"n-"+q.id+"\" value=\""+l+"\""+(checked?" checked":"")+(a&&a.done?" disabled":"")+"><span><b>"+l.toUpperCase()+".</b> "+o+"</span></label>";
  });
  h+="</fieldset><div class=\"btn-row\"><button type=\"button\" class=\"btn primary\" data-check=\""+q.id+"\""+(a&&a.done?" disabled":"")+">Check answer</button><button type=\"button\" class=\"btn\" data-reset=\""+q.id+"\">Try again</button></div><div aria-live=\"polite\">";
  if(a&&a.done){h+="<div class=\"fb "+(a.ok?"ok":"no")+"\"><p><strong>"+(a.ok?"Correct.":"Not quite. Correct answer: "+q.ans.map(function(x){return x.toUpperCase();}).join(", ")+".")+"</strong></p><p>"+q.rat+"</p></div>";}
  return h+"</div></div>";
}
function renderQPage(p){
  var h="<p class=\"kicker\">"+(p.kind==="case"?"Unfolding case study":"Practice questions")+"</p><h1 tabindex=\"-1\">"+esc(p.title)+"</h1>";
  var qs=p.qids.map(function(id){return QS[id];});
  if(p.kind==="case"&&p.case){
    var segs=p.case.split("<!--stage-->");
    h+="<p>Read each stage, answer its questions, then continue. New information is revealed as the case unfolds.</p>";
    segs.forEach(function(seg,si){
      h+="<section class=\"case\">"+seg+"</section>";
      qs.filter(function(q){return (q.stage||0)===si;}).forEach(function(q){h+=renderQuestion(q);});
    });
  }else{
    h+="<p>Choose the best answer for each question, then select <strong>Check answer</strong> to see the rationale.</p>";
    qs.forEach(function(q){h+=renderQuestion(q);});
  }
  return h;
}
var deck={i:0,filter:"all",show:false,list:false};
function deckItems(){return deck.filter==="learn"?TERMS.filter(function(t){return state.learn[t.t];}):TERMS;}
function renderTerms(){
  var items=deckItems();if(deck.i>=items.length)deck.i=0;
  var h="<p class=\"kicker\">Study</p><h1 tabindex=\"-1\">Key Terms</h1><p>Flip each card to check your definition. Mark the ones you are still learning and review them on their own.</p>";
  h+="<div class=\"deck-ctrl\" role=\"group\" aria-label=\"Deck filter\"><button type=\"button\" class=\"btn\" data-filter=\"all\" aria-pressed=\""+(deck.filter==="all")+"\">All ("+TERMS.length+")</button><button type=\"button\" class=\"btn\" data-filter=\"learn\" aria-pressed=\""+(deck.filter==="learn")+"\">Still learning ("+TERMS.filter(function(t){return state.learn[t.t];}).length+")</button></div>";
  if(!items.length){h+="<div class=\"card\"><p>No cards marked as still learning yet.</p></div>";}
  else{var t=items[deck.i];
    h+="<div class=\"card\" aria-live=\"polite\"><div class=\"term\">"+esc(t.t)+"</div>"+(deck.show?"<div class=\"def\">"+esc(t.d)+"</div>":"")+"</div>";
    h+="<p class=\"count\">Card "+(deck.i+1)+" of "+items.length+"</p>";
    h+="<div class=\"deck-ctrl\"><button type=\"button\" class=\"btn\" data-deck=\"prev\">← Previous</button><button type=\"button\" class=\"btn primary\" data-deck=\"flip\">"+(deck.show?"Hide definition":"Show definition")+"</button><button type=\"button\" class=\"btn\" data-deck=\"next\">Next →</button><button type=\"button\" class=\"btn\" data-deck=\"learn\" aria-pressed=\""+(!!state.learn[t.t])+"\">Still learning</button></div>";
  }
  h+="<div class=\"btn-row\"><button type=\"button\" class=\"btn\" data-deck=\"list\" aria-expanded=\""+deck.list+"\">"+(deck.list?"Hide the term list":"Show all terms as a list")+"</button></div>";
  if(deck.list){h+="<dl class=\"termlist\">"+TERMS.map(function(t){return "<dt>"+esc(t.t)+"</dt><dd>"+esc(t.d)+"</dd>";}).join("")+"</dl>";}
  return h;
}
var current=null;
function route(){
  var hash=decodeURIComponent((location.hash||"#home").slice(1))||"home";
  var pid=anchorPage[hash]||"home";
  var i=pageIndex(pid),p=PAGES[i];
  var changed=current!==pid;current=pid;
  var h;
  if(p.kind==="home")h=renderHome();
  else if(p.kind==="case"||p.kind==="questions")h=renderQPage(p);
  else if(p.kind==="terms")h=renderTerms();
  else h="<p class=\"kicker\">Chapter "+esc(META.chapter)+"</p><h1 tabindex=\"-1\">"+esc(p.title)+"</h1>"+p.html;
  content.innerHTML="<div class=\"page\">"+h+pager(i)+"</div>";
  if(!(p.qids&&p.qids.length)){state.read[pid]=true;save();}
  renderToc(pid);
  document.title=p.title+" · Ch "+META.chapter+" · "+META.book;
  document.getElementById("side").classList.remove("open");
  document.getElementById("menuBtn").setAttribute("aria-expanded","false");
  if(currentQuery)highlight(content,currentQuery);
  if(hash!==pid){var t=document.getElementById(hash);if(t){t.scrollIntoView();return;}}
  if(changed){window.scrollTo(0,0);var h1=content.querySelector("h1");if(h1)h1.focus({preventScroll:true});}
}
window.addEventListener("hashchange",route);

/* ---------- events ---------- */
content.addEventListener("click",function(e){
  var b=e.target.closest("button");if(!b)return;
  if(b.dataset.check){
    var q=QS[b.dataset.check],box=document.getElementById("qq-"+q.id);
    var sel=[].slice.call(box.querySelectorAll("input:checked")).map(function(x){return x.value;}).sort();
    if(!sel.length){b.textContent="Select an answer first";setTimeout(function(){b.textContent="Check answer";},1400);return;}
    var ok=sel.join(",")===q.ans.slice().sort().join(",");
    state.ans[q.id]={sel:sel,done:true,ok:ok};save();
    box.outerHTML=renderQuestion(q);renderToc(current);
    var nb=document.getElementById("qq-"+q.id);if(nb){var f=nb.querySelector(".fb");if(f)f.setAttribute("tabindex","-1"),f.focus({preventScroll:false});}
  }else if(b.dataset.reset){
    var q2=QS[b.dataset.reset];delete state.ans[q2.id];save();
    document.getElementById("qq-"+q2.id).outerHTML=renderQuestion(q2);renderToc(current);
  }else if(b.dataset.filter){deck.filter=b.dataset.filter;deck.i=0;deck.show=false;route();}
  else if(b.dataset.deck){
    var items=deckItems(),act=b.dataset.deck;
    if(act==="flip")deck.show=!deck.show;
    else if(act==="next"&&items.length){deck.i=(deck.i+1)%items.length;deck.show=false;}
    else if(act==="prev"&&items.length){deck.i=(deck.i-1+items.length)%items.length;deck.show=false;}
    else if(act==="learn"&&items.length){var t=items[deck.i];if(state.learn[t.t])delete state.learn[t.t];else state.learn[t.t]=true;save();}
    else if(act==="list")deck.list=!deck.list;
    var y=window.scrollY;route();window.scrollTo(0,y);
    var again=content.querySelector("[data-deck=\""+act+"\"]")||content.querySelector("[data-filter]");if(again)again.focus({preventScroll:true});
  }
});
document.getElementById("menuBtn").addEventListener("click",function(){
  var s=document.getElementById("side"),open=!s.classList.contains("open");
  s.classList.toggle("open",open);this.setAttribute("aria-expanded",String(open));
});
route();
})();
