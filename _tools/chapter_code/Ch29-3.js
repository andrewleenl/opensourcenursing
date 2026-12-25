
(function(){
"use strict";
var D=JSON.parse(document.getElementById("data").textContent),M=D.meta;
var pages=D.pages,byId={},qById={},anchors={};
pages.forEach(function(p){byId[p.id]=p;var re=/\sid="([^"]+)"/g,m,src=(p.html||"")+(p.case||"");while((m=re.exec(src)))anchors[m[1]]=p.id;});
D.questions.forEach(function(q){qById[q.id]=q;});
var $=function(s,r){return (r||document).querySelector(s);},el=function(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;};
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});};
/* ---------- persistence (works without storage) ---------- */
var S={read:{},ans:{},flag:{},theme:"auto"};
try{var raw=window.localStorage.getItem(M.store);if(raw){var o=JSON.parse(raw);for(var k in o)S[k]=o[k];}}catch(e){}
function save(){try{window.localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}
/* ---------- theme ---------- */
var themeBtn=$("#themeBtn");
function applyTheme(){var t=S.theme||"auto";if(t==="auto")document.documentElement.removeAttribute("data-theme");else document.documentElement.setAttribute("data-theme",t);themeBtn.textContent="Theme: "+t.charAt(0).toUpperCase()+t.slice(1);}
themeBtn.addEventListener("click",function(){S.theme={auto:"light",light:"dark",dark:"auto"}[S.theme||"auto"];applyTheme();save();});
applyTheme();
/* ---------- header / sidebar ---------- */
$("#hdrBook").textContent=M.book;$("#sideBook").textContent=M.book;$("#sideChapter").textContent="Chapter "+M.chapter+": "+M.title;
var groups=[["Chapter",function(p){return p.kind==="home"||p.kind==="text"&&p.id!=="references";}],["Study",function(p){return p.kind==="terms"||p.kind==="case"||p.kind==="questions";}],["Back matter",function(p){return p.id==="references"||p.kind==="about";}]];
function score(p){var c=0;(p.qids||[]).forEach(function(id){var a=S.ans[id];if(a&&a.done&&a.ok)c++;});return c;}
function buildToc(cur){
  var toc=$("#toc");toc.innerHTML="";
  groups.forEach(function(g){var h=el("div","toc-h",g[0]),ul=el("ul");ul.setAttribute("aria-label",g[0]);
    pages.filter(g[1]).forEach(function(p){var li=el("li"),a=el("a");a.href="#"+p.id;
      var st="";if(p.qids)st=score(p)+"/"+p.qids.length;else if(S.read[p.id])st="✓";
      a.innerHTML="<span>"+esc(p.title)+"</span>"+(st?'<span class="st">'+st+(st==="✓"?'<span class="sr"> read</span>':'<span class="sr"> correct</span>')+"</span>":"");
      if(p.id===cur)a.setAttribute("aria-current","page");li.appendChild(a);ul.appendChild(li);});
    toc.appendChild(h);toc.appendChild(ul);});
  var readable=pages.filter(function(p){return p.kind!=="home";}),r=readable.filter(function(p){return S.read[p.id];}).length,qc=0;
  D.questions.forEach(function(q){var a=S.ans[q.id];if(a&&a.done&&a.ok)qc++;});
  $("#meter").textContent=r+" of "+readable.length+" pages read · "+qc+" of "+D.questions.length+" questions correct";
  $("#barFill").style.width=Math.round(100*(r+qc)/(readable.length+D.questions.length))+"%";
}
var side=$("#side"),menuBtn=$("#menuBtn");
function closeMenu(){side.classList.remove("open");menuBtn.setAttribute("aria-expanded","false");}
menuBtn.addEventListener("click",function(){var o=side.classList.toggle("open");menuBtn.setAttribute("aria-expanded",o?"true":"false");if(o){side.scrollTop=0;var fl=side.querySelector("a");if(fl)fl.focus({preventScroll:true});}});
document.addEventListener("keydown",function(e){if(e.key==="Escape")closeMenu();});
/* ---------- questions ---------- */
function qCard(q){
  var card=el("div","qcard");card.id=q.id;var a=S.ans[q.id]||{sel:[],done:false};
  var letters="abcdef",type=q.multi?"checkbox":"radio";
  var h='<p class="qmeta"><span class="chip">Question '+q.n+'</span><span class="chip">'+esc(q.tag)+'</span><span class="chip">'+esc(q.level)+'</span><span class="chip">'+(q.multi?"Select all that apply":"Multiple choice")+"</span></p>";
  h+="<fieldset><legend>"+q.stem+"</legend>";
  q.opts.forEach(function(o,i){var L=letters[i],cls="opt",tag="";
    if(a.done){var isAns=q.ans.indexOf(L)>-1,picked=a.sel.indexOf(L)>-1;
      if(isAns){cls+=" right";tag='<span class="tag">'+(picked?"Correct":"Correct answer")+"</span>";}
      else if(picked){cls+=" wrong";tag='<span class="tag">Incorrect</span>';}}
    h+='<label class="'+cls+'"><input type="'+type+'" name="'+q.id+'" value="'+L+'"'+(a.sel.indexOf(L)>-1?" checked":"")+(a.done?" disabled":"")+"><span><strong>"+L.toUpperCase()+".</strong> "+o+"</span>"+tag+"</label>";});
  h+="</fieldset>";
  if(a.done){h+='<p class="verdict '+(a.ok?"ok":"no")+'" role="status">'+(a.ok?"Correct.":"Not quite. Review the rationale.")+'</p><div class="rat"><p>'+q.rat+'</p></div><div class="qactions"><button type="button" class="btn ghost" data-act="reset">Try again</button></div>';}
  else h+='<div class="qactions"><button type="button" class="btn" data-act="check">Check answer</button></div>';
  card.innerHTML=h;
  card.addEventListener("click",function(e){var b=e.target.closest("button[data-act]");if(!b)return;
    if(b.dataset.act==="check"){var sel=[].slice.call(card.querySelectorAll("input:checked")).map(function(i){return i.value;});
      if(!sel.length){b.textContent="Choose an answer, then check";return;}
      var ok=sel.length===q.ans.length&&sel.every(function(s){return q.ans.indexOf(s)>-1;});S.ans[q.id]={sel:sel,done:true,ok:ok};}
    else delete S.ans[q.id];
    save();var n=qCard(q);card.parentNode.replaceChild(n,card);buildToc(current);var f=n.querySelector(".verdict")||n.querySelector("input");if(f){f.setAttribute("tabindex","-1");f.focus();}});
  return card;
}
/* ---------- flashcards ---------- */
function termsPage(root){
  var mode="all",i=0,flip=false;
  var wrap=el("div"),bar=el("div","cardbar"),card=el("div","cardwrap"),nav=el("div","cardbar");
  card.setAttribute("aria-live","polite");
  function list(){return D.terms.filter(function(t){return mode==="all"||S.flag[t.t];});}
  function draw(){var L=list();
    bar.innerHTML='<div class="seg" role="group" aria-label="Card set"><button type="button" data-m="all" aria-pressed="'+(mode==="all")+'">All ('+D.terms.length+')</button><button type="button" data-m="learn" aria-pressed="'+(mode==="learn")+'">Still learning ('+D.terms.filter(function(t){return S.flag[t.t];}).length+")</button></div>";
    if(!L.length){card.innerHTML='<p class="def">No cards marked as still learning yet.</p>';nav.innerHTML="";return;}
    if(i>=L.length)i=0;var t=L[i];
    card.innerHTML=flip?'<div><p class="term">'+esc(t.t)+'</p><p class="def">'+esc(t.d)+"</p></div>":'<p class="term">'+esc(t.t)+"</p>";
    nav.innerHTML='<button type="button" class="btn ghost" data-a="prev">Previous</button><button type="button" class="btn" data-a="flip">'+(flip?"Show term":"Show definition")+'</button><button type="button" class="btn ghost" data-a="next">Next</button><button type="button" class="btn ghost" data-a="flag" aria-pressed="'+(!!S.flag[t.t])+'">'+(S.flag[t.t]?"Marked: still learning":"Mark as still learning")+'</button><span class="chip">Card '+(i+1)+" of "+L.length+"</span>";}
  wrap.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var L=list();
    if(b.dataset.m){mode=b.dataset.m;i=0;flip=false;}
    else if(b.dataset.a==="flip")flip=!flip;
    else if(b.dataset.a==="next"){i=(i+1)%L.length;flip=false;}
    else if(b.dataset.a==="prev"){i=(i-1+L.length)%L.length;flip=false;}
    else if(b.dataset.a==="flag"){var t=L[i];if(S.flag[t.t])delete S.flag[t.t];else S.flag[t.t]=true;save();}
    var a=b.dataset.a,m=b.dataset.m;draw();var again=m?wrap.querySelector('[data-m="'+m+'"]'):wrap.querySelector('[data-a="'+a+'"]');if(again)again.focus();});
  wrap.appendChild(bar);wrap.appendChild(card);wrap.appendChild(nav);draw();root.appendChild(wrap);
  var det=el("details"),sum=el("summary",null,"Show all "+D.terms.length+" terms as a list");det.appendChild(sum);
  var dl=el("dl","termlist");D.terms.forEach(function(t){dl.appendChild(el("dt",null,esc(t.t)));dl.appendChild(el("dd",null,esc(t.d)));});det.appendChild(dl);root.appendChild(det);
}
/* ---------- pages ---------- */
function aboutHtml(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function homeHtml(){
  var nq=D.questions.length,links=pages.filter(function(p){return p.kind!=="home";}).map(function(p){return '<li><a href="#'+p.id+'">'+esc(p.title)+"</a></li>";}).join("");
  return '<div class="home-card"><p>This chapter covers the reproductive and breast conditions nurses meet in adult acute and community care: abnormal uterine bleeding and menopause, endometriosis and fibroids, pelvic inflammatory disease, pelvic organ prolapse, cervical and other gynecologic cancers, breast cancer, and testicular and sexual health.</p>'+
  '<p><strong>How to use it:</strong> read the sections in order, then work through the two unfolding cases and two practice sets ('+nq+' questions with full rationales). Your progress is saved in this browser. Use the search box to find any term, and the Key Terms page for flashcards.</p>'+
  '<p><a class="btn" href="#outcomes">Start with the learning outcomes</a></p></div><h2>In this chapter</h2><ul class="home-grid">'+links+"</ul>";}
var current=null,pendingMark=null;
function render(id,target){
  var p=byId[id]||pages[0];current=p.id;var art=$("#page");art.innerHTML="";
  art.appendChild(el("p","kicker","Chapter "+esc(M.chapter)+" · "+esc(M.title)));
  art.appendChild(el("h1",null,esc(p.kind==="home"?"Chapter "+M.chapter+": "+M.title:p.title)));
  var body=el("div");
  if(p.kind==="home")body.innerHTML=homeHtml();
  else if(p.kind==="about")body.innerHTML=aboutHtml();
  else if(p.kind==="terms"){body.appendChild(el("p","lead","Flip through the key terms for this chapter. Mark the ones you want to return to."));termsPage(body);}
  else if(p.kind==="case"){body.innerHTML=p.case;var st=body.querySelectorAll("section.stage");
    (p.qids||[]).forEach(function(qid){var q=qById[qid],host=st[(q.stage||1)-1]||body;host.appendChild(qCard(q));});}
  else if(p.kind==="questions"){body.appendChild(el("p","lead","Each question has one best answer unless it says “Select all that apply.” Check your answer to see the rationale."));(p.qids||[]).forEach(function(qid){body.appendChild(qCard(qById[qid]));});}
  else body.innerHTML=p.html;
  art.appendChild(body);
  var idx=pages.indexOf(p),pg=$("#pager");pg.innerHTML="";
  pg.appendChild(idx>0?el("a","btn ghost","← "+esc(pages[idx-1].title)):el("span"));if(idx>0)pg.firstChild.href="#"+pages[idx-1].id;
  if(idx<pages.length-1){var n=el("a","btn",esc(pages[idx+1].title)+" →");n.href="#"+pages[idx+1].id;pg.appendChild(n);}
  if(p.kind!=="home"){S.read[p.id]=true;save();}
  buildToc(p.id);document.title=(p.kind==="home"?"":p.title+" · ")+"Chapter "+M.chapter+": "+M.title+" · "+M.book;
  if(pendingMark){highlight(art,pendingMark);pendingMark=null;}
  closeMenu();
  var t=target&&document.getElementById(target);
  if(t){t.scrollIntoView();t.setAttribute("tabindex","-1");t.focus({preventScroll:true});}
  else{window.scrollTo(0,0);var m=$("mark",art);if(m)m.scrollIntoView({block:"center"});}
}
function route(){var h=decodeURIComponent(location.hash.replace(/^#/,""));
  if(!h||h==="main"){if(!current)render(pages[0].id);return;}
  if(byId[h])render(h);
  else if(qById[h]){var host=pages.filter(function(p){return (p.qids||[]).indexOf(h)>-1;})[0];render(host?host.id:pages[0].id,h);}
  else if(anchors[h])render(anchors[h],h);
  else if(!current)render(pages[0].id);}
window.addEventListener("hashchange",route);
/* ---------- search ---------- */
function plain(h){var d=document.createElement("div");d.innerHTML=h||"";d.querySelectorAll("img").forEach(function(i){i.remove();});return d.textContent.replace(/\s+/g," ");}
var index=pages.map(function(p){var t=p.title+" "+plain(p.html)+" "+plain(p.case);
  (p.qids||[]).forEach(function(id){var q=qById[id];t+=" "+plain(q.stem)+" "+q.opts.map(plain).join(" ")+" "+plain(q.rat);});
  if(p.kind==="terms")t+=" "+D.terms.map(function(x){return x.t+" "+x.d;}).join(" ");return{id:p.id,title:p.title,text:t,low:t.toLowerCase()};});
function highlight(root,term){var low=term.toLowerCase(),w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),nodes=[],n;
  while((n=w.nextNode())){if(n.parentNode.closest("script,style,mark,button,input"))continue;if(n.nodeValue.toLowerCase().indexOf(low)>-1)nodes.push(n);}
  nodes.forEach(function(node){var txt=node.nodeValue,l=txt.toLowerCase(),frag=document.createDocumentFragment(),pos=0,i;
    while((i=l.indexOf(low,pos))>-1){frag.appendChild(document.createTextNode(txt.slice(pos,i)));var m=document.createElement("mark");m.textContent=txt.slice(i,i+term.length);frag.appendChild(m);pos=i+term.length;}
    frag.appendChild(document.createTextNode(txt.slice(pos)));node.parentNode.replaceChild(frag,node);});}
var qin=$("#q"),res=$("#results");
qin.addEventListener("input",function(){var term=qin.value.trim();res.innerHTML="";if(term.length<2)return;var low=term.toLowerCase(),hits=0;
  index.forEach(function(it){var i=it.low.indexOf(low);if(i<0)return;hits++;var c=0,j=-1;while((j=it.low.indexOf(low,j+1))>-1)c++;
    var a=Math.max(0,i-40),snip=(a?"…":"")+esc(it.text.slice(a,i))+"<mark>"+esc(it.text.slice(i,i+term.length))+"</mark>"+esc(it.text.slice(i+term.length,i+term.length+50))+"…";
    var li=el("li"),b=el("button");b.type="button";b.innerHTML="<strong>"+esc(it.title)+"</strong> ("+c+")<small>"+snip+"</small>";
    b.addEventListener("click",function(){pendingMark=term;if(current===it.id&&location.hash==="#"+it.id)render(it.id);else location.hash="#"+it.id;});li.appendChild(b);res.appendChild(li);});
  if(!hits)res.appendChild(el("li",null,"<small>No matches for “"+esc(term)+"”.</small>"));});
route();
})();
