
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta,P=D.pages,QS=D.questions,TERMS=D.terms;
var Q={};QS.forEach(function(q){Q[q.id]=q;});
var byId={};P.forEach(function(p,i){byId[p.id]=i;});
var S=(function(){try{return JSON.parse(localStorage.getItem(M.store))||{};}catch(e){return {};}})();
S.read=S.read||{};S.ans=S.ans||{};S.learning=S.learning||[];S.theme=S.theme||"auto";
function save(){try{localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}
var $=function(s,r){return (r||document).querySelector(s);};
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function strip(h){return String(h||"").replace(/<img[^>]*>/gi," ").replace(/<[^>]+>/g," ").replace(/&nbsp;/g," ").replace(/&amp;/g,"&").replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&quot;/g,"\"").replace(/\s+/g," ").trim();}
var L="abcdefgh";

/* element id -> page index, for cross-references such as #fig7-3 */
var idMap={};
P.forEach(function(p,i){var re=/\sid="([^"]+)"/g,m;var h=p.html+(p["case"]||"");while((m=re.exec(h))){if(!(m[1] in idMap))idMap[m[1]]=i;}});

/* theme */
function applyTheme(){var r=document.documentElement;if(S.theme==="auto")r.removeAttribute("data-theme");else r.setAttribute("data-theme",S.theme);$("#themebtn").textContent="Theme: "+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);}
$("#themebtn").addEventListener("click",function(){S.theme={auto:"light",light:"dark",dark:"auto"}[S.theme];save();applyTheme();});
applyTheme();

/* sidebar */
$("#sidebook").textContent=M.book;
$("#sidechap").textContent="Chapter "+M.chapter+": "+M.title;
var GROUPS=[["Chapter",["home","outcomes","introduction"].concat(P.filter(function(p){return /^s\d/.test(p.id);}).map(function(p){return p.id;})).concat(["summary"])],["Study",P.filter(function(p){return p.kind==="terms"||p.kind==="case"||p.kind==="questions";}).map(function(p){return p.id;})],["Back matter",["references","about"]]];
function qScore(p){var n=(p.qids||[]).length,c=0;(p.qids||[]).forEach(function(id){if(S.ans[id]&&S.ans[id].ok)c++;});return [c,n];}
function buildToc(cur){
  var h="";GROUPS.forEach(function(g){h+="<h2>"+g[0]+"</h2><ul>";g[1].forEach(function(id){var p=P[byId[id]];if(!p)return;var extra="";
    if(p.qids&&p.qids.length){var s=qScore(p);extra="<span class=\"score\">"+s[0]+"/"+s[1]+"</span>";}
    else if(S.read[id]){extra="<span class=\"tick\" aria-label=\"read\">✓</span>";}
    h+="<li><a href=\"#"+id+"\""+(id===cur?" aria-current=\"page\"":"")+"><span>"+esc(p.title)+"</span>"+extra+"</a></li>";});h+="</ul>";});
  $("#toc").innerHTML=h;
  var readN=P.filter(function(p){return S.read[p.id];}).length,cor=QS.filter(function(q){return S.ans[q.id]&&S.ans[q.id].ok;}).length;
  $("#progress").textContent=readN+" of "+P.length+" pages read · "+cor+" of "+QS.length+" questions correct";
  $("#meterbar").style.width=Math.round(100*(readN/P.length*0.5+cor/QS.length*0.5))+"%";
}

/* questions */
function qHTML(id){var q=Q[id];if(!q)return "";var type=q.multi?"checkbox":"radio";
  var h="<div class=\"q\" id=\"q-"+q.id+"\"><fieldset><legend><span class=\"qhead\"><span class=\"qn\">Question "+q.n+"</span><span class=\"chip\">"+esc(q.tag)+"</span><span class=\"chip\">"+esc(q.level)+"</span>"+(q.multi?"<span class=\"chip\">Select all that apply</span>":"")+"</span><span class=\"qstem\">"+q.stem+"</span></legend>";
  q.opts.forEach(function(o,i){var v=L[i];h+="<label class=\"opt\" data-v=\""+v+"\"><input type=\""+type+"\" name=\"n-"+q.id+"\" value=\""+v+"\"><span class=\"ol\">"+v.toUpperCase()+".</span><span>"+o+"</span></label>";});
  h+="</fieldset><div class=\"qbtns\"><button type=\"button\" class=\"btn btn-primary\" data-check=\""+q.id+"\">Check answer</button><button type=\"button\" class=\"btn\" data-reset=\""+q.id+"\">Try again</button></div><div class=\"fb\" aria-live=\"polite\"></div></div>";return h;}
function showResult(id,sel,announce){var q=Q[id],box=$("#q-"+id);if(!box)return;var ok=sel.length===q.ans.length&&sel.every(function(v){return q.ans.indexOf(v)>=0;});
  $$(".opt",box).forEach(function(l){var v=l.getAttribute("data-v"),inp=$("input",l);inp.checked=sel.indexOf(v)>=0;l.classList.remove("right","wrong");if(q.ans.indexOf(v)>=0)l.classList.add("right");else if(sel.indexOf(v)>=0)l.classList.add("wrong");});
  var fb=$(".fb",box);fb.className="fb "+(ok?"ok":"no");
  fb.innerHTML="<p class=\"verdict\">"+(ok?"Correct.":"Not quite.")+" The correct answer"+(q.ans.length>1?"s are ":" is ")+q.ans.map(function(a){return a.toUpperCase();}).join(", ")+".</p><div class=\"rat\">"+q.rat+"</div>";
  return ok;}
function checkQ(id){var box=$("#q-"+id),sel=$$("input:checked",box).map(function(i){return i.value;});var fb=$(".fb",box);
  if(!sel.length){fb.className="fb";fb.innerHTML="<p class=\"qmsg\">Select an answer first.</p>";return;}
  var ok=showResult(id,sel,true);S.ans[id]={sel:sel,ok:ok};save();buildToc(cur);revealAfter(id);}
function resetQ(id){var box=$("#q-"+id);$$(".opt",box).forEach(function(l){l.classList.remove("right","wrong");$("input",l).checked=false;});var fb=$(".fb",box);fb.className="fb";fb.innerHTML="";delete S.ans[id];save();buildToc(cur);$("input",box).focus();}
function revealAfter(id){var w=document.querySelector(".reveal-wrap[data-after=\""+id+"\"]");if(w){var sec=w.nextElementSibling;if(sec&&sec.hidden){sec.hidden=false;w.hidden=true;}}}

/* case rendering with progressive reveal between questions */
function caseHTML(p){var src=p["case"]||"";var parts=src.split(/<!--Q:(q\d+)-->/);var h="";
  for(var i=0;i<parts.length;i++){
    if(i%2===1){h+=qHTML(parts[i]);continue;}
    var chunk=parts[i];if(!chunk.trim())continue;
    if(i>0){var prevQ=parts[i-1];var label=(chunk.match(/<h3 class="stage">([\s\S]*?)<\/h3>/)||[])[1];
      label=label?("Continue to "+strip(label)):"Continue the case";
      h+="<div class=\"reveal-wrap\" data-after=\""+prevQ+"\"><button type=\"button\" class=\"btn\" data-reveal=\""+prevQ+"\">"+esc(label)+" →</button></div><section class=\"reveal\" hidden>"+chunk+"</section>";}
    else h+=chunk;}
  (p.qids||[]).forEach(function(id){if(src.indexOf("<!--Q:"+id+"-->")<0)h+=qHTML(id);});
  return h;}

/* flashcards */
var fc={i:0,flip:false,mode:"all",list:false};
function deck(){return fc.mode==="all"?TERMS:TERMS.filter(function(t){return S.learning.indexOf(t.t)>=0;});}
function renderCards(){var d=deck(),el=$("#fc");if(!el)return;
  if(fc.list){var h="<dl class=\"termlist\">";TERMS.forEach(function(t){h+="<dt>"+esc(t.t)+"</dt><dd>"+esc(t.d)+"</dd>";});el.innerHTML=h+"</dl>";$("#fclist").textContent="Show terms as flashcards";return;}
  $("#fclist").textContent="Show all terms as a list";
  if(!d.length){el.innerHTML="<p>No terms are marked as still learning. Switch to <strong>All</strong> to review the full deck.</p>";return;}
  if(fc.i>=d.length)fc.i=0;var t=d[fc.i],learning=S.learning.indexOf(t.t)>=0;
  el.innerHTML="<p class=\"fc-count\" aria-live=\"polite\">Card "+(fc.i+1)+" of "+d.length+"</p><button type=\"button\" class=\"card\" id=\"card\" aria-label=\""+(fc.flip?"Definition of "+esc(t.t)+". Select to show the term.":"Term: "+esc(t.t)+". Select to show the definition.")+"\">"+(fc.flip?"<span class=\"side-label\">Definition</span><span class=\"def\">"+esc(t.d)+"</span>":"<span class=\"side-label\">Term</span><span class=\"term\">"+esc(t.t)+"</span>")+"</button><div class=\"fc-controls\"><button type=\"button\" class=\"btn\" id=\"fcprev\">← Previous</button><button type=\"button\" class=\"btn btn-primary\" id=\"fcnext\">Next →</button><button type=\"button\" class=\"btn\" id=\"fclearn\" aria-pressed=\""+learning+"\">"+(learning?"Marked: still learning":"Mark as still learning")+"</button></div>";
  $("#card").onclick=function(){fc.flip=!fc.flip;renderCards();$("#card").focus();};
  $("#fcprev").onclick=function(){fc.i=(fc.i-1+d.length)%d.length;fc.flip=false;renderCards();$("#fcprev").focus();};
  $("#fcnext").onclick=function(){fc.i=(fc.i+1)%d.length;fc.flip=false;renderCards();$("#fcnext").focus();};
  $("#fclearn").onclick=function(){var k=S.learning.indexOf(t.t);if(k>=0)S.learning.splice(k,1);else S.learning.push(t.t);save();if(fc.mode==="learning"&&k>=0){fc.flip=false;}renderCards();var b=$("#fclearn");if(b)b.focus();};
}

/* pages */
function pager(i){var h="<nav class=\"pager\" aria-label=\"Previous and next pages\">";
  if(i>0)h+="<a class=\"prev\" href=\"#"+P[i-1].id+"\"><span>← Previous</span><b>"+esc(P[i-1].title)+"</b></a>";else h+="<span></span>";
  if(i<P.length-1)h+="<a class=\"next\" href=\"#"+P[i+1].id+"\"><span>Next →</span><b>"+esc(P[i+1].title)+"</b></a>";
  return h+"</nav>";}
function homeHTML(){var secs=P.filter(function(p){return p.kind!=="home";});
  var h="<section class=\"hero\"><p class=\"kicker\">"+esc(M.book)+"</p><h1>Chapter "+esc(M.chapter)+": "+esc(M.title)+"</h1><p class=\"byline\">"+esc(M.author)+" · "+esc(M.version)+"</p><p>"+esc(M.description)+"</p><div class=\"actions\"><a class=\"btn btn-primary\" href=\"#outcomes\">Start reading →</a><a class=\"btn\" href=\"#terms\">Key terms</a><a class=\"btn\" href=\"#case-1\">Anchor case</a></div></section>";
  h+="<h2 style=\"margin-top:2rem\">In this chapter</h2><ul class=\"inchap\">";secs.forEach(function(p){h+="<li><a href=\"#"+p.id+"\">"+esc(p.title)+"</a></li>";});h+="</ul>";
  h+="<p class=\"note\">Your progress and answers are saved in this browser only. Questions marked <strong>Core</strong> are for all students; questions marked <strong>RN</strong> address registered nurse complexity.</p>";return h;}
function aboutHTML(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }

var cur="home",hl="";
function render(id,target){
  var i=byId[id];if(i===undefined){i=0;id=P[0].id;}
  cur=id;var p=P[i],h="";
  if(p.kind==="home")h=homeHTML();
  else if(p.kind==="about")h=aboutHTML();
  else if(p.kind==="terms")h="<h2>Key Terms</h2><p>Review the "+TERMS.length+" key terms from this chapter. Select a card to flip it. Mark the terms you are still learning, then switch to <strong>Still learning</strong> to review only those.</p><div class=\"fc-controls\" role=\"group\" aria-label=\"Deck\"><button type=\"button\" class=\"btn\" id=\"fcall\" aria-pressed=\""+(fc.mode==="all")+"\">All</button><button type=\"button\" class=\"btn\" id=\"fclearning\" aria-pressed=\""+(fc.mode==="learning")+"\">Still learning</button><button type=\"button\" class=\"btn\" id=\"fclist\">Show all terms as a list</button></div><div id=\"fc\"></div>";
  else if(p.kind==="case")h="<p class=\"kicker\">Unfolding case study</p><h2>"+esc(p.title)+"</h2>"+(p.html||"")+caseHTML(p);
  else if(p.kind==="questions")h="<p class=\"kicker\">Practice</p><h2>"+esc(p.title)+"</h2>"+(p.html||"")+caseHTML(p);
  else h=p.html;
  $("#page").innerHTML=h+pager(i);
  if(p.kind==="terms"){$("#fcall").onclick=function(){fc.mode="all";fc.i=0;fc.flip=false;fc.list=false;this.setAttribute("aria-pressed","true");$("#fclearning").setAttribute("aria-pressed","false");renderCards();};
    $("#fclearning").onclick=function(){fc.mode="learning";fc.i=0;fc.flip=false;fc.list=false;this.setAttribute("aria-pressed","true");$("#fcall").setAttribute("aria-pressed","false");renderCards();};
    $("#fclist").onclick=function(){fc.list=!fc.list;renderCards();};renderCards();}
  (p.qids||[]).forEach(function(qid){var a=S.ans[qid];if(a&&a.sel){showResult(qid,a.sel,false);revealAfter(qid);}});
  S.read[id]=1;save();buildToc(id);
  document.title=p.title+" · Chapter "+M.chapter+": "+M.title+" · OpenSourceNursing.ca";
  if(hl){highlight(hl);hl="";}
  var side=$("#side");if(side.classList.contains("open")){side.classList.remove("open");$("#menubtn").setAttribute("aria-expanded","false");}
  var t=target&&document.getElementById(target);
  if(t){var sec=t.closest&&t.closest("section.reveal");if(sec)sec.hidden=false;t.scrollIntoView();}
  else{window.scrollTo(0,0);var h2=$("#page h1, #page h2");if(h2){h2.setAttribute("tabindex","-1");h2.focus({preventScroll:true});}}
}
function route(){var id=decodeURIComponent(location.hash.slice(1))||"home";
  if(id==="main"){$("#main").focus();return;}
  if(byId[id]!==undefined){render(id);return;}
  if(id in idMap){render(P[idMap[id]].id,id);return;}
  render("home");}
window.addEventListener("hashchange",function(){route();});

document.addEventListener("click",function(e){var b=e.target.closest("[data-check],[data-reset],[data-reveal]");if(!b)return;
  if(b.hasAttribute("data-check"))checkQ(b.getAttribute("data-check"));
  else if(b.hasAttribute("data-reset"))resetQ(b.getAttribute("data-reset"));
  else{var w=b.closest(".reveal-wrap"),sec=w.nextElementSibling;sec.hidden=false;w.hidden=true;var f=sec.querySelector("h3,p,ul");if(f){f.setAttribute("tabindex","-1");f.focus();}}});
$("#skiplink").addEventListener("click",function(e){e.preventDefault();$("#main").focus();});
$("#menubtn").addEventListener("click",function(){var s=$("#side"),o=!s.classList.contains("open");s.classList.toggle("open",o);this.setAttribute("aria-expanded",String(o));if(o)$("#q").focus();});

/* search */
var TXT=P.map(function(p){var t=strip(p.html);if(p.kind==="terms")t+=" "+TERMS.map(function(x){return x.t+" "+x.d;}).join(" ");
  if(p["case"])t+=" "+strip(p["case"].replace(/<!--Q:q\d+-->/g," "));(p.qids||[]).forEach(function(id){var q=Q[id];t+=" "+strip(q.stem)+" "+q.opts.map(strip).join(" ")+" "+strip(q.rat);});return t;});
function snippet(t,term){var k=t.toLowerCase().indexOf(term.toLowerCase());var s=Math.max(0,k-50),e=Math.min(t.length,k+term.length+70);
  var a=esc(t.slice(s,k)),b=esc(t.slice(k,k+term.length)),c=esc(t.slice(k+term.length,e));return (s>0?"…":"")+a+"<mark>"+b+"</mark>"+c+(e<t.length?"…":"");}
var timer;$("#q").addEventListener("input",function(){var v=this.value.trim();clearTimeout(timer);timer=setTimeout(function(){doSearch(v);},150);});
function doSearch(v){var ul=$("#results");$("#qhint").hidden=!(v.length===1);if(v.length<2){ul.innerHTML="";hl="";clearMarks();return;}
  var out=[];TXT.forEach(function(t,i){if(t.toLowerCase().indexOf(v.toLowerCase())>=0)out.push(i);});
  if(!out.length){ul.innerHTML="<li class=\"none\">No matches for “"+esc(v)+"”.</li>";return;}
  ul.innerHTML=out.slice(0,12).map(function(i){return "<li><button type=\"button\" data-go=\""+P[i].id+"\"><b>"+esc(P[i].title)+"</b>"+snippet(TXT[i],v)+"</button></li>";}).join("");
  $$("button[data-go]",ul).forEach(function(b){b.onclick=function(){hl=v;var id=b.getAttribute("data-go");if(location.hash==="#"+id)render(id);else location.hash=id;};});}
function clearMarks(){$$("#page mark.hit").forEach(function(m){var t=document.createTextNode(m.textContent);m.parentNode.replaceChild(t,m);});}
function highlight(term){var root=$("#page");if(!term||!root)return;var lt=term.toLowerCase(),first=null;
  var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){var p=n.parentNode;if(!p||/^(SCRIPT|STYLE|BUTTON)$/.test(p.nodeName)||p.closest("section.reveal[hidden]"))return NodeFilter.FILTER_REJECT;return n.nodeValue.toLowerCase().indexOf(lt)>=0?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT;}});
  var nodes=[];while(w.nextNode())nodes.push(w.currentNode);
  nodes.forEach(function(n){var s=n.nodeValue,low=s.toLowerCase(),frag=document.createDocumentFragment(),pos=0,k;
    while((k=low.indexOf(lt,pos))>=0){frag.appendChild(document.createTextNode(s.slice(pos,k)));var m=document.createElement("mark");m.className="hit";m.textContent=s.slice(k,k+term.length);frag.appendChild(m);if(!first)first=m;pos=k+term.length;}
    frag.appendChild(document.createTextNode(s.slice(pos)));n.parentNode.replaceChild(frag,n);});
  if(first)setTimeout(function(){first.scrollIntoView({block:"center"});},0);}

route();
})();
