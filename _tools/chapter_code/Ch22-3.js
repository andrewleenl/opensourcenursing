
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent);
var P=D.pages, QS={}, M=D.meta;
D.questions.forEach(function(q){QS[q.id]=q;});
var KEY=M.store, ST={read:{},ans:{},learn:{},theme:"auto"};
try{var s=localStorage.getItem(KEY); if(s){var o=JSON.parse(s); for(var k in o) ST[k]=o[k];}}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(ST));}catch(e){}}
var view=document.getElementById("view"), toc=document.getElementById("toc"), meter=document.getElementById("meter");
var qInput=document.getElementById("q"), results=document.getElementById("results");
var GROUPS=[["Chapter",function(p){return p.kind==="home"||p.kind==="text"&&!/^(summary|references)$/.test(p.id);}],
            ["Study",function(p){return /^(summary|terms)$/.test(p.id)||p.kind==="case"||p.kind==="questions";}],
            ["Back matter",function(p){return p.id==="references"||p.kind==="about";}]];
function el(t,a,h){var e=document.createElement(t); if(a) for(var k in a){ if(k==="class") e.className=a[k]; else e.setAttribute(k,a[k]); } if(h!=null) e.innerHTML=h; return e;}
function idx(id){for(var i=0;i<P.length;i++) if(P[i].id===id) return i; return -1;}
function strip(h){var d=document.createElement("div"); d.innerHTML=h; return d.textContent||"";}
function qText(q){return q.stem+" "+q.opts.join(" ")+" "+q.rat;}
var TEXT=P.map(function(p){var t=p.title+" "+strip(p.html||"")+" "+strip(p.case||""); (p.qids||[]).forEach(function(id){t+=" "+strip(qText(QS[id]));}); if(p.kind==="terms") D.terms.forEach(function(x){t+=" "+x.t+" "+x.d;}); return t;});

function correct(q,given){if(!given) return false; var a=q.ans.slice().sort().join(""), g=given.slice().sort().join(""); return a===g;}
function pageScore(p){var c=0,n=(p.qids||[]).length; (p.qids||[]).forEach(function(id){if(ST.ans[id]&&ST.ans[id].ok) c++;}); return [c,n];}
function renderToc(cur){
  toc.innerHTML="";
  GROUPS.forEach(function(g){
    var items=P.filter(g[1]); if(!items.length) return;
    toc.appendChild(el("h2",null,g[0]));
    var ul=el("ul");
    items.forEach(function(p){
      var tick="";
      if(p.qids){var sc=pageScore(p); tick=sc[0]+"/"+sc[1];} else if(ST.read[p.id]) tick="✓";
      var a=el("a",{href:"#"+p.id},'<span>'+p.title+'</span><span class="tick">'+tick+'</span>');
      if(p.id===cur) a.setAttribute("aria-current","page");
      var li=el("li"); li.appendChild(a); ul.appendChild(li);
    });
    toc.appendChild(ul);
  });
  var readable=P.filter(function(p){return p.kind!=="home";}), r=readable.filter(function(p){return ST.read[p.id];}).length;
  var qc=D.questions.filter(function(q){return ST.ans[q.id]&&ST.ans[q.id].ok;}).length;
  meter.innerHTML=r+" of "+readable.length+" pages read · "+qc+" of "+D.questions.length+" questions correct<div class=\"bar\" aria-hidden=\"true\"><span style=\"width:"+Math.round(100*r/readable.length)+"%\"></span></div>";
}
function pager(i){
  var w=el("nav",{class:"pager","aria-label":"Previous and next pages"});
  if(i>0){var pv=P[i-1]; w.appendChild(el("a",{class:"prev",href:"#"+pv.id},"<small>← Previous</small><b>"+pv.title+"</b>"));}
  else w.appendChild(el("span"));
  if(i<P.length-1){var nx=P[i+1]; w.appendChild(el("a",{class:"next",href:"#"+nx.id},"<small>Next →</small><b>"+nx.title+"</b>"));}
  return w;
}
function qCard(q){
  var box=el("div",{class:"q",id:"card-"+q.id});
  var meta=el("div",{class:"q-meta"},'<span class="tag">Question '+q.n+'</span><span class="tag'+(q.tag==="RN"?" rn":"")+'">'+(q.tag==="RN"?"RN":"Core")+'</span><span class="tag">'+(q.multi?"Select all that apply":"Multiple choice")+'</span><span class="tag">'+q.level+'</span>');
  box.appendChild(meta);
  var fs=el("fieldset"); fs.appendChild(el("legend",null,q.stem));
  var type=q.multi?"checkbox":"radio";
  q.opts.forEach(function(o,i){
    var L="abcdef"[i];
    var lab=el("label",{class:"opt"});
    var inp=el("input",{type:type,name:"opt-"+q.id,value:L});
    lab.appendChild(inp); lab.appendChild(el("span",{class:"let"},L.toUpperCase()+".")); lab.appendChild(el("span",null,o));
    fs.appendChild(lab);
  });
  box.appendChild(fs);
  var row=el("div",{class:"btn-row"});
  var chk=el("button",{class:"btn primary",type:"button"},"Check answer");
  var rst=el("button",{class:"btn",type:"button"},"Try again");
  row.appendChild(chk); row.appendChild(rst); box.appendChild(row);
  var fb=el("div",{class:"feedback",role:"status","aria-live":"polite"}); fb.hidden=true; box.appendChild(fb);
  function show(given){
    var ok=correct(q,given);
    box.querySelectorAll(".opt").forEach(function(lab,i){var L="abcdef"[i]; lab.classList.remove("correct","wrong");
      var inp=lab.querySelector("input"); inp.checked=given.indexOf(L)>-1; inp.disabled=true;
      if(q.ans.indexOf(L)>-1) lab.classList.add("correct"); else if(given.indexOf(L)>-1) lab.classList.add("wrong");});
    fb.hidden=false; fb.className="feedback "+(ok?"ok":"no");
    fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+' The answer is '+q.ans.map(function(x){return x.toUpperCase();}).join(", ")+'.</p><div>'+q.rat+'</div>';
    chk.disabled=true;
  }
  chk.addEventListener("click",function(){
    var given=[].slice.call(box.querySelectorAll("input:checked")).map(function(i){return i.value;});
    if(!given.length){fb.hidden=false; fb.className="feedback"; fb.innerHTML="<p class=\"verdict\">Choose an answer first.</p>"; return;}
    ST.ans[q.id]={given:given,ok:correct(q,given)}; save(); show(given); renderToc(cur);
  });
  rst.addEventListener("click",function(){
    delete ST.ans[q.id]; save();
    box.querySelectorAll(".opt").forEach(function(lab){lab.classList.remove("correct","wrong"); var i=lab.querySelector("input"); i.checked=false; i.disabled=false;});
    fb.hidden=true; chk.disabled=false; renderToc(cur);
  });
  if(ST.ans[q.id]) show(ST.ans[q.id].given);
  return box;
}
function renderHome(){
  var h='<div class="hero"><p class="kicker">Chapter '+M.chapter+'</p><h1>'+M.title+'</h1><p class="by">'+M.book+'<br>'+M.author+'</p><p class="small">'+M.version+' · '+M.licence+'</p>'+
  '<div class="btn-row"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#terms">Key terms</a><a class="btn" href="#case-1">Anchor case</a></div></div>';
  h+='<p>Diabetes mellitus affects about 4 million people in Canada and touches nearly every clinical setting. This chapter explains how the body normally regulates glucose, how type 1 and type 2 diabetes disrupt that regulation, and how nurses recognize and respond to hyperglycemic emergencies, hypoglycemia, and chronic complications, all grounded in Canadian guidelines and SI units.</p>';
  h+='<h2>In this chapter</h2><ul class="intoc">';
  P.forEach(function(p){if(p.kind!=="home") h+='<li><a href="#'+p.id+'">'+p.title+'</a></li>';});
  h+='</ul>';
  return h;
}
function renderTerms(){
  var w=el("div");
  w.appendChild(el("p",null,"Flip each card to check your understanding. Mark the terms you are still learning, then switch to <strong>Still learning</strong> to review only those."));
  var ctr=el("div",{class:"deck-controls"});
  var seg=el("div",{class:"seg",role:"group","aria-label":"Which cards to show"});
  var bAll=el("button",{type:"button","aria-pressed":"true"},"All"), bL=el("button",{type:"button","aria-pressed":"false"},"Still learning");
  seg.appendChild(bAll); seg.appendChild(bL); ctr.appendChild(seg);
  var cnt=el("span",{class:"count","aria-live":"polite"}); ctr.appendChild(cnt); w.appendChild(ctr);
  var card=el("button",{class:"card",type:"button","aria-live":"polite"}); w.appendChild(card);
  var row=el("div",{class:"btn-row"});
  var prev=el("button",{class:"btn",type:"button"},"← Previous"), flip=el("button",{class:"btn primary",type:"button"},"Flip card"), next=el("button",{class:"btn",type:"button"},"Next →"), mark=el("button",{class:"btn",type:"button","aria-pressed":"false"},"Mark as still learning");
  [prev,flip,next,mark].forEach(function(b){row.appendChild(b);}); w.appendChild(row);
  var listBtn=el("button",{class:"btn",type:"button","aria-expanded":"false"},"Show all terms as a list"); w.appendChild(listBtn);
  var dl=el("dl",{class:"termlist"}); dl.hidden=true;
  D.terms.slice().sort(function(a,b){return a.t.localeCompare(b.t);}).forEach(function(x){dl.appendChild(el("dt",null,x.t)); dl.appendChild(el("dd",null,x.d));});
  w.appendChild(dl);
  var mode="all", i=0, flipped=false;
  function deck(){return mode==="all"?D.terms:D.terms.filter(function(x){return ST.learn[x.t];});}
  function draw(){
    var d=deck(); if(i>=d.length) i=0;
    if(!d.length){card.innerHTML='<span class="face-d">No cards marked as still learning yet.</span>'; cnt.textContent="0 cards"; mark.disabled=true; return;}
    mark.disabled=false; var x=d[i];
    card.innerHTML=flipped?'<span class="face-d">'+x.d+'</span><span class="hint">'+x.t+' · select to flip back</span>':'<span class="face-t">'+x.t+'</span><span class="hint">Select to see the definition</span>';
    cnt.textContent="Card "+(i+1)+" of "+d.length;
    var on=!!ST.learn[x.t]; mark.setAttribute("aria-pressed",on?"true":"false"); mark.textContent=on?"Still learning ✓":"Mark as still learning";
  }
  card.addEventListener("click",function(){flipped=!flipped; draw();}); flip.addEventListener("click",function(){flipped=!flipped; draw();});
  next.addEventListener("click",function(){var d=deck(); if(d.length){i=(i+1)%d.length; flipped=false; draw();}});
  prev.addEventListener("click",function(){var d=deck(); if(d.length){i=(i-1+d.length)%d.length; flipped=false; draw();}});
  mark.addEventListener("click",function(){var x=deck()[i]; if(!x) return; if(ST.learn[x.t]) delete ST.learn[x.t]; else ST.learn[x.t]=1; save(); draw();});
  bAll.addEventListener("click",function(){mode="all"; i=0; flipped=false; bAll.setAttribute("aria-pressed","true"); bL.setAttribute("aria-pressed","false"); draw();});
  bL.addEventListener("click",function(){mode="learn"; i=0; flipped=false; bL.setAttribute("aria-pressed","true"); bAll.setAttribute("aria-pressed","false"); draw();});
  listBtn.addEventListener("click",function(){dl.hidden=!dl.hidden; listBtn.setAttribute("aria-expanded",dl.hidden?"false":"true"); listBtn.textContent=dl.hidden?"Show all terms as a list":"Hide the list";});
  draw();
  return w;
}
var cur="home";
function highlight(root,term){
  if(!term||term.length<2) return;
  var re=new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi");
  var walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){var p=n.parentNode; if(!p||/^(SCRIPT|STYLE|MARK|BUTTON|INPUT)$/.test(p.nodeName)) return NodeFilter.FILTER_REJECT; return re.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_SKIP;}});
  var nodes=[], n; while((n=walker.nextNode())) nodes.push(n);
  var first=null;
  nodes.forEach(function(t){
    var frag=document.createDocumentFragment(), s=t.nodeValue, last=0; re.lastIndex=0; var m;
    while((m=re.exec(s))){frag.appendChild(document.createTextNode(s.slice(last,m.index))); var mk=el("mark",null,null); mk.textContent=m[0]; frag.appendChild(mk); if(!first) first=mk; last=m.index+m[0].length;}
    frag.appendChild(document.createTextNode(s.slice(last))); t.parentNode.replaceChild(frag,t);
  });
  if(first) first.scrollIntoView({block:"center"});
}
function render(){
  var h=decodeURIComponent((location.hash||"#home").slice(1)), target=null, i=idx(h);
  if(i<0){ // anchor inside a page
    for(var k=0;k<P.length;k++){ if((P[k].html||"").indexOf('id="'+h+'"')>-1||(P[k].case||"").indexOf('id="'+h+'"')>-1){i=k; target=h; break;} }
    if(i<0) i=0;
  }
  var p=P[i]; cur=p.id; view.innerHTML="";
  if(p.kind==="home"){view.innerHTML=renderHome();}
  else{
    view.appendChild(el("p",{class:"kicker"},"Chapter "+M.chapter+" · "+M.title));
    view.appendChild(el("h1",{id:"page-title"},p.title));
    if(p.kind==="text"||p.kind==="about"){view.appendChild(el("div",{class:"page-body"},p.html));}
    else if(p.kind==="terms"){view.appendChild(renderTerms());}
    else if(p.kind==="case"){
      var ct=el("div",{class:"case-text"},p.case); view.appendChild(ct);
      ct.querySelectorAll(".qslot").forEach(function(slot){slot.getAttribute("data-qids").split(",").forEach(function(id){slot.appendChild(qCard(QS[id]));});});
    } else if(p.kind==="questions"){
      view.appendChild(el("p",null,"Answer each question, then select <strong>Check answer</strong> to see the rationale."));
      p.qids.forEach(function(id){view.appendChild(qCard(QS[id]));});
    }
  }
  view.appendChild(pager(i));
  ST.read[p.id]=1; save(); renderToc(cur);
  document.title=(p.kind==="home"?"Chapter 22: Diabetes Mellitus":p.title+" | Chapter 22: Diabetes Mellitus")+" | "+M.book;
  side.classList.remove("open"); menuBtn.setAttribute("aria-expanded","false");
  var term=qInput.value.trim();
  if(target){var t=document.getElementById(target); if(t) t.scrollIntoView();}
  else if(term) highlight(view,term);
  else {window.scrollTo(0,0); var main=document.getElementById("main"); try{main.focus({preventScroll:true});}catch(e){main.focus();}}
}
var side=document.getElementById("side"), menuBtn=document.getElementById("menuBtn");
menuBtn.addEventListener("click",function(){var o=side.classList.toggle("open"); menuBtn.setAttribute("aria-expanded",o?"true":"false");});
qInput.addEventListener("input",function(){
  var t=qInput.value.trim().toLowerCase(); results.innerHTML="";
  if(t.length<2) return;
  var hits=0;
  P.forEach(function(p,i){var tx=TEXT[i].toLowerCase(), c=0, pos=tx.indexOf(t); while(pos>-1){c++; pos=tx.indexOf(t,pos+t.length);} if(c){hits++; var li=el("li"); li.appendChild(el("a",{href:"#"+p.id,class:"hit"},p.title+" ("+c+")")); results.appendChild(li);}});
  if(!hits) results.appendChild(el("li",{class:"none"},"No matches"));
});
results.addEventListener("click",function(e){var a=e.target.closest("a"); if(a&&a.getAttribute("href")===location.hash){e.preventDefault(); render();}});
var themeBtn=document.getElementById("themeBtn");
function applyTheme(){var t=ST.theme||"auto"; if(t==="auto") document.documentElement.removeAttribute("data-theme"); else document.documentElement.setAttribute("data-theme",t); themeBtn.textContent="Theme: "+t.charAt(0).toUpperCase()+t.slice(1);}
themeBtn.addEventListener("click",function(){ST.theme={auto:"light",light:"dark",dark:"auto"}[ST.theme||"auto"]; save(); applyTheme();});
applyTheme();
window.addEventListener("hashchange",render);
render();
})();
