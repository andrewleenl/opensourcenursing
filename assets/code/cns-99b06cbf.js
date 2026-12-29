/* The scripts of the chapters, one after the other (_tools/shared_code.py). One that fails does not stop the next. */
var OSN_PAGE = JSON.parse(document.getElementById("osn-page").textContent);
/*#*/
if(OSN_PAGE.not.indexOf("") < 0) try{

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
function qText(q){return (q.data||"")+" "+q.stem+" "+(q.words||q.opts.join(" "))+" "+q.rat;}
var TEXT=P.map(function(p){var t=p.title+" "+strip(p.html||"")+" "+strip(p.case||""); (p.qids||[]).forEach(function(id){t+=" "+strip(qText(QS[id]));}); if(p.kind==="terms") D.terms.forEach(function(x){t+=" "+x.t+" "+x.d;}); return t;});

function correct(q,given){if(!given) return false; var k=q.key;
  if(q.type==="calc"){var v=parseFloat(String(given[0]).replace(/[,\s]/g,"")); return !isNaN(v)&&Math.abs(v-parseFloat(k[0]))<=(q.tol||0)+1e-9;}
  if(q.type==="order"||q.type==="matrix"||q.type==="cloze") return given.join("|")===k.join("|");
  return given.slice().sort().join("|")===k.slice().sort().join("|");}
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
var QNAME={mc:"Multiple choice",sata:"Select all that apply",calc:"Calculation",order:"Put in order",matrix:"Matrix",cloze:"Drop-down",bowtie:"Bow-tie"};
function qCard(q){
  var AZ="abcdefghij", T=q.type||"mc", box=el("div",{class:"q",id:"card-"+q.id}), name="Q"+M.chapter+"-"+(q.n<10?"0":"")+q.n;
  box.appendChild(el("div",{class:"q-meta"},'<span class="tag">'+name+'</span><span class="tag'+(q.tag==="RN"?" rn":"")+'">'+(q.tag==="RN"?"RN":"Core")+'</span><span class="tag">'+QNAME[T]+'</span><span class="tag">'+q.level+'</span>'));
  if(q.data) box.appendChild(el("div",{class:"q-data"},q.data));
  var fs=el("fieldset"); fs.appendChild(el("legend",null,q.stem)); box.appendChild(fs);
  function sel(list,lab){var s=el("select",{"aria-label":lab}); s.appendChild(el("option",{value:""},"Choose")); list.forEach(function(o){s.appendChild(el("option",{value:o[0]},o[1]));}); return s;}
  function choices(into,opts,type,nm,pre){opts.forEach(function(o,i){var L=AZ[i], lab=el("label",{class:"opt"}), inp=el("input",{type:type,name:nm,value:pre+L});
    lab.appendChild(inp); lab.appendChild(el("span",{class:"let"},L.toUpperCase()+".")); lab.appendChild(el("span",null,o)); into.appendChild(lab);});}
  if(T==="mc"||T==="sata") choices(fs,q.opts,T==="sata"?"checkbox":"radio","opt-"+q.id,"");
  else if(T==="calc"){var lb=el("label",{class:"opt"},"<span>Your answer</span>"); lb.appendChild(el("input",{class:"num",type:"text",inputmode:"decimal",autocomplete:"off"})); lb.appendChild(el("span",null,q.unit)); fs.appendChild(lb);}
  else if(T==="order"){fs.appendChild(el("p",{class:"small"},"Give each step its place in the order.")); q.opts.forEach(function(o,i){var d=el("div",{class:"opt pick"}), L=AZ[i].toUpperCase();
    d.appendChild(sel(q.opts.map(function(_,j){return [j,String(j+1)];}),"Place of step "+L)); d.appendChild(el("span",{class:"let"},L+".")); d.appendChild(el("span",null,o)); fs.appendChild(d);});}
  else if(T==="matrix"){var t='<table class="qtab"><thead><tr><th scope="col">Choose one for each row</th>'+q.cols.map(function(c){return '<th scope="col">'+c+'</th>';}).join("")+'</tr></thead><tbody>';
    q.rows.forEach(function(r,i){t+='<tr><th scope="row">'+(i+1)+'. '+r+'</th>'+q.cols.map(function(c,j){return '<td><label><input type="radio" name="m-'+q.id+'-'+i+'" value="'+j+'" aria-label="'+strip("Row "+(i+1)+": "+c).replace(/"/g,"&quot;")+'"><span>'+c+'</span></label></td>';}).join("")+'</tr>';}); fs.appendChild(el("div",{class:"tbl"},t+'</tbody></table>'));}
  else if(T==="cloze"){var p=el("p",{class:"cloze"}); q.text.split(/\[\[\d\]\]/).forEach(function(s,i){p.appendChild(el("span",null,s)); if(i<q.drops.length) p.appendChild(sel(q.drops[i].map(function(o,j){return [j,o];}),"Blank "+(i+1)));}); fs.appendChild(p);}
  else q.groups.forEach(function(g,i){var f=el("fieldset",{class:"grp"}); f.appendChild(el("legend",null,g.label+" (choose "+g.ans.length+")")); choices(f,g.opts,g.ans.length>1?"checkbox":"radio","g-"+q.id+"-"+i,String(i)); fs.appendChild(f);});
  function read(){
    var sl=[].slice.call(box.querySelectorAll("select"));
    if(T==="calc"){var v=box.querySelector(".num").value.trim(); return v?[v]:null;}
    if(T==="cloze"){var c=sl.map(function(s){return s.value;}); return c.indexOf("")>-1?null:c;}
    if(T==="order"){var o=[],full=true; sl.forEach(function(s,i){if(s.value===""||o[+s.value]) full=false; else o[+s.value]=AZ[i];}); return full?o:null;}
    var g=[].slice.call(box.querySelectorAll("input:checked")).map(function(i){return i.value;});
    if(T==="matrix") return g.length===q.rows.length?g:null;
    if(T==="bowtie") return q.groups.every(function(x,i){return g.filter(function(y){return y[0]===String(i);}).length===x.ans.length;})?g:null;
    return g.length?g:null;}
  var MISS={calc:"Type a number first.",order:"Give every step a different place first.",matrix:"Choose one answer in every row first.",cloze:"Fill every blank first.",bowtie:"Choose the number asked for in each list first."};
  function lock(on){box.querySelectorAll("input,select").forEach(function(x){x.disabled=on;});}
  function mark(e,ok){e.classList.add(ok?"good":"bad");}
  var row=el("div",{class:"btn-row"}), chk=el("button",{class:"btn primary",type:"button"},"Check answer"), rst=el("button",{class:"btn",type:"button"},"Try again");
  row.appendChild(chk); row.appendChild(rst); box.appendChild(row);
  var fb=el("div",{class:"feedback",role:"status","aria-live":"polite"}); fb.hidden=true; box.appendChild(fb);
  function show(given){
    var ok=correct(q,given), k=q.key, sl=[].slice.call(box.querySelectorAll("select"));
    if(T==="mc"||T==="sata"||T==="bowtie") box.querySelectorAll(".opt").forEach(function(lab){var i=lab.querySelector("input"), v=i.value; i.checked=given.indexOf(v)>-1;
      lab.classList.remove("correct","wrong"); if(k.indexOf(v)>-1) lab.classList.add("correct"); else if(i.checked) lab.classList.add("wrong");});
    if(T==="calc"){var n=box.querySelector(".num"); n.value=given[0]; mark(n,ok);}
    if(T==="cloze") sl.forEach(function(s,i){s.value=given[i]; mark(s,given[i]===k[i]);});
    if(T==="order") sl.forEach(function(s,i){var at=given.indexOf(AZ[i]); s.value=String(at); mark(s,k[at]===AZ[i]);});
    if(T==="matrix") q.rows.forEach(function(_,i){box.querySelectorAll('input[name="m-'+q.id+'-'+i+'"]').forEach(function(r){r.checked=r.value===given[i]; if(r.value===k[i]) mark(r,true); else if(r.checked) mark(r,false);});});
    lock(true); fb.hidden=false; fb.className="feedback "+(ok?"ok":"no");
    fb.innerHTML='<p class="verdict">'+(ok?"Correct.":"Not quite.")+' The answer is '+q.answer+'.</p><div>'+q.rat+'</div>'; chk.disabled=true;
  }
  chk.addEventListener("click",function(){
    var given=read(); if(!given){fb.hidden=false; fb.className="feedback"; fb.innerHTML='<p class="verdict">'+(MISS[T]||"Choose an answer first.")+'</p>'; return;}
    ST.ans[q.id]={given:given,ok:correct(q,given)}; save(); show(given); renderToc(cur);});
  rst.addEventListener("click",function(){
    delete ST.ans[q.id]; save(); lock(false);
    box.querySelectorAll(".opt").forEach(function(l){l.classList.remove("correct","wrong");});
    box.querySelectorAll("input,select").forEach(function(x){x.classList.remove("good","bad"); if(x.type==="radio"||x.type==="checkbox") x.checked=false; else x.value="";});
    fb.hidden=true; chk.disabled=false; renderToc(cur);});
  if(ST.ans[q.id]) show(ST.ans[q.id].given);
  return box;
}
function renderHome(){
  var h='<div class="hero"><p class="kicker">Chapter '+M.chapter+'</p><h1>'+M.title+'</h1><p class="by">'+M.book+'<br>'+M.author+'</p><p class="small">'+M.version+' · '+M.licence+'</p>'+
  '<div class="btn-row"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#terms">Key terms</a><a class="btn" href="#case-1">Anchor case</a></div></div>';
  h+='<p>'+(M.intro||'')+'</p>';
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
  document.title=(p.kind==="home"?"Chapter "+M.chapter+": "+M.title:p.title+" | Chapter "+M.chapter+": "+M.title)+" | "+M.book;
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

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-site-tidy*/
if(OSN_PAGE.not.indexOf("osn-site-tidy") < 0) try{

/* Site tidy: runs after the chapter has drawn a page. It gives every chapter the same opening page and the same tab titles. */
(function(){
  "use strict";
  var CFG = OSN_PAGE["osn-site-tidy.0"];
  var DECK = CFG.deck, BOOK = "Clinical Nursing Skills: A Canadian Open Text", THEME_FIX = !!CFG.themeFix;
  var D; try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  var M = D.meta || {}, N = parseInt(M.chapter, 10), CH = "Chapter " + N + ": " + M.title;
  var main = document.querySelector("main"); if(!main) return;
  var PAGES = (D.pages || []).filter(function(p){ return p.id !== "home"; });
  var KEEP = "nav.pager, #pager, .pager, footer, .osn-footer";
  function has(id){ return PAGES.some(function(p){ return p.id === id; }); }
  function esc(s){ return String(s == null ? "" : s).replace(/[&<>"]/g, function(c){ return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]; }); }
  function label(el){ return (el.textContent || "").replace(/[←-⇿⬇⮕▶▸]/g, "").replace(/\s+/g, " ").trim(); }
  function isHome(){ var h = location.hash.replace(/^#\/?/, ""); return h === "" || h === "home"; }
  function heading(){ return main.querySelector("h1") || main.querySelector(".hero h2, .cover h2") || main.querySelector("h2"); }
  var want = "";
  function setTitle(t){ want = t; if(document.title !== t) document.title = t; }

  /* ---------- the one opening page every chapter shares ---------- */
  function buildHome(){
    var first = PAGES.length ? PAGES[0].id : "outcomes";
    var nq = (D.questions || []).length, nt = (D.terms || []).length;
    var h = '<p class="osn-kicker">' + esc(BOOK) + '</p>' +
      '<h1 class="osn-h1">' + esc(CH) + '</h1>' +
      '<p class="osn-by">' + [M.author, M.org, M.version, M.licence].filter(Boolean).map(esc).join(" · ") + '</p>' +
      (M.latest ? '<p class="osn-date">Last updated: ' + esc(M.latest) + '</p>' : '') +
      '<p class="osn-x-row">' +
        '<a class="osn-x-btn primary" href="#' + esc(first) + '">Start reading →</a>' +
        (DECK ? '<a class="osn-x-btn" href="' + esc(DECK) + '" download>Lecture slides (PowerPoint)</a>' : '') +
        (has("terms") ? '<a class="osn-x-btn" href="#terms">Key terms</a>' : '') +
        (has("case-1") ? '<a class="osn-x-btn" href="#case-1">Anchor case</a>' : '') +
      '</p>';
    (CFG.intro || []).forEach(function(t){ h += '<p class="osn-lead">' + esc(t) + '</p>'; });
    if(M.review) h += '<p class="osn-note"><strong>Clinical review:</strong> ' + M.review.text + '</p>';
    h += '<details class="osn-howto"><summary>How to use this chapter</summary><ul class="osn-how">' +
      OSN_PAGE["osn-site-tidy.1"] +
      '' +
      '<li>Test yourself with the unfolding case and ' + nq + ' practice questions. Questions tagged <strong>Core</strong> are for all students; questions tagged <strong>RN</strong> describe more complex, less predictable client situations. Every question has a rationale.</li>' +
      '<li>Use the search box to find any term in the chapter, and the Key Terms page to study ' + nt + ' terms as flashcards.</li>' +
      '<li>Your progress and answers are saved in this browser on this device only.</li></ul></details>';
    h += '<h2 class="osn-h2">In this chapter</h2><ul class="osn-toc">' +
      PAGES.map(function(p){ return '<li><a href="#' + esc(p.id) + '">' + esc(p.title) + '</a></li>'; }).join("") + '</ul>';
    var w = document.createElement("div");
    w.className = "osn-open"; w.innerHTML = h;
    return w;
  }
  function isKeep(n){ return n.nodeType === 1 && n.matches(KEEP); }
  function holdsKeep(n){ return n.nodeType === 1 && !!n.querySelector(KEEP); }
  /* hide, never delete: the chapter's own code may still hold on to these elements */
  function hideRest(node, block){
    Array.prototype.slice.call(node.childNodes).forEach(function(c){
      if(c === block || isKeep(c)) return;
      if(c.nodeType === 3){
        if(!c.data.trim()) return;
        var s = document.createElement("span"); node.replaceChild(s, c); s.appendChild(c); c = s;
      }
      if(c.nodeType !== 1) return;
      if(c.contains(block) || holdsKeep(c)) { hideRest(c, block); return; }
      if(!c.hasAttribute("data-osn-hid")){ c.setAttribute("data-osn-hid", ""); c.style.setProperty("display", "none", "important"); }
    });
  }
  function unhide(){
    var b = main.querySelector(".osn-open"); if(b) b.parentNode.removeChild(b);
    Array.prototype.forEach.call(main.querySelectorAll("[data-osn-hid]"), function(e){ e.removeAttribute("data-osn-hid"); e.style.removeProperty("display"); });
  }
  function syncDark(){
    var b = main.querySelector(".osn-open"); if(!b) return;
    var c = (getComputedStyle(b).color.match(/[\d.]+/g) || [0,0,0]);
    b.classList.toggle("osn-dark", (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) > 140);
  }
  function homeDrawn(){
    var h1 = heading(); if(!h1) return false;
    var t = label(h1).toLowerCase();
    var home = (D.pages || []).filter(function(p){ return p.id === "home"; })[0];
    return t === String(M.title).toLowerCase() || /^chapter\s+\d+\b/.test(t) || !!(home && home.title && t === String(home.title).toLowerCase().trim());
  }
  function tidy(){
    var block = main.querySelector(".osn-open");
    if(isHome()){
      if(!block){
        if(!homeDrawn()) return;
        var h1 = heading(), top = h1;
        while(top.parentNode && top.parentNode !== main) top = top.parentNode;
        block = buildHome();
        var wrap = top !== h1 && (top.tagName === "ARTICLE" || /\b(page|content)\b/.test(top.className || "") || /^(page|content)$/.test(top.id || ""));
        if(wrap) top.insertBefore(block, top.firstChild); else main.insertBefore(block, main.firstChild);
      }
      hideRest(main, block);
      syncDark();
      setTitle(CH + " · " + BOOK);
    } else {
      if(block || main.querySelector("[data-osn-hid]")) unhide();
      var hh = heading();
      if(hh) setTitle(label(hh) + " · " + CH + " · " + BOOK);
    }
  }
  function run(){ obs.disconnect(); try { tidy(); } finally { obs.observe(main, {childList:true, subtree:true}); } }
  var obs = new MutationObserver(run);
  window.addEventListener("hashchange", function(){ setTimeout(run, 0); });
  run();
  /* follow theme changes so the opening page keeps readable colours */
  new MutationObserver(syncDark).observe(document.documentElement, {attributes:true, attributeFilter:["data-theme", "class", "style"]});
  if(window.matchMedia){ var mq = window.matchMedia("(prefers-color-scheme: dark)"); if(mq.addEventListener) mq.addEventListener("change", function(){ setTimeout(syncDark, 0); }); }
  /* some chapters set the tab title a moment after drawing the page: put ours back */
  var tEl = document.querySelector("title");
  if(tEl) new MutationObserver(function(){ if(want && document.title !== want) document.title = want; }).observe(tEl, {childList:true, characterData:true, subtree:true});

  if(THEME_FIX){
    /* This chapter's own code handles Auto, Light and Dark buttons marked data-th; one visible button cycles through them. */
    var btn = document.getElementById("themeBtn"); if(!btn) return;
    var order = ["auto", "light", "dark"];
    function cur(){ var t = document.documentElement.getAttribute("data-theme") || "auto"; return order.indexOf(t) < 0 ? "auto" : t; }
    function show(){ var t = cur(); btn.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1); btn.setAttribute("aria-label", "Colour theme: " + t + ". Activate to change."); }
    btn.addEventListener("click", function(){
      var next = order[(order.indexOf(cur()) + 1) % 3], b = document.querySelector('[data-th="' + next + '"]');
      if(b) b.click(); show();
    });
    show();
  }
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-theme-sync*/
if(OSN_PAGE.not.indexOf("osn-theme-sync") < 0) try{

/* Site-wide theme (optimize_site.py). One Light, Dark or Auto choice for the whole site, kept in localStorage "osn-theme".
   Chapters keep their own Theme button and storage: this script presses that button until the chapter matches the
   site choice, then remembers any change the reader makes. Pages without their own theme code use the footer button. */
(function(){
  var KEY = "osn-theme", root = document.documentElement, ORDER = ["auto", "light", "dark"];
  function saved(){ try { var t = localStorage.getItem(KEY); return ORDER.indexOf(t) < 0 ? null : t; } catch(e){ return null; } }
  function save(t){ try { localStorage.setItem(KEY, t); } catch(e){} }
  function current(){ var a = root.getAttribute("data-theme"); return a === "light" || a === "dark" ? a : "auto"; }
  function apply(t){ if(t === "auto") root.removeAttribute("data-theme"); else root.setAttribute("data-theme", t); }
  /* any later change, from any theme button on the page, becomes the site-wide choice */
  function watch(){ new MutationObserver(function(){ if(!paper) save(current()); }).observe(root, {attributes: true, attributeFilter: ["data-theme"]}); }
  var want = saved(), chapter = !!document.getElementById("data"), paper = false, was;
  /* paper is white: print in the light colours, then go back to the reader's own */
  addEventListener("beforeprint", function(){ if(paper) return; was = current(); paper = true; apply("light"); });
  addEventListener("afterprint", function(){ if(!paper) return; apply(was); setTimeout(function(){ paper = false; }, 0); });
  var btn = document.getElementById("themeBtn") || document.getElementById("theme-btn") || document.getElementById("theme");
  if(chapter && (!btn || btn.hasAttribute("data-osn-theme"))){
    btn = null;
    var all = document.querySelectorAll("button");
    for(var k = 0; k < all.length && !btn; k++){ if(/^Theme\b/.test(all[k].textContent.trim())) btn = all[k]; }
  }
  if(chapter && (btn || document.querySelector("[data-th]"))){
    /* a chapter: wait until its own code has finished setting up, then use its controls,
       so its button label and its own storage stay right */
    var sync = function(){
      if(want && current() !== want){
        for(var i = 0; btn && i < 3 && current() !== want; i++) btn.click();
        var direct = document.querySelector('[data-th="' + want + '"]');
        if(direct && current() !== want) direct.click();
        if(current() !== want) apply(want);
      }
      watch();
    };
    if(document.readyState === "complete") setTimeout(sync, 0);
    else window.addEventListener("load", function(){ setTimeout(sync, 0); });
  } else {
    if(want) apply(want);
    if(btn){
      var label = function(){ var t = current(); btn.textContent = "Theme: " + t.charAt(0).toUpperCase() + t.slice(1); };
      label();
      btn.addEventListener("click", function(){ var t = ORDER[(ORDER.indexOf(current()) + 1) % 3]; apply(t); save(t); label(); });
    }
    watch();
  }
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-one-h1*/
if(OSN_PAGE.not.indexOf("osn-one-h1") < 0) try{

/* One main heading for screen readers on every page of a chapter (optimize_site.py). When the page on screen has
   no main heading of its own, a hidden one with the chapter title is used; when it has one, the hidden one is
   switched off, so a screen reader never hears two. */
(function(){
  var main = document.querySelector("main"); if(!main) return;
  var D; try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  var M = D.meta || {}, h = null;
  for(var n = document.body.firstElementChild; n; n = n.nextElementSibling){ if(n.tagName === "H1" && n !== main){ h = n; break; } }
  if(!h){
    h = document.createElement("h1");
    h.textContent = (M.label || ("Chapter " + M.chapter)) + ": " + M.title;
    h.style.cssText = "position:absolute!important;width:1px!important;height:1px!important;padding:0!important;margin:-1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important;border:0!important";
    main.parentNode.insertBefore(h, main);
  }
  var top = document.querySelector("header.osn-header");      /* inside a landmark, where every screen reader looks */
  if(top && !top.contains(h)) top.appendChild(h);
  Array.prototype.forEach.call(document.querySelectorAll("body>.topbar:not([role])"), function(e){ e.setAttribute("role", "region"); e.setAttribute("aria-label", "Chapter bar"); });
  function shown(e){ return !e.closest("[data-osn-hid]") && e.getClientRects().length > 0; }
  function sync(){
    /* a chapter title shown as a main heading outside the page area (for example in the chapter menu) is a label */
    Array.prototype.forEach.call(document.querySelectorAll("h1"), function(e){ if(e !== h && !main.contains(e) && !e.hasAttribute("role")) e.setAttribute("role", "none"); });
    var own = Array.prototype.some.call(main.querySelectorAll("h1"), shown);
    if(h.hidden !== own) h.hidden = own;
    levels(own);
    names();
    Array.prototype.forEach.call(document.querySelectorAll("nav h3,nav h4"), function(e){ e.setAttribute("aria-level", 2); });      /* labels in the chapter menu, which some chapters redraw */
  }
  /* Two boxes of one kind on a page: the second is announced as "Advanced 2". An empty corner cell of a table gets the hidden word "Item". */
  function names(){
    var seen = {};
    Array.prototype.forEach.call(main.querySelectorAll("aside[aria-label]"), function(e){
      var t = e.getAttribute("data-osn-label") || e.getAttribute("aria-label");
      seen[t] = (seen[t] || 0) + 1;
      if(seen[t] > 1){ e.setAttribute("data-osn-label", t); e.setAttribute("aria-label", t + " " + seen[t]); }
    });
    Array.prototype.forEach.call(main.querySelectorAll("th:empty"), function(e){
      var s = document.createElement("span"); s.textContent = "Item";
      s.style.cssText = "position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0,0,0,0)!important;white-space:nowrap!important";
      e.appendChild(s);
    });
  }
  /* Screen readers move through a page by heading level, so no level may be skipped: a box title (h4) straight under the
     page title (h1) is announced as level 2. The look does not change. */
  function levels(own){
    var open = [];
    Array.prototype.forEach.call(main.querySelectorAll("h1,h2,h3,h4,h5,h6"), function(e){
      if(!shown(e) || e.getAttribute("role") === "none") return;
      var n = +e.tagName.charAt(1);
      while(open.length && open[open.length - 1] >= n) open.pop();
      open.push(n);
      var at = n === 1 ? 1 : Math.max(2, open.length + (own ? 0 : 1));
      if(at === n) e.removeAttribute("aria-level"); else if(e.getAttribute("aria-level") !== String(at)) e.setAttribute("aria-level", at);
    });
  }
  new MutationObserver(sync).observe(main, {childList: true, subtree: true});
  window.addEventListener("hashchange", function(){ setTimeout(sync, 0); });
  sync();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-names*/
if(OSN_PAGE.not.indexOf("osn-names") < 0) try{

/* Spoken names that match the words on screen (WCAG 2.5.3 Label in Name), added by optimize_site.py.
   Voice control users say what they see ("click Theme"), so a button or link whose hidden name
   (aria-label) leaves out its visible words cannot be reached that way. Such controls are named by their own
   words instead, including when a chapter changes a name later (a flipped flash card, a new theme, a score). */
(function(){
  "use strict";
  function words(s){ return String(s || "").toLowerCase().replace(/[^0-9a-z\u00c0-\u024f]+/g, " ").trim(); }
  function shows(c){ var cs = getComputedStyle(c); return cs.display !== "none" && cs.visibility !== "hidden"; }
  /* the words on screen, joined the way checkers join them */
  function seen(el){
    var t = "";
    (function walk(n){
      for(var c = n.firstChild; c; c = c.nextSibling){
        if(c.nodeType === 3) t += c.data;
        else if(c.nodeType === 1 && shows(c)) walk(c);
      }
    })(el);
    return t.replace(/\s+/g, " ").trim();
  }
  function hasText(n){ return /[0-9A-Za-z\u00c0-\u024f]/.test(n.textContent || ""); }
  /* put a space between pieces of text that sit side by side, so "Term" + "abscess" is read as two words */
  function spaceOut(el){
    for(var c = el.firstChild; c; c = c.nextSibling){
      var nx = c.nextSibling;
      if(c.nodeType === 1) spaceOut(c);
      if(!nx || (c.nodeType !== 1 && nx.nodeType !== 1)) continue;
      if(!(c.textContent || "").trim() || !(nx.textContent || "").trim()) continue;
      if(/\s$/.test(c.textContent) || /^\s/.test(nx.textContent)) continue;
      el.insertBefore(document.createTextNode(" "), nx);
    }
  }
  function fix(el){
    var label = el.getAttribute("aria-label");
    if(label === null) return;
    var v = seen(el);
    if(!v || words(label).indexOf(words(v)) >= 0) return;
    var header = el.closest("header, .osn-header");
    /* a short logo such as "ON" that repeats a link beside it: hide the copy from assistive technology */
    if(v.length <= 3 && header){
      var links = header.querySelectorAll("a[href]");
      for(var i = 0; i < links.length; i++){
        if(links[i] !== el && links[i].getAttribute("href") === el.getAttribute("href") && seen(links[i]).length > 3){
          el.removeAttribute("aria-label"); el.setAttribute("aria-hidden", "true"); el.setAttribute("tabindex", "-1");
          return;
        }
      }
      el.setAttribute("aria-label", v + ": " + label);
      return;
    }
    /* everything else is named by its own words: hidden words that are shown on screen are read out too */
    el.removeAttribute("aria-label");
    var hidden = el.querySelectorAll('[aria-hidden="true"]');
    for(var j = 0; j < hidden.length; j++){ if(hasText(hidden[j]) && shows(hidden[j])) hidden[j].removeAttribute("aria-hidden"); }
    spaceOut(el);
  }
  /* only controls whose name comes from their words: links, buttons and their look-alikes */
  var CONTROLS = 'a[href][aria-label], button[aria-label], summary[aria-label], [role="button"][aria-label], [role="link"][aria-label], [role="tab"][aria-label], [role="menuitem"][aria-label], [role="option"][aria-label]';
  function scan(root){
    if(root.nodeType !== 1) return;
    var list = root.querySelectorAll(CONTROLS);
    for(var i = 0; i < list.length; i++) fix(list[i]);
  }
  var queued = false;
  function soon(){ if(queued) return; queued = true; setTimeout(function(){ queued = false; scan(document.body); }, 0); }
  new MutationObserver(soon).observe(document.body, {subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ["aria-label"]});
  if(document.readyState === "complete") scan(document.body); else window.addEventListener("load", function(){ scan(document.body); });
  scan(document.body);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-side-menu*/
if(OSN_PAGE.not.indexOf("osn-side-menu") < 0) try{

/* One side menu for every chapter (optimize_site.py). Each chapter was built with its own menu markup; this names the
   parts so one style fits them all, and draws one progress bar from the chapter's own "1 of 19 pages read" line.
   The chapter's own line is only hidden from view, so its code and its screen-reader announcements still work. */
(function(){
  var side = document.getElementById("side"), q = document.getElementById("q"), toc = document.getElementById("toc");
  if(!side || !q || !toc) return;
  /* The same page stands under the same heading in every menu: Summary ends "Chapter", Key Terms begins "Study" */
  function sort(){
    var L = [].filter.call(toc.querySelectorAll("ul,ol"), function(u){ return !u.parentElement.closest("li"); }), c = L[0], s = L[1];
    function is(li, w){ var x = li && li.querySelector("a"); return !!x && x.getAttribute("href") === w; }
    if(!c || !s) return;
    if(is(s.firstElementChild, "#summary")) c.append(s.firstElementChild);
    if(is(c.lastElementChild, "#terms")) s.prepend(c.lastElementChild);
  }
  sort(); new MutationObserver(sort).observe(toc, {childList: true, subtree: true});
  /* The menu scrolls by itself: when another page opens, bring its line into view. Leave it alone at any other time, so it never moves under the reader's hand. */
  var last = "", soon = 0;
  function show(){
    var a = toc.querySelector("[aria-current]"), s = toc;
    if(!a || a.getAttribute("href") === last || !a.getClientRects().length) return;
    while(s && s !== document.body && !/auto|scroll/.test(getComputedStyle(s).overflowY)) s = s.parentElement;
    if(!s || s === document.body) return;
    var r = a.getBoundingClientRect(), b = s.getBoundingClientRect(), low = Math.min(b.bottom, innerHeight);
    if(b.right <= 0 || b.left >= innerWidth) return;   /* the menu of a phone, while it is closed */
    last = a.getAttribute("href");
    if(r.top < Math.max(b.top, 0) + 8 || r.bottom > low - 8) s.scrollTo({top: s.scrollTop + r.top - b.top - (low - b.top) / 2, behavior: "instant"});
  }
  function later(){ clearTimeout(soon); soon = setTimeout(show, 60); }
  new MutationObserver(later).observe(toc, {childList: true, subtree: true, attributes: true, attributeFilter: ["aria-current"]});
  new IntersectionObserver(later).observe(toc); addEventListener("load", later); later();
  /* On a phone the menu opens at the page being read. In a few chapters it opens above the text and the whole page scrolls. */
  document.addEventListener("click", function(e){
    if(!e.target.closest || !e.target.closest(".osn-header button,.menu-btn")) return;
    setTimeout(function(){
      last = ""; show();
      var on = document.activeElement, a = toc.querySelector("[aria-current]"), r = a && a.getClientRects().length && a.getBoundingClientRect();
      if(r && getComputedStyle(side).position === "static" && innerWidth < 900 && (r.top < 60 || r.bottom > innerHeight)) scrollBy({top: r.top - innerHeight / 2, behavior: "instant"});
      if(r && side.contains(on) && on !== a) a.focus({preventScroll: true});   /* chapters that move the keyboard into the menu: to the same line */
    }, 120);
  });
  var parts = [], kids = side.children, i, e;
  for(i = 0; i < kids.length; i++){
    e = kids[i];
    if(e === toc || e === q || e.contains(q) || e.tagName === "LABEL") break;
    if(!e.classList.contains("portal-nav-row")) parts.push(e);
  }
  /* one chapter keeps the book and chapter names together in a box */
  if(parts.length && parts[0].classList.contains("brand") && parts[0].children.length === 2)
    parts = [parts[0].children[0], parts[0].children[1]].concat(parts.slice(1));
  if(parts.length < 3) return;
  var olds = parts.slice(2);
  function read(){
    var t = olds.map(function(o){ return o.textContent; }).join(" ");
    return { p: /(\d+) of (\d+) pages/.exec(t), q: /(\d+) of (\d+) questions/.exec(t) };
  }
  var box = document.createElement("div");
  box.className = "osn-s-prog"; box.setAttribute("aria-hidden", "true");
  box.innerHTML = '<span class="osn-s-track"><i></i></span><span></span>';
  function draw(){
    var r = read(); if(!r.p) return false;
    box.querySelector("i").style.width = (100 * r.p[1] / r.p[2]) + "%";
    box.lastChild.textContent = r.p[0] + " read" + (r.q ? " \u00b7 " + r.q[1] + " of " + r.q[2] + " correct" : "");
    return true;
  }
  function start(){
    if(!draw()) return false;   /* no progress line yet, or wording this does not know: leave the menu as it was */
    parts[0].classList.add("osn-s-book"); parts[1].classList.add("osn-s-chap");
    olds.forEach(function(o){ o.classList.add("osn-s-old"); });
    q.parentNode === side ? side.insertBefore(box, olds[0]) : olds[0].parentNode.insertBefore(box, olds[0]);
    side.classList.add("osn-side");
    var mo = new MutationObserver(draw);
    olds.forEach(function(o){ mo.observe(o, {childList: true, characterData: true, subtree: true}); });
    return true;
  }
  if(!start()) window.addEventListener("load", function(){ setTimeout(start, 0); });
  /* A word that is not in this chapter may be in another: carry it over to the search of all three books */
  var more = document.createElement("a");
  more.className = "osn-s-all"; more.hidden = true;
  q.insertAdjacentElement("afterend", more);
  function offer(){
    var v = q.value.trim();
    more.hidden = v.length < 2;
    more.href = "../search?q=" + encodeURIComponent(v);
    more.textContent = "Search all three books for \u201c" + v + "\u201d";
  }
  q.addEventListener("input", offer);
  window.addEventListener("pageshow", offer);
  /* One preview for the results of every chapter: whole words from the page itself, with the search word marked.
     The chapter still finds the pages and opens them; only the words inside each result are written again. */
  var list = side.querySelector("#results,#searchResults,#sr"), data = document.getElementById("data"), D = null, texts = {};
  if(!list || !data) return;
  function plain(html){
    var d = new DOMParser().parseFromString(String(html || ""), "text/html");
    d.querySelectorAll("script,style,svg,.sr-only,.visually-hidden").forEach(function(e){ e.remove(); });
    d.querySelectorAll("p,li,h1,h2,h3,h4,td,th,tr,div,section,figcaption,caption,summary,dt,dd,br,button").forEach(function(e){ e.after("\u2028"); });
    d.querySelectorAll("span[class],b,strong").forEach(function(e){ if(e.nextSibling && /^[\p{L}\p{N}]/u.test(e.nextSibling.textContent) && /\p{L}{3}$/u.test(e.textContent)) e.after(" "); });
    return d.body.textContent.replace(/\s*\u2028[\s\u2028]*/g, "\u2028").replace(/[^\S\u2028]+/g, " ").replace(/ ([.,;:)])/g, "$1").replace(/^\u2028|\u2028$/g, "").trim();
  }
  function words(x){ return typeof x === "string" ? (x.length > 2 ? x + " " : "") : x && typeof x === "object" ? Object.values(x).map(words).join(" ") : ""; }
  function textOf(p){
    if(texts[p.id] === undefined){
      var t = plain(p.html);
      (p.qids || []).forEach(function(i){ var x = Array.isArray(D.questions) ? D.questions.filter(function(y){ return y.id === i; })[0] : D.questions[i]; if(x) t += " " + plain(x.stem) + " " + plain(words(x.opts)); });
      if(p.kind === "terms" || p.id === "terms") (D.terms || []).forEach(function(x){ t += " " + plain(x.t + ": " + x.d); });
      texts[p.id] = t.indexOf(p.osnT) === 0 ? t.slice(p.osnT.length).trim() : t;
    }
    return texts[p.id];
  }
  function place(t, w){      /* where the word starts, at the start of a word if it can be */
    var low = t.replace(/\u0130/g, "I").toLowerCase(), i = low.indexOf(w), first = i;
    while(i > 0 && /[\p{L}\p{N}]/u.test(t.charAt(i - 1))) i = low.indexOf(w, i + 1);
    return low.length !== t.length ? -1 : i < 0 ? first : i;
  }
  function again(){
    var v = q.value.trim().toLowerCase();
    if(v.length < 2) return;
    D = D || JSON.parse(data.textContent);
    D.pages.forEach(function(p){ if(p.osnT === undefined) p.osnT = plain(p.title); });
    list.querySelectorAll("a,button").forEach(function(a){
      if(a.osnFor === v && a.querySelector(".osn-r-t")) return;
      var id = (a.getAttribute("href") || "").replace(/^[^#]*#?/, "") || a.dataset.id || a.dataset.go, said = a.textContent.replace(/\s+/g, " ").trim(),
          p = D.pages.filter(function(x){ return x.id === id; })[0] || D.pages.filter(function(x){ return said.indexOf(x.osnT) === 0; }).sort(function(x, y){ return y.osnT.length - x.osnT.length; })[0];
      if(!p) return;
      var t = textOf(p), w = v, i = place(t, w);
      if(i < 0) v.split(/\s+/).filter(function(x){ return x.length > 2; }).some(function(x){ i = place(t, w = x); return i >= 0; });
      var name = document.createElement("b"); name.className = "osn-r-t"; name.textContent = p.osnT;
      a.textContent = ""; a.append(name); a.osnFor = v; a.classList.add("osn-r");
      if(i < 0){      /* say where it is without showing the answer */
        var why = (p.qids || []).some(function(n){ var x = D.questions.filter(function(y){ return y.id === n; })[0]; return x && place(plain(words(x.rat)), v) >= 0; });
        if(why){ var note = document.createElement("span"); note.className = "osn-r-s"; note.textContent = "In the explanation of an answer"; a.append(note); }
        return;
      }
      var s = i < 50 ? 0 : t.indexOf(" ", i - 50) + 1, e = Math.min(t.length, i + w.length + 80), line = t.lastIndexOf("\u2028", i - 1) + 1, stop = 0;
      if(s > i) s = i;
      if(line > s) s = line; stop = t.indexOf("\u2028", Math.max(i + w.length, s + 60));      /* a preview starts in the word's own paragraph or table cell */
      if(stop > 0 && stop < e) e = stop;
      while(e < t.length && !/\s/.test(t.charAt(e))) e++;
      var some = document.createElement("span"), m = document.createElement("mark"); some.className = "osn-r-s"; m.textContent = t.slice(i, i + w.length);
      some.append((s && s !== line ? "\u2026 " : "") + t.slice(s, i), m, t.slice(i + w.length, e).replace(/\u2028/g, " ") + (e < t.length && e !== stop ? " \u2026" : ""));
      a.append(some);
    });
  }
  new MutationObserver(again).observe(list, {childList: true, subtree: true});
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-place*/
if(OSN_PAGE.not.indexOf("osn-place") < 0) try{

/* Remembers the last page opened in each chapter, on this device only, for "Continue reading" on the homepage
   (optimize_site.py), and how much of it was read, for the chapter lists. Kept in localStorage "osn-places", newest first. */
(function(){
  var KEY = "osn-places", D = null;
  if(!/^http/.test(location.protocol)) return;
  function note(){
    var id = decodeURIComponent(location.hash.slice(1));
    if(!id || id === "home") return;   /* the opening page is not a place to come back to */
    try {
      D = D || JSON.parse(document.getElementById("data").textContent);
      var page = D.pages.filter(function(p){ return p.id === id; })[0];
      if(!page) return;
      var M = D.meta, side = document.getElementById("side");
      var n = /(\d+) of (\d+) pages/.exec(side ? side.textContent : "");
      var path = location.pathname.replace(/\.html$/, "");
      var box = document.createElement("div"); box.innerHTML = page.title || "";
      var all = JSON.parse(localStorage.getItem(KEY) || "[]").filter(function(x){ return x.u !== path; });
      all.unshift({ u: path, p: id, c: M.label || "Chapter " + M.chapter, t: M.title, h: box.textContent, n: n ? +n[1] : 0, of: n ? +n[2] : 0 });
      localStorage.setItem(KEY, JSON.stringify(all.slice(0, 100)));
    } catch(e){}
  }
  function soon(){ setTimeout(note, 60); }   /* after the chapter has drawn the page and counted it */
  window.addEventListener("hashchange", soon);
  window.addEventListener("pagehide", note);   /* the count may have gone up since */
  soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-found*/
if(OSN_PAGE.not.indexOf("osn-found") < 0) try{

/* The Search page adds ?find=word|other word to a chapter's address (optimize_site.py). This goes to the first place
   the words appear on that page and highlights them all. It changes nothing in the text itself. */
(function(){
  var m = /[?&]find=([^&]+)/.exec(location.search), main = document.querySelector("main");
  if(!m || !main || !document.createTreeWalker) return;
  var words = [], moved = false, lit = window.CSS && CSS.highlights && window.Highlight;
  try { words = decodeURIComponent(m[1].replace(/\+/g, " ")).split("|").filter(function(w){ return w.length > 1; }).slice(0, 12); } catch(e){ return; }
  if(!words.length) return;
  function plain(s){   /* one character out for each one in, so places in the text stay the same */
    return s.replace(/[\s\S]/g, function(c){ var d = c.normalize ? c.normalize("NFKD").charAt(0).toLowerCase() : c.toLowerCase(); return d.length === 1 ? d : c; });
  }
  function isWord(c){ return !!c && /[a-z0-9]/.test(c); }
  /* The text of each paragraph, heading, list item or cell as one piece, because PaCO<sub>2</sub> is two */
  function pieces(){
    var out = [], w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT), n, last = null;
    var at = document.getElementById(location.hash.slice(1));   /* a heading inside a long page */
    var head = at && /^H[1-6]$/.test(at.tagName) ? at : [].filter.call(main.querySelectorAll("h1,h2"), function(h){ return h.offsetParent; })[0];
    while((n = w.nextNode())){
      var el = n.parentElement;
      if(head && head.compareDocumentPosition(n) & 2) continue;   /* above the heading */
      if(!el || el.closest("script,style,h1,.osn-kicker,[aria-hidden=true]") || !el.offsetParent) continue;
      var box = el.closest("p,li,td,th,h2,h3,h4,h5,dt,dd,figcaption,summary,button,div,section") || main;
      if(!last || last.box !== box) out.push(last = {box: box, text: "", nodes: []});
      last.nodes.push([last.text.length, n]); last.text += n.data;
    }
    return out;
  }
  function spot(piece, at, isEnd){
    for(var i = piece.nodes.length - 1; i > 0; i--) if(piece.nodes[i][0] < at || (!isEnd && piece.nodes[i][0] === at)) break;
    return [piece.nodes[i][1], at - piece.nodes[i][0]];
  }
  function look(){
    var out = [];
    pieces().forEach(function(piece){
      var hay = plain(piece.text);
      words.forEach(function(t){
        for(var i = hay.indexOf(t); i >= 0 && out.length < 400; i = hay.indexOf(t, i + t.length)){
          var end = i + t.length;
          if(isWord(t.charAt(0)) && isWord(hay.charAt(i - 1))) continue;
          if(t.length <= 4 && isWord(t.charAt(t.length - 1)) && isWord(hay.charAt(end)) && !(hay.charAt(end) === "s" && !isWord(hay.charAt(end + 1)))) continue;
          if(t === "ms" && hay.charAt(end) === ".") continue;
          var r = document.createRange(), s = spot(piece, i, false), e = spot(piece, end, true);
          r.setStart(s[0], s[1]); r.setEnd(e[0], e[1]); out.push(r);
        }
      });
    });
    return out.sort(function(x, y){ return x.compareBoundaryPoints(Range.START_TO_START, y); });
  }
  function show(){
    var found = look();
    if(!found.length) return;
    if(lit){
      var st = document.createElement("style");
      st.textContent = "::highlight(osn-found){background-color:#FFE08A;color:#1F2933}";
      document.head.appendChild(st);
      CSS.highlights.set("osn-found", new Highlight(...found));
    }
    if(moved) return;
    var y = found[0].getBoundingClientRect().top + window.pageYOffset - window.innerHeight * 0.3;
    if(y > 60) window.scrollTo(0, y);
  }
  ["wheel", "touchmove", "keydown"].forEach(function(e){ window.addEventListener(e, function(){ moved = true; }, {passive: true, once: true}); });
  function start(){ setTimeout(show, 350); }   /* after the page has set its text beside its figures */
  if(document.readyState === "complete") start(); else window.addEventListener("load", start);
  window.addEventListener("hashchange", function(){   /* another page of the chapter: the search is over */
    if(lit) CSS.highlights.delete("osn-found");
    try { history.replaceState(history.state, "", location.pathname + location.hash); } catch(e){}
  });
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-next-chapter*/
if(OSN_PAGE.not.indexOf("osn-next-chapter") < 0) try{

/* The last page of a chapter gets a link to the next chapter, beside "Previous" (optimize_site.py) */
(function(){
  var NEXT = OSN_PAGE["osn-next-chapter.0"];
  function add(){
    var pager = document.querySelector("main .pager") || document.querySelector(".pager");
    if(!pager || pager.querySelectorAll("a").length !== 1 || location.hash.slice(1) !== NEXT.last) return;
    var a = document.createElement("a"), s = document.createElement("small");
    a.className = "next"; a.rel = "next"; a.href = NEXT.file;
    s.textContent = "Next chapter \u2192"; a.appendChild(s); a.appendChild(document.createTextNode(NEXT.title));
    pager.appendChild(a);
  }
  function soon(){ setTimeout(add, 0); }   /* after the chapter has drawn the page */
  window.addEventListener("hashchange", soon);
  if(document.readyState === "complete") soon(); else window.addEventListener("load", soon);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-again*/
if(OSN_PAGE.not.indexOf("osn-again") < 0) try{

/* Under the cases and practice questions: the questions this reader has missed in the chapter, each with a link to it
   (optimize_site.py). The chapters save an answer as {ok} or {correct}; Chapter 15 saves only the choice, Chapter 23 has "res". */
(function(){
  "use strict";
  var D, main = document.querySelector("main"), go = "";
  try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  if(!main || !D.meta || !D.questions || !D.questions.length) return;
  var pageOf = {}; D.pages.forEach(function(p){ (p.qids || []).forEach(function(q){ pageOf[q] = p; }); });
  function right(st, q){
    if(st.res && q.id in st.res) return st.res[q.id];
    var a = (st.ans || st.q || {})[q.id];
    if(!a || a.done === false || a.checked === false) return null;
    if(typeof a.ok === "boolean") return a.ok;
    if(typeof a.correct === "boolean") return a.correct;
    return a.checked && a.sel && q.ans ? a.sel.slice().sort().join() === q.ans.slice().sort().join() : null;
  }
  function missed(){
    var st = {}; try { st = JSON.parse(localStorage.getItem(D.meta.store)) || {}; } catch(e){}
    return D.questions.filter(function(q){ return pageOf[q.id] && right(st, q) === false; });
  }
  function card(id){
    var re = new RegExp("(^|[^a-z0-9])" + id + "$", "i");
    return [].filter.call(main.querySelectorAll(".bk-q"), function(c){
      var i = c.querySelector("input:not([name^=qf-]),button.opt");
      return [c.id, c.getAttribute("data-q"), c.getAttribute("data-qid"), c.getAttribute("data-qf"), i && i.name].some(function(s){ return s && re.test(s); });
    })[0];
  }
  function text(h){ var e = document.createElement("div"); e.innerHTML = h; var s = e.textContent.replace(/\s+/g, " ").trim(); return s.length > 110 ? s.slice(0, 110).replace(/\s+\S*$/, "") + "…" : s; }
  function show(id, n){
    var c = card(id);
    if(!c){ if(n) setTimeout(function(){ show(id, n - 1); }, 60); return; }
    c.style.scrollMarginTop = "90px"; c.scrollIntoView({behavior: "instant"}); c.tabIndex = -1; c.focus({preventScroll: true});
  }
  function draw(){
    var here = location.hash.slice(1), p = D.pages.filter(function(p){ return p.id === here; })[0], old = main.querySelector(".osn-again");
    var list = p && (p.qids || []).length ? missed() : [], key = here + list.map(function(q){ return q.id; });
    if(old && old.getAttribute("data-key") === key) return;
    if(old) old.remove();
    if(!list.length) return;
    var pager = main.querySelector(".pager"), last = main.querySelectorAll(".bk-q"); last = last[last.length - 1];
    if(!pager && !last) return;
    var s = document.createElement("section"), h = document.createElement("h2"), t = document.createElement("p"), ul = document.createElement("ul");
    s.className = "osn-again"; s.setAttribute("data-key", key); s.setAttribute("aria-labelledby", "osn-again-h"); h.id = "osn-again-h";
    h.textContent = "Questions to go over again";
    t.textContent = "You missed " + (list.length === 1 ? "1 question" : list.length + " questions") + " in this chapter. Read the rationale, then try again.";
    list.forEach(function(q){
      var li = document.createElement("li"), a = document.createElement("a");
      a.href = "#" + pageOf[q.id].id; a.textContent = "Question " + q.n; a.setAttribute("data-again", q.id);
      li.appendChild(a); li.appendChild(document.createTextNode(": " + text(q.stem))); ul.appendChild(li);
    });
    s.append(h, t, ul);
    if(pager) pager.parentNode.insertBefore(s, pager); else last.parentNode.appendChild(s);
  }
  main.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a[data-again]");
    if(!a){ setTimeout(draw, 80); return; }
    go = a.getAttribute("data-again");
    if(a.hash === location.hash){ e.preventDefault(); show(go, 0); go = ""; }
  });
  function soon(){ setTimeout(function(){ draw(); if(go){ show(go, 20); go = ""; } }, 80); }
  window.addEventListener("hashchange", soon);
  if(document.readyState === "complete") soon(); else window.addEventListener("load", soon);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-start*/
if(OSN_PAGE.not.indexOf("osn-start") < 0) try{

/* Keyboard: a chapter opened from its start begins at the top, so the first Tab reaches "Skip to content". After a page
   turn the focus is in the text. "Skip to content" goes to the text of the open page; its address, #main, used to be
   taken for an unknown page, which opened the front page of the chapter. Added by optimize_site.py. */
(function(){
  var main = document.querySelector("main"), D; if(!main) return;
  try { D = JSON.parse(document.getElementById("data").textContent); } catch(e){ return; }
  if(!location.hash){
    document.body.tabIndex = -1; document.body.style.outline = "none";
    document.body.focus({preventScroll: true}); document.body.blur();
    document.body.removeAttribute("tabindex"); document.body.style.outline = "";
  }
  function toText(){
    if(!main.hasAttribute("tabindex")) main.tabIndex = -1;
    main.style.outline = "none"; main.focus({preventScroll: true});
  }
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a.skip-link,a.skip,a[href='#main'],a[href='#content']");
    if(!a || main.contains(a)) return;
    e.preventDefault(); e.stopPropagation();
    toText(); main.scrollIntoView({block: "start", behavior: "instant"});
  }, true);
  window.addEventListener("hashchange", function(){
    var id = location.hash.slice(1);
    if(!D.pages.some(function(p){ return p.id === id; })) return;
    setTimeout(function(){
      var a = document.activeElement;
      if(a && a !== document.body && (main.contains(a) || !/^(A|BUTTON)$/.test(a.tagName))) return;
      toText();
    }, 60);
  });
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-back*/
if(OSN_PAGE.not.indexOf("osn-back") < 0) try{

/* Back and Forward return to the line you were reading. The place is kept in the browser's own history for this tab,
   and nowhere else. A page opened from a link still starts at the top. Added by optimize_site.py. */
(function(){
  if(!window.history || !history.replaceState) return;
  var timer = 0, want = null, busy = 0, count = 0;      /* count never goes back, so an old timer cannot act on a newer page */
  function keep(){
    clearTimeout(timer); timer = 0;
    if(busy) return;
    var s = history.state && typeof history.state === "object" ? history.state : {}, y = Math.round(window.scrollY);
    if(s.osnY === y) return;
    var t = {}; for(var k in s) t[k] = s[k];
    t.osnY = y;
    try { history.replaceState(t, ""); } catch(e){}
  }
  function stop(){ busy = 0; }
  function go(y){
    var n = busy = ++count, tries = [0, 60, 180, 400, 800];
    tries.forEach(function(ms, i){
      setTimeout(function(){
        if(busy !== n) return;
        window.scrollTo({top: y, behavior: "instant"});
        if(i === tries.length - 1){ busy = 0; keep(); }
      }, ms);
    });
  }
  function read(s){ return s && typeof s.osnY === "number" && s.osnY > 0 ? s.osnY : null; }
  window.addEventListener("scroll", function(){ clearTimeout(timer); timer = setTimeout(keep, 150); }, {passive: true});
  document.addEventListener("click", keep, true);
  window.addEventListener("pagehide", keep);
  ["wheel", "touchstart", "keydown", "mousedown"].forEach(function(t){ window.addEventListener(t, stop, {passive: true, capture: true}); });
  window.addEventListener("popstate", function(e){ busy = 0; want = read(e.state); });
  window.addEventListener("hashchange", function(){ if(want !== null) go(want); want = null; });
  var first = read(history.state); if(first !== null) go(first);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-over*/
if(OSN_PAGE.not.indexOf("osn-over") < 0) try{

/* Clears every answer on the open page, by pressing each question's own "Try again" (optimize_site.py). When a page is
   opened with two or more answers, the button is above the questions; while you work, it is below them. A page with
   its own reset button is left alone. */
(function(){
  "use strict";
  var main = document.querySelector("main"), top = false, busy = false;
  if(!main || !document.getElementById("data")) return;
  function seen(e){ return e.getClientRects().length > 0; }
  function cards(){ return [].filter.call(main.querySelectorAll(".bk-q"), seen); }
  /* "Try again" of each answered question. Many chapters show that button from the start, so look for the feedback too. */
  function again(){
    return cards().map(function(q){
      var fb = [].some.call(q.querySelectorAll("[class*=feedback],.fb,[class*=rationale],.rat,.verdict,[role=status]"), function(e){ return seen(e) && e.textContent.trim().length > 40; });
      return fb && [].filter.call(q.querySelectorAll("button"), function(b){ return /^\s*try (this )?again\s*$/i.test(b.textContent) && seen(b); })[0];
    }).filter(Boolean);
  }
  function own(){ return [].some.call(main.querySelectorAll("button"), function(b){ return !b.closest(".osn-over,.bk-q") && /^\s*(reset|clear|start) .*(page|case|questions|over)/i.test(b.textContent); }); }
  function draw(opened){
    if(busy) return;
    var old = main.querySelector(".osn-over"), c = cards(), n = again().length;
    if(opened) top = n > 1;
    if(n < 2 || c.length < 2 || own()){ if(old) old.remove(); return; }
    var key = (top ? "top" : "end") + n + "/" + c.length;
    if(old && old.getAttribute("data-key") === key) return;
    if(old) old.remove();
    var d = document.createElement("div"), s = document.createElement("span"), b = document.createElement("button");
    d.className = "osn-over"; d.setAttribute("data-key", key);
    s.textContent = "You have answered " + n + " of the " + c.length + " questions on this page.";
    b.type = "button"; b.textContent = "Clear them and start over"; b.addEventListener("click", over);
    d.append(s, b);
    if(top) c[0].parentNode.insertBefore(d, c[0]); else c[c.length - 1].after(d);
  }
  function over(){ if(!busy){ busy = true; clear(0, 0); } }
  function clear(n, quiet){      /* some chapters redraw the page after each click, so look again before stopping */
    for(var b; n < 200 && (b = again()[0]); n++){ b.click(); quiet = 0; }
    if(quiet < 3 && n < 200){ setTimeout(function(){ clear(n, quiet + 1); }, 60); return; }
    busy = false; top = false; draw(false);
    var f = cards()[0]; if(!f) return;
    f.style.scrollMarginTop = "90px"; f.tabIndex = -1; f.style.outline = "none";
    f.focus({preventScroll: true}); f.scrollIntoView({behavior: "instant"});
  }
  main.addEventListener("click", function(){ setTimeout(function(){ draw(false); }, 90); });
  function soon(){ setTimeout(function(){ draw(true); }, 60); }
  window.addEventListener("hashchange", soon);
  soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-cite*/
if(OSN_PAGE.not.indexOf("osn-cite") < 0) try{

/* A Copy button under "How to cite this chapter" (optimize_site.py). The citation itself is meta.cite: _tools/chapter_record.py */
(function(){
  "use strict";
  var main = document.querySelector("main");
  if(!main) return;
  function draw(){
    if(!/^#about\b/.test(location.hash) || main.querySelector(".osn-cite")) return;
    var h = [].slice.call(main.querySelectorAll("h2,h3,h4")).filter(function(e){ return /\bcite\b/i.test(e.textContent); })[0], p = h && h.nextElementSibling;
    if(!p) return;
    if(!navigator.clipboard) return;
    var d = document.createElement("div"), b = document.createElement("button"), s = document.createElement("span");
    d.className = "osn-cite"; b.type = "button"; b.textContent = "Copy citation"; s.setAttribute("role", "status"); d.append(b, s); p.after(d);
    b.addEventListener("click", function(){
      var text = p.textContent.replace(/\s+/g, " ").trim(), html = p.innerHTML.replace(/ (style|class|target|rel)="[^"]*"/g, "");
      function ok(){ s.textContent = "Copied"; setTimeout(function(){ s.textContent = ""; }, 4000); }
      function plain(){ navigator.clipboard.writeText(text).then(ok, function(){ s.textContent = "Copying is blocked in this browser. Select the citation instead."; }); }
      try { navigator.clipboard.write([new ClipboardItem({"text/plain": new Blob([text], {type: "text/plain"}), "text/html": new Blob([html], {type: "text/html"})})]).then(ok, plain); }      /* keeps the italics in Word */
      catch(e){ plain(); }
    });
  }
  function soon(){ setTimeout(draw, 60); }
  window.addEventListener("hashchange", soon);
  main.addEventListener("click", function(e){ if(!e.target.closest(".osn-cite")) soon(); });
  soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-reach*/
if(OSN_PAGE.not.indexOf("osn-reach") < 0) try{

/* A table that scrolls sideways on a phone can be reached and scrolled with the keyboard (optimize_site.py) */
(function(){
  function reach(){
    [].forEach.call(document.querySelectorAll("main .tbl"), function(t){
      var c = t.querySelector("caption"), on = t.scrollWidth > t.clientWidth + 1;
      if(!t.osnReach && t.hasAttribute("tabindex")) return;      /* the chapter sees to it itself */
      if(on){ t.osnReach = 1; t.tabIndex = 0; t.setAttribute("role", "group"); t.setAttribute("aria-label", (c ? c.textContent.trim() : "Table") + ", scrolls sideways"); }
      else if(t.osnReach){ t.osnReach = 0; t.removeAttribute("tabindex"); t.removeAttribute("role"); t.removeAttribute("aria-label"); }
    });
  }
  function soon(){ setTimeout(reach, 80); }
  reach(); window.addEventListener("resize", reach); window.addEventListener("load", reach);
  window.addEventListener("hashchange", soon); document.addEventListener("click", soon);
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-report*/
if(OSN_PAGE.not.indexOf("osn-report") < 0) try{

/* Opens the reader's own email program with the book, chapter, page and address filled in (optimize_site.py).
   Words that are selected on the page are quoted. Nothing is sent until the reader sends it. */
(function(){
  var mail = document.querySelector('footer a[href^="mailto:andrew@"],[role=contentinfo] a[href^="mailto:andrew@"]'), data = document.getElementById("data"), D = null, picked = "";
  if(!mail || !data) return;
  var a = document.createElement("a");
  a.textContent = "Report a mistake on this page"; if(mail.className) a.className = mail.className; if(mail.getAttribute("style")) a.setAttribute("style", mail.getAttribute("style"));
  (mail.closest(".osn-foot-mail") || mail).before(a, " ");
  function fill(){
    D = D || JSON.parse(data.textContent);
    var id = decodeURIComponent(location.hash.slice(1)).split("~")[0], P = D.pages, page = P.filter(function(p){ return p.id === id; })[0] || P.filter(function(p){ return id.indexOf(p.id + "-") === 0; })[0] || P[0];
    var book = /Medical-Surgical/.test(location.pathname) ? "Med-Surg" : /Clinical_Nursing/.test(location.pathname) ? "Clinical Skills" : "Survival Math", n = String(D.meta.chapter || "").replace(/^(chapter|appendix)\s+/i, ""),
        where = book + (n ? (/^\d/.test(n) ? ", Ch. " : ", Appendix ") + n : "") + ", " + page.title;
    a.href = mail.getAttribute("href").split("?")[0] + "?subject=" + encodeURIComponent("Correction: " + where) + "&body=" + encodeURIComponent(
      "Page: " + where + "\r\nhttps://opensourcenursing.ca" + location.pathname.replace(/\.html$/, "") + "#" + page.id +
      "\r\n\r\nWhat it says now: " + (picked ? "\u201c" + picked + "\u201d" : "") + "\r\n\r\nWhat is wrong, and a source if you have one: \r\n");
  }
  document.addEventListener("selectionchange", function(){      /* choosing the link clears the selection, so remember it */
    var s = getSelection(), t = String(s).replace(/\s+/g, " ").trim();
    if(t && s.anchorNode && document.querySelector("main").contains(s.anchorNode)) picked = t.slice(0, 300);
  });
  window.addEventListener("hashchange", function(){ picked = ""; fill(); });
  a.addEventListener("pointerdown", fill); a.addEventListener("focus", fill); a.addEventListener("click", fill);
  fill();
  var log = document.querySelector('footer a[href="../errata"],[role=contentinfo] a[href="../errata"]');      /* the corrections page opens at this chapter's own */
  if(log) log.href = "../errata#" + (/Medical-Surgical/.test(location.pathname) ? "med" : /Clinical_Nursing/.test(location.pathname) ? "clinical" : "survival") + "-" + String(D.meta.chapter || "").replace(/^(chapter|appendix)\s+/i, "").toLowerCase();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-other*/
if(OSN_PAGE.not.indexOf("osn-other") < 0) try{

/* At the end of the Summary page: the same topic in the other two books (_tools/other_books.json), and simulations that
   practise it (_tools/sim_reading.json, which also gives the simulator its "Read more" list) (optimize_site.py) */
(function(){
  var BOOKS = OSN_PAGE["osn-other.1"], SIMS = OSN_PAGE["osn-other.0"];
  function list(s, id, title, L){
    if(!L.length) return;
    var h = document.createElement("h2"), u = document.createElement("ul");
    h.id = id; h.textContent = title;
    L.forEach(function(x){ var i = document.createElement("li"), a = document.createElement("a"); a.href = x[0]; a.textContent = x[1]; i.append(a, " (" + x[2] + ")"); u.append(i); });
    s.append(h, u);
  }
  function draw(){
    var main = document.querySelector("main"), pager = main && main.querySelector(".pager"), s = document.createElement("section");
    var old = main.querySelector(".osn-other"), here = location.hash.slice(1) === "summary";
    if(old && !here) old.remove();      /* some chapters keep the end of the page when they change it */
    if(!pager || !here || old) return;
    s.className = "osn-other"; s.setAttribute("aria-label", "More on this topic");
    list(s, "osn-other-h", "In the other books", BOOKS); list(s, "osn-sims-h", "Practise in the EHR simulator", SIMS);
    pager.before(s);
  }
  function soon(){ setTimeout(draw, 0); setTimeout(draw, 80); }
  window.addEventListener("hashchange", soon); document.addEventListener("click", soon); soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-pdf*/
if(OSN_PAGE.not.indexOf("osn-pdf") < 0) try{

/* The chapter as a PDF, beside "Start reading" (optimize_site.py). Clinical Skills has a file for each chapter. The other
   books open the unit or book PDF at the page where the chapter starts. */
(function(){
  var PDF = OSN_PAGE["osn-pdf.0"];
  function draw(){
    var row = document.querySelector("main .osn-x-row"), first = row && row.querySelector("a");
    if(!first || row.querySelector(".osn-pdf")) return;
    var a = document.createElement("a"); a.className = "osn-x-btn osn-pdf"; a.textContent = PDF.name; a.href = PDF.file;
    if(/^chapters\//.test(PDF.file)) a.setAttribute("download", ""); else { a.target = "_blank"; a.rel = "noopener"; }
    first.after(a);
    /* two or more files go together under one "Downloads" button */
    var files = [].filter.call(row.querySelectorAll("a.osn-x-btn"), function(x){ return /\.(pdf|pptx)(#|$)/.test(x.getAttribute("href")); });
    if(files.length < 2) return;
    var box = document.createElement("details"), s = document.createElement("summary"), list = document.createElement("span");
    box.className = "osn-dl"; s.className = "osn-x-btn"; s.textContent = "Downloads"; list.className = "osn-dl-list";
    files.forEach(function(x){ list.append(x); }); box.append(s, list); row.append(box);
    /* near the right edge of the screen, the list opens to the left */
    var side = function(){ list.style.left = list.style.right = ""; if(box.getBoundingClientRect().left + list.offsetWidth > document.documentElement.clientWidth - 8){ list.style.left = "auto"; list.style.right = "0"; } };
    side(); box.addEventListener("toggle", side); window.addEventListener("resize", side);
    box.addEventListener("keydown", function(e){ if(e.key === "Escape" && box.open){ box.open = false; s.focus(); } });
    document.addEventListener("click", function(e){ if(!box.contains(e.target)) box.open = false; });
  }
  draw(); window.addEventListener("hashchange", function(){ setTimeout(draw, 0); setTimeout(draw, 80); });
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-figref*/
if(OSN_PAGE.not.indexOf("osn-figref") < 0) try{

/* "Table 5.4", "Figure 5.2", "Section 5.3" and "Chapter 12" in the text become links when they are on another page.
   The first mention on a page (or in one question) is enough. REFS is made by book_refs() in optimize_site.py from the
   captions and page titles: a number that the book does not have is never a link, so sections of laws stay plain text.
   On the References page only the number that opens a credit is ours; the others belong to the source. */
(function(){
  var REFS = OSN_PAGE["osn-figref.0"], main = document.querySelector("main"), want = null, KEY = "osn-figref";
  var RX = /\b(Figure|Table|[Ss]ection|Chapter)(s?)\s+((?:\d+|[AB])(?:\.\d+)?)((?:(?:,\s*(?:and\s+|or\s+)?|\s+(?:and|or|to)\s+|–)(?:\d+|[AB])(?:\.\d+)?(?![\w%.]*\w))*)/g;
  var SKIP = ".osn-other,a,button,label,summary,legend,nav,h1,h2,h3,h4,figcaption,caption,script,style,svg,textarea";
  function caption(k){ return [].filter.call(main.querySelectorAll("figcaption,caption"), function(c){ return c.textContent.replace(/\s+/g, " ").trim().split(" ").slice(0, 2).join(" ") === k; })[0]; }
  function link(kind, n, text, scope){
    var k = (kind === "Chapter" && n.indexOf(".") > 0 ? "Section" : kind.charAt(0).toUpperCase() + kind.slice(1)) + " " + n, u = REFS[k], fig = /^[FT]/.test(k);
    if(!u || u === "#" + location.hash.slice(1) || (fig && caption(k)) || scope.querySelector('a[data-ref="' + k + '"]')) return text;
    var a = document.createElement("a"); a.href = u; a.textContent = text; a.setAttribute("data-ref", k); return a;
  }
  function draw(){
    var w = document.createTreeWalker(main, 4), L = [], n, refs = /^#(references|about)$/.test(location.hash);
    while((n = w.nextNode())) if(/\b(Figure|Table|[Ss]ection|Chapter)s?\s+[\dAB]/.test(n.data) && !n.parentElement.closest(SKIP)) L.push(n);
    L.forEach(function(n){
      var x, at = 0, box = document.createElement("span"), scope = n.parentElement.closest(".bk-q") || main;
      if(refs && (n.data.search(/\S/) !== n.data.search(/\b(Figure|Table)\s/) || n.parentElement.closest("p,li,td,div").textContent.trim().indexOf(n.data.trim()) !== 0)) return;
      function add(t){ box.append(t); }
      RX.lastIndex = 0;
      while((x = RX.exec(n.data))){
        if(refs && at) break;
        add(n.data.slice(at, x.index)); at = x.index + x[0].length;
        /* one number: the whole "Table 5.4" is the link; "Sections 1.3 and 1.4": each number is */
        var seen = {querySelector: function(q){ return box.querySelector(q) || scope.querySelector(q); }};
        if(!x[2]){ add(link(x[1], x[3], x[0].slice(0, x[0].length - x[4].length), seen)); add(x[4]); continue; }
        add(x[1] + x[2] + " "); add(link(x[1], x[3], x[3], seen));
        x[4].split(/((?:\d+|[AB])(?:\.\d+)?)(?=,|\s|–|$)/).forEach(function(t, i){ if(t) add(i % 2 ? link(x[1], t, t, seen) : t); });
      }
      if(!box.querySelector("a")) return;
      add(n.data.slice(at)); n.replaceWith.apply(n, [].slice.call(box.childNodes));
    });
  }
  function go(k){
    var c = caption(k), b = c && (c.closest("figure,.tbl,table") || c); if(!b) return;
    if(!b.hasAttribute("tabindex")) b.tabIndex = -1;
    b.focus({preventScroll: true}); window.scrollTo({top: b.getBoundingClientRect().top + window.scrollY - 90, behavior: "instant"});
  }
  function show(k){ [0, 70, 200].forEach(function(ms){ setTimeout(go, ms, k); }); }
  function soon(){ setTimeout(draw, 0); setTimeout(draw, 90); }
  document.addEventListener("click", function(e){
    var a = e.target.closest && e.target.closest("a[data-ref]"), k = a && a.getAttribute("data-ref"); want = null; soon();
    if(!k || !/^[FT]/.test(k) || e.ctrlKey || e.metaKey || e.shiftKey) return;
    if(a.getAttribute("href").charAt(0) === "#") want = k; else try { sessionStorage.setItem(KEY, k); } catch(x){}      /* in another chapter */
  }, true);
  window.addEventListener("hashchange", function(){ var k = want; want = null; soon(); if(k) show(k); });
  try { want = sessionStorage.getItem(KEY); sessionStorage.removeItem(KEY); } catch(x){}
  if(want && !(history.state && history.state.osnY)) show(want);
  want = null; soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-term-read*/
if(OSN_PAGE.not.indexOf("osn-term-read") < 0) try{

/* Under a flashcard: the page of the chapter that explains the term. It is the page where the term is in bold, or else
   the one that uses it most. No line for a term that the chapter's own pages do not use (optimize_site.py) */
(function(){
  var D = JSON.parse(document.getElementById("data").textContent), main = document.querySelector("main"), T = D.terms || [], P = null, found = {};
  if(!T.length || !main) return;
  /* On paper the Key terms page is the whole list, not one flashcard and its buttons */
  function paper(on){
    var old = main.querySelector(".osn-terms-paper"), h, dl;
    if(old) old.remove();
    document.documentElement.classList.remove("osn-terms-on");
    if(!on || location.hash !== "#terms") return;
    h = [].filter.call(main.querySelectorAll(".bk-title,h1"), function(e){ return e.getClientRects().length; })[0];
    if(!h) return;
    if(h.parentElement.matches("header")) h = h.parentElement;      /* chapter 27 */
    dl = document.createElement("dl"); dl.className = "osn-terms-paper";
    T.forEach(function(x){ var b = document.createElement("div"), t = document.createElement("dt"), d = document.createElement("dd"); t.innerHTML = x.t; d.innerHTML = x.d; b.append(t, d); dl.append(b); });
    h.after(dl); document.documentElement.classList.add("osn-terms-on");
  }
  addEventListener("beforeprint", function(){ paper(true); });
  addEventListener("afterprint", function(){ paper(false); });
  function low(s){ return s.toLowerCase().replace(/\u2019/g, "'").replace(/\s+/g, " ").trim(); }
  function text(h){ var t = document.createElement("template"); t.innerHTML = h; return t.content; }
  function where(i){
    if(i in found) return found[i];
    if(!P) P = D.pages.filter(function(p){ return /^(\w+\.\d+ |Introduction)/.test(p.title); }).map(function(p){ var c = text(p.html || p.body || p.content || "");
      return {p: p, t: low(c.textContent), b: [].map.call(c.querySelectorAll("strong,b,dfn"), function(e){ return low(e.textContent).replace(/[.:,]$/, ""); })}; });
    var t = low(text(T[i].t).textContent), all = [t, t.replace(/\s*\([^)]*\)/g, "").trim()].concat((t.match(/\([^)]{2,}\)/g) || []).map(function(x){ return x.slice(1, -1); })), best = null, most = 0;
    var bold = P.filter(function(x){ return x.b.some(function(b){ return all.indexOf(b) >= 0; }); })[0];
    if(!bold) P.forEach(function(x){ var n = 0; all.forEach(function(a){ var at = -1;
      while((at = x.t.indexOf(a, at + 1)) >= 0) if(!/[\w-]/.test(x.t.charAt(at - 1)) && !/^(?!e?s\b)[\w-]/.test(x.t.slice(at + a.length))) n++; }); if(n > most){ most = n; best = x; } });
    return found[i] = (bold || best || {p: null}).p;
  }
  function draw(){
    var card = [].filter.call(main.querySelectorAll(".bk-flash,#fc.card,.card:has(>#fc-card)"), function(e){ return e.getClientRects().length; })[0], old = main.querySelector(".osn-term-read"), hit = -1, at = 1e9, box, page, p, a;
    if(card){
      var s = low(card.textContent);
      T.forEach(function(x, i){ var d = low(text(x.d).textContent), t = low(text(x.t).textContent), k = d.length > 12 && s.indexOf(d) >= 0 ? -1 : s.indexOf(t);
        if(k < 0 && !(d.length > 12 && s.indexOf(d) >= 0)) return;
        if(k < at || (k === at && t.length > low(T[hit].t).length)){ at = k; hit = i; } });
    }
    page = hit >= 0 ? where(hit) : null;
    if(!page){ if(old) old.style.visibility = "hidden"; if(!card && old) old.remove(); return; }
    if(old && old.getAttribute("data-term") === String(hit)) return;
    p = old || document.createElement("p"); p.className = "osn-term-read"; p.style.visibility = ""; p.setAttribute("data-term", hit); p.textContent = "Read about it: ";
    a = document.createElement("a"); a.href = "#" + page.id; a.textContent = page.title; p.append(a);
    if(old) return;
    for(box = card; box.parentElement !== main && !box.parentElement.matches(".bk-wrap") && !box.parentElement.querySelector("dl,.bk-gloss,h1,h2,h3"); ) box = box.parentElement;
    /* below the Previous and Next buttons, so that a long title never moves them */
    for(var n = box.nextElementSibling, i = 0; n && i < 6 && !n.matches("dl,h2,h3,details") && !n.querySelector("dl,h2,h3"); n = n.nextElementSibling, i++)
      if(/^\W*(previous|next)/i.test(n.textContent) || (n.matches("button") && box.matches("button:not(.bk-flash)"))) box = n;
    box.after(p);
  }
  function list(){      /* chapter 28 shows every card at once: the link comes with the definition */
    [].forEach.call(main.querySelectorAll("#cards > .card > .d:not([hidden])"), function(d){
      if(d.querySelector("a")) return;
      var t = low(d.parentElement.querySelector(".t").textContent), i = T.map(function(x){ return low(text(x.t).textContent); }).indexOf(t), page = i >= 0 && where(i), s, a;
      if(!page) return;
      s = document.createElement("span"); s.style.cssText = "display:block;margin-top:.4rem"; a = document.createElement("a"); a.href = "#" + page.id; a.textContent = page.title;
      s.append("Read about it: ", a); d.append(s);
    });
  }
  function both(){ draw(); list(); }
  function soon(){ setTimeout(both, 0); setTimeout(both, 100); }
  ["click", "keyup"].forEach(function(e){ document.addEventListener(e, function(){ if(/term/.test(location.hash)) soon(); }); });
  window.addEventListener("hashchange", soon); soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-lost*/
if(OSN_PAGE.not.indexOf("osn-lost") < 0) try{

/* An address the chapter does not have (an old bookmark, a mistyped link) opens the chapter's start page (optimize_site.py). */
(function(){
  function look(){
    var h = location.hash, now = document.querySelector("nav [aria-current],aside [aria-current],#side [aria-current]");
    if(h.length < 2 || h === "#home" || document.querySelector("main .osn-open")) return;
    /* the chapter marks "Start here" as the current page when it does not know an address; Chapter 28 marks nothing */
    if(now ? now.getAttribute("href") !== "#home" : document.getElementById("data").textContent.indexOf('"' + h.slice(1) + '"') >= 0) return;
    try{ if(document.getElementById(decodeURIComponent(h.slice(1)))) return; }catch(e){}
    history.replaceState(null, "", location.pathname + location.search + "#home");
    window.dispatchEvent(new Event("hashchange"));
  }
  look();
  window.addEventListener("hashchange", function(){ setTimeout(look, 0); });
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-outline*/
if(OSN_PAGE.not.indexOf("osn-outline") < 0) try{

/* "On this page" (optimize_site.py): only on a page with three headings or more that is longer than two screens, and only
   where the margin beside the text has room for it. The buttons leave the address alone, because it names the page. */
(function(){
  var main = document.querySelector("main"); if(!main) return;
  var st = document.createElement("style");
  st.textContent = ".osn-outline{position:fixed;z-index:5;overflow-y:auto;font-size:.875rem;line-height:1.35}.osn-outline[hidden]{display:none}" +
    ".osn-outline p{margin:0 0 .35rem;padding:0 0 0 .75rem;font-size:.8125rem;font-weight:700;color:var(--muted,#4A5566)}.osn-outline ul{list-style:none;margin:0;padding:0;border-left:1px solid var(--line,#D5DCE4)}.osn-outline li{margin:0;padding:0}" +
    ".osn-outline button{display:block;width:100%;min-height:0;margin:0 0 0 -1px;padding:.35rem .5rem .35rem .75rem;border:0;border-left:3px solid transparent;border-radius:0;background:none;color:var(--ink,#1B2430);font:inherit;text-align:left;cursor:pointer}" +
    ".osn-outline button:hover{text-decoration:underline;text-underline-offset:3px}.osn-outline button[aria-current]{border-left-color:#B3261E;font-weight:700}" +
    ".osn-outline button:focus-visible{outline:2px solid currentColor;outline-offset:-2px}@media print{.osn-outline{display:none!important}}";
  document.head.appendChild(st);
  var nav = document.createElement("nav"), H = [], key = "", wait, tick = 0;
  nav.className = "osn-outline"; nav.setAttribute("aria-label", "On this page"); nav.hidden = true;
  nav.innerHTML = '<p aria-hidden="true">On this page</p><ul></ul>'; main.insertAdjacentElement("afterend", nav);
  function top(){ var h = document.querySelector(".osn-header"); return h ? Math.max(0, h.getBoundingClientRect().bottom) : 0; }
  function draw(){
    H = [].filter.call(main.querySelectorAll(".bk-h2"), function(h){ return h.getClientRects().length && !h.closest(".bk-q,aside,figure,.osn-open"); });
    var first = main.querySelector(".bk-wrap") || main, right = H.length ? Math.max.apply(null, H.map(function(h){ return h.getBoundingClientRect().right; }).concat(first.getBoundingClientRect().right)) : 0, room = document.documentElement.clientWidth - right;
    if(H.length < 3 || room < 214 || main.getBoundingClientRect().height < innerHeight * 2){ nav.hidden = true; return; }
    var names = H.map(function(h){ return h.textContent.replace(/\s+/g, " ").trim(); });
    if(names.join("|") !== key){
      key = names.join("|");
      nav.lastChild.replaceChildren.apply(nav.lastChild, names.map(function(t, i){
        var li = document.createElement("li"), b = document.createElement("button"); b.type = "button"; b.textContent = t;
        b.addEventListener("click", function(){ var h = H[i]; if(!h) return; h.setAttribute("tabindex", "-1"); scrollTo({top: h.getBoundingClientRect().top + scrollY - top() - 20, behavior: "auto"}); h.focus({preventScroll: true}); });
        li.append(b); return li;
      }));
    }
    nav.hidden = false; nav.style.left = Math.round(right + 32) + "px"; nav.style.width = Math.min(240, Math.round(room - 48)) + "px";
    place();
  }
  function place(){
    tick = 0; if(nav.hidden) return;
    var t = top(), foot = document.querySelector("footer"), end = foot ? foot.getBoundingClientRect().top - 24 : innerHeight, now = -1;
    nav.style.maxHeight = Math.max(120, innerHeight - t - 56) + "px";
    nav.style.top = Math.min(t + 32, end - nav.offsetHeight) + "px";
    H.forEach(function(h, i){ if(h.getBoundingClientRect().top < t + 120) now = i; });
    if(innerHeight + scrollY >= document.documentElement.scrollHeight - 4) now = H.length - 1;
    [].forEach.call(nav.querySelectorAll("button"), function(b, i){ if(i === now) b.setAttribute("aria-current", "true"); else b.removeAttribute("aria-current"); });
  }
  function soon(){ clearTimeout(wait); wait = setTimeout(draw, 60); }
  new MutationObserver(soon).observe(main, {childList: true, subtree: true});
  addEventListener("resize", soon); addEventListener("load", soon);
  addEventListener("scroll", function(){ if(!tick) tick = requestAnimationFrame(place); }, {passive: true});
  soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-reread*/
if(OSN_PAGE.not.indexOf("osn-reread") < 0) try{

/* After a question is answered: a link to the skill it tests. Each question names its skill in the chapter data.
   Clinical Nursing Skills only: the explanations in Medical-Surgical Nursing link to their sections themselves (optimize_site.py) */
(function(){
  var D = JSON.parse(document.getElementById("data").textContent), Q = {}, P = {};
  D.questions.forEach(function(q){ Q[q.id] = q; });
  D.pages.forEach(function(p){ var m = /^\d+\.\d+/.exec(p.title); if(m) P[m[0]] = p; });
  function draw(){
    [].forEach.call(document.querySelectorAll('main .q[id^="card-"] .feedback'), function(f){
      var q = Q[f.closest(".q").id.slice(5)];
      if(!q || !f.querySelector(".verdict + div") || f.querySelector(".osn-reread")) return;      /* not answered yet, or done */
      var L = (q.skill || []).map(function(s){ return P[s]; }).filter(Boolean), p = document.createElement("p"); if(!L.length) return;
      p.className = "osn-reread"; p.append("Read again: ");
      L.forEach(function(x, i){ var a = document.createElement("a"); a.href = "#" + x.id; a.textContent = x.title; p.append(i ? ", " : "", a); });
      f.append(p);
    });
  }
  function soon(){ setTimeout(draw, 0); setTimeout(draw, 80); }
  document.addEventListener("click", soon); window.addEventListener("hashchange", soon); soon();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-book*/
if(OSN_PAGE.not.indexOf("osn-book") < 0) try{

/* Textbook look (optimize_site.py, _tools/book_look.js): every chapter was built with its own page code, so this marks the same
   parts (title, headings, callouts, questions, glossary) with the same names and book_look.css styles them once. It changes no wording. */
(function(){
  "use strict";
  var main = document.querySelector("main"); if(!main) return;
  var M = {}; try { M = JSON.parse(document.getElementById("data").textContent).meta || {}; } catch(e){}
  var KICK = "Chapter " + M.chapter + " · " + M.title;
  var LAB = /^\s*(?:(?:Patient Education|Clinical Safety|Going Deeper|Canadian Context|Lifespan Considerations|Scope in Practice|Medications|Practice Story|Clinical Judgment)(?:\s*[·:(]?\s*RN required[,;·]?\s*PN optional\)?)?|Advanced(?:\s*[·:(—-]\s*optional for PN students\)?)?|RN only(?:\s*[·:(—-]\s*not required for PN students\)?)?)(?=\s*(?:[·:—–]|$))/i;
  var MATH = {"clinical-safety": "Safety", "scope-in-practice": "Scope in practice", "clinical-judgment": "Clinical judgment", "canadian-context": "Canadian context", "math-tip": "Math tip"};
  document.documentElement.classList.add("bk");
  function all(s, r){ return Array.prototype.slice.call((r || main).querySelectorAll(s)); }
  function cls(e, c){ if(e && !e.classList.contains(c)) e.classList.add(c); }
  function txt(e){ return (e.textContent || "").replace(/\s+/g, " ").trim(); }

  /* wrap the characters from a to b of an element in a span */
  function wrap(el, a, b, name){
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n, at = 0, r = document.createRange(), s = false;
    while((n = w.nextNode())){
      var end = at + n.data.length;
      if(!s && a >= at && a < end){ r.setStart(n, a - at); s = true; }
      if(s && b > at && b < end){ r.setEnd(n, b - at); break; }
      if(s && b === end){ r.setEnd(n, n.data.length); at = -1; break; }
      at = end;
    }
    if(at >= 0 || b >= el.textContent.length) r.setEnd(el, el.childNodes.length);   /* to the end: take whole tags, so no empty copy is left behind */
    var sp = document.createElement("span"); sp.className = name;
    sp.appendChild(r.extractContents()); r.insertNode(sp);
  }
  function callout(box){
    if(box.classList.contains("bk-box")) return;
    cls(box, "bk-box");
    var f = box.firstElementChild; if(!f) return;
    var t = f.textContent, m = LAB.exec(t);
    if(!m && MATH[(box.className.match(/box-([\w-]+)/) || [])[1]] && /^Survival Math/.test(M.book || "")){      /* Survival Math: the same small label as in its PDF */
      var l = document.createElement("span"); l.className = "bk-lab"; l.textContent = MATH[box.className.match(/box-([\w-]+)/)[1]];
      var ti = document.createElement("span"); ti.className = "bk-boxt"; ti.append.apply(ti, Array.prototype.slice.call(f.childNodes));
      var s = document.createElement("span"); s.className = "bk-sep"; s.textContent = ": ";
      f.append(l, s, ti); cls(f, "bk-boxh"); return;
    }
    if(!m){ if(/^H\d$/.test(f.tagName) || /title/.test(f.className)) cls(f, "bk-boxh"); return; }
    cls(f, "bk-boxh");
    var rest = /^\s*[·:—–]?\s*/.exec(t.slice(m[0].length))[0].length, a = m[0].length, b = a + rest;
    if(b >= t.trimEnd().length){
      cls(f, "bk-only");
      var n = f.nextElementSibling;
      if(n && (/^H\d$/.test(n.tagName) || /box-(sub|title)/.test(n.className))) cls(n, "bk-boxt");
      return;
    }
    wrap(f, b, t.length, "bk-boxt"); if(b > a) wrap(f, a, b, "bk-sep"); wrap(f, 0, a, "bk-lab");
  }
  /* "Chapter 22: Diabetes Mellitus" as a large number above the title. The words stay as they were for a screen reader. */
  function opener(h){
    var m = h && !h.classList.contains("bk-chap") && /^(Chapter|Appendix)\s+(\w+):\s+(.+)$/.exec(txt(h));
    if(!m) return;
    var no = document.createElement("span"), b = document.createElement("b"), i = document.createElement("i");
    no.className = "bk-chno"; b.textContent = m[2]; i.textContent = ": ";
    no.append(m[1] + " ", b, i); h.replaceChildren(no, m[3]); cls(h, "bk-chap");
  }
  function mark(){
    var open = main.querySelector(".osn-open");
    if(open){ for(var o = open; o && o !== main; o = o.parentElement) cls(o, "bk-wrap"); opener(open.querySelector("h1")); return; }
    all("input[type=radio],input[type=checkbox],.q button.opt,.numrow input,.q select,.q input.num").forEach(function(i){   /* Chapter 36 uses buttons; .qf is question_formats.js; lists and number boxes are Clinical Skills */
      var q = i.closest(".qcard,.q,.qblock") || i.closest("fieldset"), l = i.closest("label,button");
      if(!q || i.closest(".qf")) return;
      cls(q, "bk-q"); if(l && !i.matches("select,.num") && !i.closest(".numrow")) cls(l, "bk-opt");
      for(var p = q.parentElement; p && p !== main; p = p.parentElement) cls(p, "bk-flat");
    });
    all("aside.box,div.box[class*=\"box-\"]").forEach(callout);
    var hs = all("h1,h2,h3,h4,h5,h6").filter(function(h){ return !h.closest(".bk-box,.bk-q,.sm-ex,.sm-card,.sm-card2,.sm-formula,.plug,footer,.pager,[data-osn-hid]"); });
    var t = hs.filter(function(h){ return /^H[12]$/.test(h.tagName) && h.getClientRects().length; })[0];
    if(t){
      cls(t, "bk-title");
      for(var p = t.parentElement; p && p !== main; p = p.parentElement) cls(p, "bk-wrap");
      var k = t.previousElementSibling;
      if(!k || !k.classList.contains("bk-kicker")){
        if(k && /kicker|eyebrow|crumb/.test(k.className)) cls(k, "bk-oldk");
        k = document.createElement("p"); k.className = "bk-kicker"; k.textContent = KICK; t.parentNode.insertBefore(k, t);
      }
      all(".kicker,.page-kicker,.eyebrow,.crumb").forEach(function(c){ if(c !== k && !c.closest(".bk-box,.bk-q") && (c.compareDocumentPosition(t) & 4)) cls(c, "bk-oldk"); });
      var sub = hs.slice(hs.indexOf(t) + 1), top = Math.min.apply(null, sub.map(function(h){ return +h.tagName[1]; }));
      sub.forEach(function(h){
        var c = "bk-h" + Math.min(4, +h.tagName[1] - top + 2);
        ["bk-h2", "bk-h3", "bk-h4"].forEach(function(x){ if(x !== c) h.classList.remove(x); }); cls(h, c);
      });
    }
    if(/^#\/?terms/.test(location.hash) && !main.querySelector(".bk-flash")){
      var f = all(".flash,.flashcard,.fc-card,.fc,.cardwrap,.card").filter(function(e){ return !e.closest(".pager,.cards") && !e.querySelector(".card-inner,.card-face"); });
      cls(f.filter(function(e){ return e.tagName === "BUTTON"; })[0] || f[0], "bk-flash");
    }
    all("p,div").forEach(function(e){ if(!e.children.length || e.children.length < 3) if(!e.closest(".bk-q,.bk-flash,.pager,footer") && /^(Score: )?\d+ (of|\/) \d+ correct/.test(txt(e)) && txt(e).length < 60 && !e.querySelector("button,p,div")) cls(e, "bk-score"); });
    /* tables of four or more columns, or three with long entries: on a phone each row becomes a short labelled list (book_look.css) */
    all(".tbl table:not(.bk-stack,.bk-stack-s,.steps,.lo)").forEach(function(t){
      var h = t.tHead && t.tHead.rows.length === 1 && t.tHead.rows[0].cells;
      if(!h || h.length < 3 || t.closest(".qf,.bk-q") || t.querySelector("thead [colspan],[rowspan]")) return;
      cls(t, h.length > 3 || all("td", t).some(function(c){ return txt(c).length > 70; }) ? "bk-stack" : "bk-stack-s");   /* -s: only on the narrowest phones */
      Array.prototype.forEach.call(t.tBodies, function(b){ Array.prototype.forEach.call(b.rows, function(r){
        var i = 0;   /* a merged cell gets the names of all its columns */
        Array.prototype.forEach.call(r.cells, function(c){ var to = i + c.colSpan, l = Array.prototype.slice.call(h, i, to).map(txt).filter(Boolean); if(i && l.length) c.setAttribute("data-l", l.join(", ")); i = to; });
      }); });
    });
    all("dl").forEach(function(d){ if(d.querySelectorAll("dt").length > 8 && !d.closest(".box")) cls(d, "bk-gloss"); });
  }
  var obs = new MutationObserver(run);
  function arrows(){   /* the same arrows in every chapter, on the start page too */
    document.querySelectorAll(".pager a > :first-child").forEach(function(e){
      var t = e.textContent.trim(); if(!e.children.length && /^(Previous|Next)$/.test(t)) e.textContent = t === "Next" ? "Next \u203a" : "\u2039 Previous";
      var x = e.nextSibling, y = x && x.textContent.replace(/^\s*[\u2190\u2039]\s*|\s*[\u2192\u203a]\s*$/g, "");   /* one arrow for each link */
      if(x && !(x.children && x.children.length) && y !== x.textContent) x.textContent = y;
    });
    document.querySelectorAll(".pager > a").forEach(function(a){   /* links that are only a title and an arrow get the same label line */
      var t = a.textContent.trim(), m = !a.children.length && (/^([\u2190\u2039])\s*(.+)$/.exec(t) || /^(.+?)\s*([\u2192\u203a])$/.exec(t)); if(!m) return;
      var back = /^[\u2190\u2039]$/.test(m[1]), s = document.createElement("small"); s.textContent = back ? "\u2039 Previous" : "Next \u203a";
      a.textContent = back ? m[2] : m[1]; a.insertBefore(s, a.firstChild);
    });
    /* a chevron in place of an arrow at the start or end of a button or link. Arrows inside the text of the chapter stay. */
    document.querySelectorAll("button,a[href]").forEach(function(b){
      if(!/^\s*\u2190|\u2192\s*$/.test(b.textContent) && !b.querySelector("small,span")) return;
      var w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT), t, s;
      while((t = w.nextNode())){
        s = t.data.replace(/^(\s*)\u2190(?=\s)/, "$1\u2039").replace(/(\s)\u2192(\s*)$/, "$1\u203a$2");
        if(s !== t.data) t.data = s;
      }
    });
  }
  /* a number stays on the same line as its unit ("2 mmol/L"), and in a heading "12-Lead" stays whole. Only what is shown changes, not the chapter's text. */
  var UNIT = /(\d) (?=(?:mg|mcg|g|kg|mL|dL|L|mmol|µmol|umol|nmol|pmol|mEq|units?|mmHg|cm|mm|kPa|kcal|lb|°C|h|min|bpm|IU|gtt)(?![A-Za-z]))/g;
  function together(){
    var w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT), t, p, s;
    while((t = w.nextNode())){
      if(t.data.indexOf(" ") < 0 || !/\d /.test(t.data)) continue;
      p = t.parentElement; if(!p || p.closest("script,style,textarea,select,table:has(tr>:nth-child(3)):not(.bk-stack,.bk-stack-s,.steps,.sk-steps,.lo)")) continue;
      s = t.data.replace(UNIT, "$1\u00a0"); if(s !== t.data) t.data = s;
    }
    /* a range stays whole too: "135\u2013145" */
    var some = [], R = /\d+(?:[.,]\d+)*(?:[\u2013-]\d+(?:[.,]\d+)*)+/;
    if(!/ref/i.test(location.hash)){
      w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
      while((t = w.nextNode())) if(R.test(t.data) && (p = t.parentElement) && !p.closest("script,style,textarea,select,a,.bk-nb,svg")) some.push(t);
      some.forEach(function(k){
        var m, e;
        while(k && (m = R.exec(k.data))){
          k = k.splitText(m.index); t = k.data.length > m[0].length ? k.splitText(m[0].length) : null;
          e = document.createElement("span"); e.className = "bk-nb"; k.replaceWith(e); e.appendChild(k); k = t;
        }
      });
    }
    all("h1,h2,h3,h4").forEach(function(h){
      if(!/\d-[A-Za-z]/.test(h.textContent) || h.querySelector(".bk-nb")) return;
      var x = document.createTreeWalker(h, NodeFilter.SHOW_TEXT), k, m, s;
      while((k = x.nextNode())) if((m = /\d+-[A-Za-z]+/.exec(k.data))){ k = k.splitText(m.index); k.splitText(m[0].length); s = document.createElement("span"); s.className = "bk-nb"; k.replaceWith(s); s.appendChild(k); return; }
    });
  }
  function run(){ obs.disconnect(); arrows(); try { mark(); together(); } catch(e){ if(window.console) console.error(e); } finally { obs.observe(main, {childList: true, subtree: true}); } }
  window.addEventListener("hashchange", function(){ setTimeout(run, 0); }); window.addEventListener("load", function(){ setTimeout(arrows, 0); });
  run();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
/*#osn-flow*/
if(OSN_PAGE.not.indexOf("osn-flow") < 0) try{

/* Text around the figures (optimize_site.py, _tools/book_flow.js): the way a printed textbook sets them.
   Each page is measured as it stands on the reader's screen, and every figure gets the best of four places:
     side  text flows beside it, on the right of the column
     row   two or three figures that follow each other stand in one row, at one height
     cap   there is no text to go beside it, so its own caption does
     full  a picture with small lettering, or a very wide one, keeps the whole column
   A figure moves up past the paragraphs that lead to it when that puts text beside it, never out of its section and
   never past another figure. On a phone everything is one column. "Enlarge" opens the picture at full size.
   MIN gives the narrowest width, in pixels, at which the lettering of a picture can be read
   (_tools/skills_pdf/web_min_width.json): no figure is set narrower than that where the column allows it.
   Names in WIDE and LARGE come from _tools/<book>_pdf/wide_figures.json and large_figures.json. No wording is changed. */
(function(){
  "use strict";
  var WIDE = OSN_PAGE["osn-flow.2"], LARGE = OSN_PAGE["osn-flow.1"], MIN = OSN_PAGE["osn-flow.0"];
  var main = document.querySelector("main"); if(!main) return;
  var NARROW = 540, TALL = 430, GAP = 28, WIDEST = 2.6, log = [], last = 0;

  function name(f){ var i = f.querySelector("img"); return i ? (i.getAttribute("src") || "").split("/").pop() : ""; }
  function ratio(f){ var i = f.querySelector("img"), w = +i.getAttribute("width"), h = +i.getAttribute("height"); return w && h ? w / h : i.naturalWidth / i.naturalHeight || 1.4; }
  function has(list, f){ return list.indexOf(name(f)) >= 0; }
  function need(f){ return Math.min(MIN[name(f)] || 0, f.parentNode.clientWidth || 0); }
  function box(e){ return e.getBoundingClientRect(); }
  function add(e, c){ if(!e.classList.contains(c)){ e.classList.add(c); log.push(function(){ e.classList.remove(c); }); } }
  function width(f, v){ f.style.setProperty("--fw", v); log.push(function(){ f.style.removeProperty("--fw"); }); }
  function put(f, before){            /* move a figure up, and remember where it came from */
    var mark = document.createComment("figure"); f.parentNode.insertBefore(mark, f); f.parentNode.insertBefore(f, before);
    log.push(function(){ if(mark.parentNode) mark.parentNode.replaceChild(f, mark); });
  }
  function back(to){ while(log.length > to) log.pop()(); }
  function mode(f, m){ f.setAttribute("data-fl", m); }

  function isFig(e){ return !!e && e.tagName === "FIGURE" && !!e.querySelector("img"); }
  function isHead(e){ return /^H[1-6]$/.test(e.tagName); }
  function isText(e){ return /^(P|UL|OL|DL|H[2-6]|BLOCKQUOTE)$/.test(e.tagName) && !/\b(formula|docnote|sbar|content-note|bk-gloss)\b/.test(e.className); }
  function mayNarrow(e){              /* boxes, short notes and small tables may stand beside a figure, if they end with it */
    if(e.classList.contains("tbl")){
      var t = e.querySelector("table"), r = t && t.rows[0];
      return !!r && r.cells.length <= 3 && !t.classList.contains("steps") && !t.classList.contains("lo");
    }
    return /^(ASIDE|DL|P|UL)$/.test(e.tagName) || /\b(docnote|sbar|formula)\b/.test(e.className);
  }

  /* Float a figure where it stands. Returns the blank space it leaves below the text beside it, in pixels.
     own: only text of the section that the figure is in. */
  function side(f, size, own){
    var W = f.parentNode.clientWidth, r = ratio(f);
    var w = r >= 1.15 ? .46 * W : Math.max(.29 * W, Math.min(.44 * W, TALL * r));
    w = Math.min(.53 * W, Math.max(has(LARGE, f) ? .5 * W : 0, w * size, need(f)));
    add(f, "bk-side"); width(f, (100 * w / W).toFixed(2) + "%");
    var F = box(f), end = F.top, e = f.nextElementSibling, seen = [], b, late;
    while(e){
      if(isFig(e) || e.classList.contains("fig-row") || e.classList.contains("bk-row") || e.classList.contains("pager")) { add(e, "bk-clear"); break; }
      if(!isText(e)){
        b = false;
        if(mayNarrow(e)){
          var n = log.length; add(e, "bk-beside"); b = box(e);
          if(b.top < F.bottom - 60 && b.bottom < F.bottom + 100 && e.scrollWidth <= e.clientWidth + 1) { end = b.bottom; seen.push(e); e = e.nextElementSibling; continue; }
          if(b.top >= F.bottom - 1){ end = F.bottom; back(n); break; }
          back(n);
        }
        add(e, "bk-clear");
        break;
      }
      b = box(e);
      if(b.top >= F.bottom - 1){ end = F.bottom; break; }
      if(isHead(e) && own){ add(e, "bk-clear"); break; }
      if(isHead(e) && b.top > F.bottom - 84){ add(e, "bk-clear"); break; }     /* a heading with only a line of text beside the figure */
      seen.push(e); end = b.bottom;
      if(end >= F.bottom) break;
      e = e.nextElementSibling;
    }
    if(e && e.classList.contains("bk-clear")) while(seen.length && isHead(seen[seen.length - 1])){       /* a heading stays with what it heads */
      add(late = seen.pop(), "bk-clear"); end = seen.length ? box(seen[seen.length - 1]).bottom : F.top;
    }
    return seen.length ? Math.max(0, F.bottom - end) : F.height;
  }
  function good(f, blank){ return blank <= Math.max(60, .17 * box(f).height); }
  var SIZES = [1, .86, 1.14];          /* the usual width first, then a little smaller or larger if that fits the text better */
  function fits(f, own, ok){
    var n = log.length;
    for(var i = 0; i < SIZES.length; i++){ if(good(f, side(f, SIZES[i], own)) && (!ok || ok())) return true; back(n); }
    return false;
  }
  function down(f, own){ if(!fits(f, own)) return false; mode(f, "side"); return true; }
  function up(f){
    var n = log.length, e = f, k;
    for(k = 0; k < 5; k++){
      e = e.previousElementSibling;
      if(!e || !isText(e) || e.classList.contains("bk-clear")) break;
      put(f, e);
      if(fits(f, false, function(){ return Math.abs(box(f).top - box(e).top) < 60; })){ mode(f, "up"); return true; }
      back(n);
      if(isHead(e)) break;            /* beside the heading of its own section, but no higher */
    }
    return false;
  }
  /* text of its own section first: below it, then above it; the next section only after that */
  function beside(f){ return down(f, true) || up(f) || down(f, false); }
  function cap(f){
    var W = f.parentNode.clientWidth, r = ratio(f);
    if(r > 1.9){ mode(f, "full"); return; }
    add(f, "bk-cap"); width(f, (100 * Math.max(need(f) / W, Math.min(.58, TALL * r / W))).toFixed(2) + "%"); mode(f, "cap");
  }
  function full(f){                   /* the whole column; a tall picture may be higher than usual if its lettering needs it */
    var im = f.querySelector("img"), n = need(f), r = ratio(f), rem = parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
    mode(f, "full");
    if(n && 36 * rem * r < n){ im.style.maxHeight = Math.min(900, Math.ceil(n / r)) + "px"; log.push(function(){ im.style.maxHeight = ""; }); }
  }
  function shares(figs){ var rs = figs.map(ratio), all = rs.reduce(function(a, b){ return a + b; }, 0); return rs.map(function(r){ return Math.max(r, .56 * all / figs.length); }); }
  function readable(figs){            /* does every picture of this row get the width that its lettering needs? */
    var rs = shares(figs), sum = rs.reduce(function(a, b){ return a + b; }, 0), gaps = GAP * (figs.length - 1), W = Math.min(figs[0].parentNode.clientWidth, 400 * sum + gaps) - gaps;
    return figs.every(function(f, i){ return W * rs[i] / sum >= need(f) - 1; });
  }
  function row(figs){
    var W = figs[0].parentNode.clientWidth, d = document.createElement("div"), sum = 0, p = figs[0].parentNode;
    var rs = figs.map(ratio), all = rs.reduce(function(a, b){ return a + b; }, 0);
    rs = rs.map(function(r){ return Math.max(r, .56 * all / figs.length); });
    sum = rs.reduce(function(a, b){ return a + b; }, 0);
    d.className = "bk-row"; p.insertBefore(d, figs[0]);
    d.style.maxWidth = Math.round(Math.min(W, 400 * sum + GAP * (figs.length - 1))) + "px";
    figs.forEach(function(f, i){ d.appendChild(f); f.style.setProperty("--fg", rs[i].toFixed(3)); mode(f, "row"); });
    log.push(function(){ figs.forEach(function(f){ if(d.parentNode) d.parentNode.insertBefore(f, d); f.style.removeProperty("--fg"); }); d.remove(); });
  }
  function rows(figs){
    var n = figs.length, W = n && figs[0].parentNode.clientWidth;
    if(!n) return;
    if(n === 1){ if(!beside(figs[0])) cap(figs[0]); return; }
    var three = n === 3 || n >= 5;
    if(three){
      var r3 = figs.slice(0, 3).map(ratio), s = r3[0] + r3[1] + r3[2];
      three = s <= 4.3 && Math.min.apply(null, r3) * (W - 2 * GAP) / s >= 165;
    }
    var k = three && readable(figs.slice(0, 3)) ? 3 : 2;
    if(k === 2 && !readable(figs.slice(0, 2))){ if(!beside(figs[0])) cap(figs[0]); rows(figs.slice(1)); return; }
    row(figs.slice(0, k)); rows(figs.slice(k));
  }
  function solve(run){
    var n = log.length;
    if(run.length === 1){ rows(run); return; }
    var a = up(run[0]), z = down(run[run.length - 1]), left = run.length - (a ? 1 : 0) - (z ? 1 : 0);
    if(left === 1){             /* one would be left alone: keep it with a neighbour instead */
      back(n); a = run.length > 2 && up(run[0]);
      z = !a && run.length > 2 && down(run[run.length - 1]);
    }
    rows(run.slice(a ? 1 : 0, run.length - (z ? 1 : 0)));
  }
  function whole(f){ return has(WIDE, f) || ratio(f) > WIDEST || need(f) > .6 * f.parentNode.clientWidth; }
  function lay(){
    var figs = Array.prototype.slice.call(main.querySelectorAll("figure.fig")).filter(isFig);
    if(!figs.length || figs.every(function(f){ return f.hasAttribute("data-fl"); }) && main.clientWidth === last) return;
    back(0); last = main.clientWidth;
    figs.forEach(function(f){ enlarge(f); f.removeAttribute("data-fl"); });
    var run = [];
    figs.forEach(function(f, i){
      var p = f.parentNode, plain = !p.classList.contains("fig-row") && p.clientWidth >= NARROW && !f.closest(".bk-q");
      if(!plain){ mode(f, "as-is"); return; }
      if(whole(f)){ full(f); return; }
      run.push(f);
      if(f.nextElementSibling === figs[i + 1] && figs[i + 1] && !whole(figs[i + 1])) return;
      solve(run); run = [];
    });
  }

  /* Enlarge */
  var dlg;
  function open(f){
    var im = f.querySelector("img"), c = f.querySelector("figcaption");
    if(!dlg){
      dlg = document.createElement("dialog"); dlg.className = "bk-dialog";
      dlg.innerHTML = '<form method="dialog"><button class="bk-close">Close</button></form><div class="bk-big"></div><div class="bk-bigcap"></div>';
      document.body.appendChild(dlg);
      dlg.addEventListener("click", function(e){ if(e.target === dlg) dlg.close(); });
    }
    var big = document.createElement("img"); big.src = im.src; big.alt = im.alt; big.width = im.getAttribute("width"); big.height = im.getAttribute("height");
    dlg.children[1].replaceChildren(big);
    dlg.children[2].innerHTML = c ? c.innerHTML : "";
    dlg.setAttribute("aria-label", title(f)); dlg.showModal();
  }
  function title(f){ var m = /Figure\s+\d+\.\d+/.exec(f.textContent); return m ? m[0] : "Figure"; }
  function enlarge(f){
    var im = f.querySelector("img");
    if(f.querySelector(".bk-zoom") || im.closest("button,a")) return;
    var s = document.createElement("span"), b = document.createElement("button");
    s.className = "bk-pic"; im.parentNode.insertBefore(s, im); s.appendChild(im);
    /* the size the picture will have, so that it holds its place before it arrives and the text below does not jump */
    var iw = +im.getAttribute("width"), ih = +im.getAttribute("height");
    if(iw && ih){ s.style.setProperty("--iw", iw + "px"); s.style.setProperty("--ir", (iw / ih).toFixed(4)); var mh = getComputedStyle(im).maxHeight; if(/px$/.test(mh)) s.style.setProperty("--mh", mh); im.setAttribute("data-size", ""); }
    b.type = "button"; b.className = "bk-zoom"; b.textContent = "Enlarge"; b.setAttribute("aria-label", "Enlarge " + title(f));
    b.addEventListener("click", function(){ open(f); }); im.addEventListener("click", function(){ open(f); });
    s.appendChild(b);
  }

  var obs = new MutationObserver(run), wait;
  function run(){
    obs.disconnect();
    try { lay(); } catch(e){ if(window.console) console.error(e); } finally { obs.observe(main, {childList: true, subtree: true}); }
  }
  function again(){ if(main.clientWidth !== last || again.force){ again.force = false; last = -1; run(); } }
  window.addEventListener("resize", function(){ clearTimeout(wait); wait = setTimeout(again, 120); });
  if(document.fonts && document.fonts.ready) document.fonts.ready.then(function(){ again.force = true; again(); });
  run();
})();

}catch(e){ setTimeout(function(){ throw e; }); }
