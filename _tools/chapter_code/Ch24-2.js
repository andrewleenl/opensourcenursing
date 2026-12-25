
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var M=D.meta, P=D.pages, Q={}, LET="abcdefgh";
D.questions.forEach(function(q){Q[q.id]=q;});
var store={read:{},ans:{},theme:"auto",learn:{}};
function load(){try{var s=localStorage.getItem(M.store);if(s){var o=JSON.parse(s);for(var k in o)store[k]=o[k];}}catch(e){}}
function save(){try{localStorage.setItem(M.store,JSON.stringify(store));}catch(e){}}
load();
var $=function(s,r){return (r||document).querySelector(s);};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function strip(h){var d=document.createElement("div");d.innerHTML=h.replace(/<img[^>]*>/g,"");return (d.textContent||"").replace(/\s+/g," ");}
/* theme */
function applyTheme(){document.documentElement.setAttribute("data-theme",store.theme);var b=$("#theme");b.textContent="Theme: "+store.theme.charAt(0).toUpperCase()+store.theme.slice(1);}
$("#theme").addEventListener("click",function(){store.theme={auto:"light",light:"dark",dark:"auto"}[store.theme]||"auto";save();applyTheme();});
applyTheme();
/* header & side */
$("#hdr-book").textContent=M.book;
$("#side-book").textContent=M.book;
$("#side-chap").textContent="Chapter "+M.chapter+": "+M.title;
var menu=$("#menu-btn"),side=$("#side");
menu.addEventListener("click",function(){var o=side.classList.toggle("open");menu.setAttribute("aria-expanded",o?"true":"false");});
function group(p){if(p.id==="references"||p.id==="about")return "Back matter";if(p.kind==="case"||p.kind==="questions"||p.kind==="terms")return "Study";return "Chapter";}
function qScore(p){if(!p.qids)return "";var c=0;p.qids.forEach(function(id){if(store.ans[id]&&store.ans[id].ok)c++;});return c+"/"+p.qids.length;}
function totalQ(){return D.questions.length;}
function correctQ(){var c=0;D.questions.forEach(function(q){if(store.ans[q.id]&&store.ans[q.id].ok)c++;});return c;}
function renderSide(cur){
  var groups={"Chapter":[],"Study":[],"Back matter":[]};
  P.forEach(function(p){groups[group(p)].push(p);});
  var h="";
  ["Chapter","Study","Back matter"].forEach(function(g){
    h+="<h2>"+g+"</h2><ul>";
    groups[g].forEach(function(p){
      var st=p.qids?qScore(p):(store.read[p.id]?"✓":"");
      var lab=p.qids?(st+" correct"):(store.read[p.id]?"read":"");
      h+="<li><a href=\"#"+p.id+"\""+(p.id===cur?" aria-current=\"page\"":"")+"><span>"+esc(p.title)+"</span><span class=\"st\""+(lab?" aria-label=\""+lab+"\"":"")+">"+st+"</span></a></li>";
    });
    h+="</ul>";
  });
  $("#toc").innerHTML=h;
  var r=0;P.forEach(function(p){if(store.read[p.id])r++;});
  $("#meter").textContent=r+" of "+P.length+" pages read · "+correctQ()+" of "+totalQ()+" questions correct";
  $("#bar").style.width=Math.round(100*r/P.length)+"%";
}
/* questions */
function qHTML(q){
  var type=q.multi?"checkbox":"radio";
  var h="<div class=\"q\" id=\"qbox-"+q.id+"\"><fieldset><legend><span class=\"qhead\"><span class=\"qn\">Question "+q.n+"</span><span class=\"badge"+(q.tag==="RN"?" rn":"")+"\">"+esc(q.tag)+"</span><span class=\"badge\">"+esc(q.level)+"</span>"+(q.multi?"<span class=\"badge sata\">Select all</span>":"")+"</span><span class=\"stem\">"+q.stem+"</span></legend>";
  q.opts.forEach(function(o,i){var L=LET[i];h+="<label class=\"opt\" data-l=\""+L+"\"><input type=\""+type+"\" name=\""+q.id+"\" value=\""+L+"\"><span class=\"ol\">"+L.toUpperCase()+".</span><span class=\"ot\">"+o+"</span><span class=\"tag\"></span></label>";});
  h+="</fieldset><div class=\"qbtns\"><button class=\"btn\" type=\"button\" data-check=\""+q.id+"\">Check answer</button><button class=\"btn ghost\" type=\"button\" data-reset=\""+q.id+"\">Try again</button></div><div class=\"fb\" id=\"fb-"+q.id+"\" hidden aria-live=\"polite\"></div></div>";
  return h;
}
function showResult(q,sel,announce){
  var box=$("#qbox-"+q.id),ok=sel.length===q.ans.length&&sel.every(function(s){return q.ans.indexOf(s)>-1;});
  box.querySelectorAll(".opt").forEach(function(l){var L=l.getAttribute("data-l"),inp=l.querySelector("input");inp.checked=sel.indexOf(L)>-1;inp.disabled=true;l.classList.remove("correct","wrong");var t=l.querySelector(".tag");t.textContent="";
    if(q.ans.indexOf(L)>-1){l.classList.add("correct");t.textContent=sel.indexOf(L)>-1?"Correct ✓":"Correct answer";}
    else if(sel.indexOf(L)>-1){l.classList.add("wrong");t.textContent="Incorrect ✗";}});
  var fb=$("#fb-"+q.id);fb.hidden=false;fb.className="fb "+(ok?"ok":"no");
  fb.innerHTML="<p class=\"v\">"+(ok?"Correct.":"Not quite. The correct answer"+(q.ans.length>1?"s are ":" is ")+q.ans.map(function(a){return a.toUpperCase();}).join(", ")+".")+"</p><p><strong>Rationale:</strong> "+q.rat+"</p>";
  box.querySelector("[data-check]").disabled=true;
  return ok;
}
function bindQuestions(root){
  root.querySelectorAll("[data-check]").forEach(function(b){b.addEventListener("click",function(){
    var q=Q[b.getAttribute("data-check")],sel=[];
    root.querySelectorAll("input[name=\""+q.id+"\"]:checked").forEach(function(i){sel.push(i.value);});
    if(!sel.length){var fb=$("#fb-"+q.id);fb.hidden=false;fb.className="fb";fb.textContent="Select "+(q.multi?"one or more options":"an option")+" first.";return;}
    var ok=showResult(q,sel);store.ans[q.id]={sel:sel,ok:ok};save();renderSide(cur);});});
  root.querySelectorAll("[data-reset]").forEach(function(b){b.addEventListener("click",function(){
    var id=b.getAttribute("data-reset"),box=$("#qbox-"+id);
    box.querySelectorAll(".opt").forEach(function(l){l.classList.remove("correct","wrong");l.querySelector(".tag").textContent="";var i=l.querySelector("input");i.disabled=false;i.checked=false;});
    var fb=$("#fb-"+id);fb.hidden=true;fb.innerHTML="";box.querySelector("[data-check]").disabled=false;delete store.ans[id];save();renderSide(cur);
    box.querySelector("input").focus();});});
  root.querySelectorAll(".q").forEach(function(box){var id=box.id.replace("qbox-","");if(store.ans[id])showResult(Q[id],store.ans[id].sel);});
}
/* flashcards */
function deck(root){
  var terms=D.terms.slice(),mode="all",i=0,flip=false;
  function list(){return mode==="all"?terms:terms.filter(function(t){return store.learn[t.t];});}
  function draw(){
    var L=list(),c=$("#card",root),n=$("#deck-n",root);
    if(!L.length){c.innerHTML="<span class=\"def\">No cards marked “Still learning”. Choose <strong>All</strong> to review every term.</span>";n.textContent="0 cards";return;}
    if(i>=L.length)i=0;if(i<0)i=L.length-1;var t=L[i];
    c.innerHTML=flip?"<span class=\"side-lbl\">Definition</span><span class=\"def\">"+t.d+"</span>":"<span class=\"side-lbl\">Term</span><span class=\"term\">"+esc(t.t)+"</span>";
    c.setAttribute("aria-label",(flip?"Definition of "+t.t+": "+strip(t.d):"Term: "+t.t)+". Press to flip.");
    n.textContent="Card "+(i+1)+" of "+L.length+(store.learn[t.t]?" · marked still learning":"");
  }
  $("#card",root).addEventListener("click",function(){flip=!flip;draw();});
  $("#prev",root).addEventListener("click",function(){i--;flip=false;draw();});
  $("#next",root).addEventListener("click",function(){i++;flip=false;draw();});
  $("#learn",root).addEventListener("click",function(){var L=list();if(!L.length)return;store.learn[L[i].t]=true;save();draw();});
  $("#got",root).addEventListener("click",function(){var L=list();if(!L.length)return;delete store.learn[L[i].t];save();if(mode!=="all"){flip=false;}else{i++;flip=false;}draw();});
  root.querySelectorAll(".seg button").forEach(function(b){b.addEventListener("click",function(){mode=b.getAttribute("data-mode");i=0;flip=false;root.querySelectorAll(".seg button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});draw();});});
  draw();
}
/* pages */
function idx(id){for(var k=0;k<P.length;k++)if(P[k].id===id)return k;return -1;}
function pager(k){var h="<nav class=\"pager\" aria-label=\"Previous and next page\">";
  if(k>0)h+="<a class=\"prev\" href=\"#"+P[k-1].id+"\"><small>← Previous</small>"+esc(P[k-1].title)+"</a>";
  if(k<P.length-1)h+="<a class=\"next\" href=\"#"+P[k+1].id+"\"><small>Next →</small>"+esc(P[k+1].title)+"</a>";
  return h+"</nav>";}
function homeHTML(){
  var h="<p class=\"kicker\">Chapter "+esc(M.chapter)+"</p><h1 tabindex=\"-1\">"+esc(M.title)+"</h1><div class=\"home-hero\"><p class=\"lead\" style=\"margin-top:0\">"+esc(M.book)+"</p><p>"+esc(M.author)+" · "+esc(M.org)+"<br>"+esc(M.version)+" · Licensed "+esc(M.licence)+"</p>";
  if(D.intro)h+=D.intro;
  h+="<p><a class=\"btn\" href=\"#"+P[1].id+"\" style=\"text-decoration:none;display:inline-block\">Start reading →</a></p></div><h2>In this chapter</h2><ul class=\"home-grid\">";
  P.forEach(function(p){if(p.id==="home")return;var sub=p.qids?(p.qids.length+" questions"):(group(p));h+="<li><a href=\"#"+p.id+"\">"+esc(p.title)+"<small>"+sub+(store.read[p.id]?" · read":"")+"</small></a></li>";});
  return h+"</ul>";
}
function termsHTML(p){
  var h="<h1 tabindex=\"-1\">"+esc(p.title)+"</h1><p>Flip each card to check your understanding. Mark a card <strong>Still learning</strong> to build a smaller review deck. Your choices are saved on this device.</p>";
  h+="<div class=\"deck-ctrl\"><div class=\"seg\" role=\"group\" aria-label=\"Which cards to show\"><button type=\"button\" data-mode=\"all\" aria-pressed=\"true\">All</button><button type=\"button\" data-mode=\"learn\" aria-pressed=\"false\">Still learning</button></div><span class=\"deck-count\" id=\"deck-n\" aria-live=\"polite\"></span></div>";
  h+="<button type=\"button\" class=\"card\" id=\"card\"></button><div class=\"qbtns\"><button class=\"btn ghost\" id=\"prev\" type=\"button\">← Previous</button><button class=\"btn ghost\" id=\"learn\" type=\"button\">Still learning</button><button class=\"btn ghost\" id=\"got\" type=\"button\">Got it</button><button class=\"btn\" id=\"next\" type=\"button\">Next →</button></div>";
  h+="<h2>All key terms</h2><dl class=\"glossary\">";
  D.terms.slice().sort(function(a,b){return a.t.localeCompare(b.t);}).forEach(function(t){h+="<dt>"+esc(t.t)+"</dt><dd>"+t.d+"</dd>";});
  return h+"</dl>";
}
var cur="home";
function render(){
  var id=(location.hash||"#home").slice(1),k=idx(id);
  var target=null;if(k<0){var el=document.getElementById(id);if(el&&!el.closest("#side")){return;}for(var j=0;j<P.length;j++){if((P[j].html||"").indexOf('id="'+id+'"')>-1){k=j;break;}}if(k>=0){target=id;id=P[k].id;}else{id="home";k=0;}}
  cur=id;var p=P[k],main=$("#main"),h="";
  if(p.kind==="home")h=homeHTML();
  else if(p.kind==="terms")h=termsHTML(p);
  else{
    h="<h1 tabindex=\"-1\">"+esc(p.title)+"</h1>"+(p.html||"");
    if(p.kind==="case"||p.kind==="questions"){
      if(p.case)h+="<div class=\"case-data\">"+p.case+"</div>";
      p.qids.forEach(function(qid){var q=Q[qid];if(q.reveal)h+="<div class=\"case-data\">"+q.reveal+"</div>";h+=qHTML(q);});
    }
  }
  main.innerHTML=h+pager(k);
  if(p.kind==="terms")deck(main);
  if(p.qids)bindQuestions(main);
  store.read[p.id]=true;save();renderSide(id);
  var term=$("#q").value.trim();if(term.length>1)highlight(main,term);
  side.classList.remove("open");menu.setAttribute("aria-expanded","false");
  var h1=main.querySelector("h1");window.scrollTo(0,0);if(h1)h1.focus({preventScroll:true});if(target){var te=document.getElementById(target);if(te){te.setAttribute("tabindex","-1");te.scrollIntoView();te.focus({preventScroll:true});}}
  document.title=p.title+" · Ch "+M.chapter+" "+M.title+" · "+M.book;
}
window.addEventListener("hashchange",function(){var id=location.hash.slice(1);if(idx(id)<0&&document.getElementById(id)){document.getElementById(id).scrollIntoView();return;}render();});
/* search */
var index=P.map(function(p){var t=p.title+" "+strip(p.html||"")+" "+strip(p.case||"");if(p.qids)p.qids.forEach(function(id){var q=Q[id];t+=" "+strip(q.stem)+" "+strip(q.opts.join(" "))+" "+strip(q.rat)+" "+strip(q.reveal||"");});if(p.kind==="terms")D.terms.forEach(function(x){t+=" "+x.t+" "+strip(x.d);});return {p:p,t:t};});
function highlight(root,term){
  var re=new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi"),w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode.closest("script,mark,button.card")?NodeFilter.FILTER_REJECT:(re.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_SKIP);}}),nodes=[];
  while(w.nextNode())nodes.push(w.currentNode);
  nodes.forEach(function(n){var f=document.createDocumentFragment(),s=n.nodeValue,last=0;s.replace(re,function(m,o){f.appendChild(document.createTextNode(s.slice(last,o)));var mk=document.createElement("mark");mk.textContent=m;f.appendChild(mk);last=o+m.length;});f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n);});
  var first=root.querySelector("mark");if(first)first.scrollIntoView({block:"center"});
}
var tmr;
$("#q").addEventListener("input",function(){clearTimeout(tmr);var v=this.value.trim();tmr=setTimeout(function(){
  var out=$("#results");if(v.length<2){out.innerHTML="";return;}
  var lv=v.toLowerCase(),hits=index.filter(function(x){return x.t.toLowerCase().indexOf(lv)>-1;});
  out.innerHTML=hits.length?hits.map(function(x){var i=x.t.toLowerCase().indexOf(lv),s=x.t.slice(Math.max(0,i-40),i+v.length+50);return "<li><a href=\"#"+x.p.id+"\">"+esc(x.p.title)+"<span class=\"snip\">…"+esc(s)+"…</span></a></li>";}).join(""):"<li>No matches.</li>";
  out.querySelectorAll("a").forEach(function(a){a.addEventListener("click",function(e){var id=a.getAttribute("href").slice(1);if(id===cur){e.preventDefault();render();}});});
},180);});
render();
})();
