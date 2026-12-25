
(function(){
"use strict";
var D=JSON.parse(document.getElementById('data').textContent);
var M=D.meta, P=D.pages, Q={}, LETTERS="abcdefghij";
D.questions.forEach(function(q){Q[q.id]=q;});
var KEY=M.store;
function load(){try{var s=localStorage.getItem(KEY);return s?JSON.parse(s):{};}catch(e){return {};}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(st));}catch(e){}}
var st=load(); st.read=st.read||{}; st.ans=st.ans||{}; st.learn=st.learn||{}; st.theme=st.theme||"auto";
var $=function(s,r){return (r||document).querySelector(s);};
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});};
var strip=function(h){var d=document.createElement('div');d.innerHTML=h||"";return (d.textContent||"").replace(/\s+/g," ").trim();};
var BOXLBL={"box-going-deeper":"Going Deeper · RN required, PN optional","box-scope-in-practice":"Scope in Practice","box-canadian-context":"Canadian Context","box-clinical-judgment":"Clinical Judgment","box-clinical-safety":"Clinical Safety","box-medications":"Medications","box-patient-education":"Patient Education","box-lifespan-considerations":"Lifespan Considerations","box-practice-story":"Practice Story"};
var GROUP={home:"Chapter",outcomes:"Chapter",introduction:"Chapter",summary:"Chapter",terms:"Study",references:"Back matter",about:"Back matter"};
function groupOf(p){if(GROUP[p.id])return GROUP[p.id];if(p.kind==="case"||p.kind==="questions")return "Study";return "Chapter";}

/* header/side text */
$('#hdr-book').textContent=M.book;
$('#side-book').textContent=M.book;
$('#side-chapter').textContent="Chapter "+M.chapter+": "+M.title;

/* theme */
function applyTheme(){var r=document.documentElement;if(st.theme==="auto")r.removeAttribute('data-theme');else r.setAttribute('data-theme',st.theme);
  var b=$('#theme-btn');b.textContent="Theme: "+st.theme.charAt(0).toUpperCase()+st.theme.slice(1);b.setAttribute('aria-label',"Colour theme: "+st.theme+". Activate to change.");}
$('#theme-btn').addEventListener('click',function(){st.theme={auto:"light",light:"dark",dark:"auto"}[st.theme];save();applyTheme();});
applyTheme();

/* menu */
var side=$('#side'),mb=$('#menu-btn');
mb.addEventListener('click',function(){var o=side.classList.toggle('open');mb.setAttribute('aria-expanded',o?"true":"false");});
function closeMenu(){side.classList.remove('open');mb.setAttribute('aria-expanded',"false");}
document.addEventListener('keydown',function(e){if(e.key==="Escape"&&side.classList.contains('open')){closeMenu();mb.focus();}});

/* scoring */
function score(p){var q=p.qids||[],c=0;q.forEach(function(id){if(st.ans[id]&&st.ans[id].ok)c++;});return [c,q.length];}
function totals(){var r=0;P.forEach(function(p){if(st.read[p.id])r++;});var c=0;D.questions.forEach(function(q){if(st.ans[q.id]&&st.ans[q.id].ok)c++;});return {r:r,np:P.length,c:c,nq:D.questions.length};}
function renderMeter(){var t=totals();$('#meter').innerHTML=esc(t.r+" of "+t.np+" pages read · "+t.c+" of "+t.nq+" questions correct")+'<div class="bar" aria-hidden="true"><span style="width:'+Math.round(100*t.r/t.np)+'%"></span></div>';}

/* toc */
function renderToc(cur){var groups={"Chapter":[],"Study":[],"Back matter":[]};
  P.forEach(function(p){groups[groupOf(p)].push(p);});
  var h="";Object.keys(groups).forEach(function(g){h+='<h2 id="toc-'+g.replace(/\s/g,'')+'">'+g+'</h2><ul aria-labelledby="toc-'+g.replace(/\s/g,'')+'">';
    groups[g].forEach(function(p){var s="";if(p.qids&&p.qids.length){var sc=score(p);s='<span class="st" aria-label="'+sc[0]+' of '+sc[1]+' correct">'+sc[0]+'/'+sc[1]+'</span>';}
      else if(st.read[p.id]){s='<span class="st" aria-label="read">✓</span>';}
      h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':'')+'><span>'+esc(p.title)+'</span>'+s+'</a></li>';});
    h+='</ul>';});
  $('#toc').innerHTML=h;}

/* question rendering */
function qHTML(q){var type=q.multi?"checkbox":"radio",a=st.ans[q.id];
  var h='<div class="q" id="'+q.id+'"><div class="meta"><span>Question '+q.n+'</span><span class="tag'+(q.tag==="RN"?" rn":"")+'">'+(q.tag==="RN"?"RN":"Core")+'</span>'+(q.multi?'<span>Select all that apply</span>':'')+'</div><fieldset><legend>'+q.stem+'</legend>';
  q.opts.forEach(function(o,i){var L=LETTERS[i],chk=a&&a.sel.indexOf(L)>-1?" checked":"";
    h+='<label class="opt" data-l="'+L+'"><input type="'+type+'" name="'+q.id+'" value="'+L+'"'+chk+'><span class="lt">'+L.toUpperCase()+'.</span><span>'+o+'</span></label>';});
  h+='</fieldset><div class="actions"><button type="button" class="btn primary" data-check="'+q.id+'">Check answer</button><button type="button" class="btn" data-reset="'+q.id+'">Try again</button></div><div class="fb" aria-live="polite"></div></div>';return h;}
function showFb(q){var el=document.getElementById(q.id);if(!el)return;var a=st.ans[q.id],fb=el.querySelector('.fb');
  el.querySelectorAll('.opt').forEach(function(o){o.classList.remove('right','wrong');});
  if(!a||!a.checked){fb.innerHTML="";return;}
  el.querySelectorAll('.opt').forEach(function(o){var L=o.getAttribute('data-l');if(q.ans.indexOf(L)>-1)o.classList.add('right');else if(a.sel.indexOf(L)>-1)o.classList.add('wrong');});
  fb.innerHTML='<p class="verdict '+(a.ok?'ok">Correct.':'bad">Not quite.')+' The correct answer'+(q.ans.length>1?'s are ':' is ')+q.ans.map(function(x){return x.toUpperCase();}).join(', ')+'.</p><div class="rat">'+q.rat+'</div>';}
function check(id){var q=Q[id],el=document.getElementById(id);var sel=[].slice.call(el.querySelectorAll('input:checked')).map(function(i){return i.value;});
  if(!sel.length){el.querySelector('.fb').innerHTML='<p class="hint">Choose an answer first.</p>';return;}
  var ok=sel.length===q.ans.length&&sel.every(function(s){return q.ans.indexOf(s)>-1;});
  st.ans[id]={sel:sel,checked:true,ok:ok};save();showFb(q);renderMeter();renderToc(cur);
  var pg=pageById(cur);if(pg&&pg.kind==="case")unfold(pg);}
function reset(id){delete st.ans[id];save();var el=document.getElementById(id);el.querySelectorAll('input').forEach(function(i){i.checked=false;});showFb(Q[id]);renderMeter();renderToc(cur);}
function unfold(p){var show=true;(p.qids||[]).forEach(function(id){var w=document.getElementById('w-'+id);if(!w)return;w.hidden=!show;if(!(st.ans[id]&&st.ans[id].checked))show=false;});}

/* pages */
function pageById(id){for(var i=0;i<P.length;i++)if(P[i].id===id)return P[i];return null;}
function decorate(root){root.querySelectorAll('aside.box').forEach(function(b){var h=b.querySelector('h3');var cls=[].slice.call(b.classList).filter(function(c){return BOXLBL[c];})[0];if(h&&cls)h.setAttribute('data-label',BOXLBL[cls]);});}
function homeHTML(){var h='<p class="kicker">Chapter '+esc(M.chapter)+'</p><p>Welcome to <em>'+esc(M.book)+'</em>. This chapter follows the path from a local inflammatory response to infection, sepsis, and septic shock, with the nursing assessment and collaborative care that change outcomes at each step.</p>';
  h+='<p><b>Author:</b> '+esc(M.author)+'<br><b>Version:</b> '+esc(M.version)+(M.latest?' · <b>Latest update:</b> '+esc(M.latest):'')+'<br><b>Licence:</b> '+esc(M.licence)+'</p>';
  h+='<p><a class="btn primary" href="#outcomes">Start with the learning outcomes →</a></p><h2>In this chapter</h2><div class="cards">';
  P.forEach(function(p){if(p.id!=="home")h+='<a href="#'+p.id+'">'+esc(p.title)+'<span>'+groupOf(p)+'</span></a>';});
  h+='</div><h2>How to use this chapter</h2><ul><li>Your progress (pages read, answers, and flashcards you are still learning) is saved in this browser on this device only.</li><li>Questions tagged <span class="tag">Core</span> are for all students. Questions tagged <span class="tag rn">RN</span> reach RN-level complexity; PN students may use them for stretch practice.</li><li>Cases unfold: answer each question to reveal the next part of the story.</li><li>Use the search box to find any term across the chapter.</li></ul><h2>Feature boxes</h2><ul class="legend">';
  Object.keys(BOXLBL).forEach(function(k){h+='<li class="'+k+'">'+esc(BOXLBL[k])+'</li>';});
  return h+'</ul>';}
function aboutHTML(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
var deckI=0,deckF=false,deckMode="all";
function deckList(){return D.terms.filter(function(t){return deckMode==="all"||st.learn[t.t];});}
function termsHTML(){var nL=Object.keys(st.learn).filter(function(k){return st.learn[k];}).length;
  var h='<p>Use the flashcards to review the '+D.terms.length+' key terms in this chapter. Select a card (or press Enter) to flip it. Mark cards you are still learning to practise them separately.</p><div class="deck"><div class="ctrls" role="group" aria-label="Deck filter"><button type="button" class="btn" data-mode="all" aria-pressed="'+(deckMode==="all")+'">All ('+D.terms.length+')</button><button type="button" class="btn" data-mode="learn" aria-pressed="'+(deckMode==="learn")+'">Still learning ('+nL+')</button></div><div id="card-area"></div></div><h2>All key terms</h2><dl class="glossary">';
  D.terms.forEach(function(t){h+='<dt>'+esc(t.t)+'</dt><dd>'+esc(t.d)+'</dd>';});return h+'</dl>';}
function drawCard(){var L=deckList(),a=$('#card-area');if(!a)return;
  if(!L.length){a.innerHTML='<p>No cards marked "still learning" yet.</p>';return;}
  if(deckI>=L.length)deckI=0;var t=L[deckI];
  a.innerHTML='<p class="hint" aria-live="polite">Card '+(deckI+1)+' of '+L.length+'</p><button type="button" class="flash" id="flash" aria-label="'+esc(deckF?"Definition of "+t.t+": "+t.d+". Select to show term.":"Term: "+t.t+". Select to show definition.")+'">'+(deckF?'<span><span class="side-lbl">Definition</span><span class="d">'+esc(t.d)+'</span></span>':'<span><span class="side-lbl">Term</span><span class="t">'+esc(t.t)+'</span></span>')+'</button><div class="ctrls"><button type="button" class="btn" id="prev">← Previous</button><button type="button" class="btn" id="next">Next →</button><button type="button" class="btn" id="learn" aria-pressed="'+(!!st.learn[t.t])+'">Still learning</button><button type="button" class="btn" id="shuffle">Shuffle</button></div>';
  $('#flash').onclick=function(){deckF=!deckF;drawCard();$('#flash').focus();};
  $('#prev').onclick=function(){deckI=(deckI-1+L.length)%L.length;deckF=false;drawCard();$('#prev').focus();};
  $('#next').onclick=function(){deckI=(deckI+1)%L.length;deckF=false;drawCard();$('#next').focus();};
  $('#learn').onclick=function(){if(st.learn[t.t])delete st.learn[t.t];else st.learn[t.t]=true;save();var m=deckMode;render(cur,true);deckMode=m;var b=$('#learn');if(b)b.focus();};
  $('#shuffle').onclick=function(){for(var i=D.terms.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),x=D.terms[i];D.terms[i]=D.terms[j];D.terms[j]=x;}deckI=0;deckF=false;drawCard();$('#shuffle').focus();};}
function qPageHTML(p){var h="";if(p.html)h+=p.html;
  if(p.kind==="case"){h+='<div class="case"><h2 style="border:0;margin-top:0">The situation</h2>'+p.case+'</div><p class="hint">Answer each question to reveal the next part of the case. <button type="button" class="btn" id="reset-case">Reset this case</button></p>';}
  else h+='<p>Answer each question, then select <b>Check answer</b> to see the rationale.</p>';
  p.qids.forEach(function(id){var q=Q[id];h+='<div id="w-'+id+'">'+(q.pre?'<div class="reveal">'+q.pre+'</div>':'')+qHTML(q)+'</div>';});return h;}
var cur="home",pendingHL="";
function render(id,keepScroll){var p=pageById(id)||pageById('home');cur=p.id;var m=$('#main');var body;
  if(p.kind==="home")body=homeHTML();else if(p.kind==="about")body=aboutHTML();else if(p.kind==="terms")body=termsHTML();else if(p.kind==="case"||p.kind==="questions")body=qPageHTML(p);else body=p.html;
  var i=P.indexOf(p),prev=P[i-1],next=P[i+1];
  m.innerHTML='<article aria-labelledby="pt"><h1 id="pt" tabindex="-1">'+esc(p.title)+'</h1>'+body+'<nav class="pager" aria-label="Previous and next page">'+(prev?'<a href="#'+prev.id+'"><small>Previous</small>'+esc(prev.title)+'</a>':'<span></span>')+(next?'<a href="#'+next.id+'"><small>Next</small>'+esc(next.title)+'</a>':'<span></span>')+'</nav></article>';
  decorate(m);
  if(p.qids){p.qids.forEach(function(qid){showFb(Q[qid]);});if(p.kind==="case")unfold(p);
    var rc=$('#reset-case');if(rc)rc.onclick=function(){p.qids.forEach(function(qid){delete st.ans[qid];});save();render(p.id,true);renderMeter();};}
  if(p.kind==="terms"){m.querySelectorAll('[data-mode]').forEach(function(b){b.onclick=function(){deckMode=b.getAttribute('data-mode');deckI=0;deckF=false;render(cur,true);};});drawCard();}
  st.read[p.id]=true;save();renderMeter();renderToc(p.id);
  document.title=p.title+" · Ch "+M.chapter+" "+M.title+" · "+M.book;
  if(pendingHL){highlight(m,pendingHL);var mk=m.querySelector('mark');if(mk){mk.scrollIntoView({block:"center"});}pendingHL="";}
  else if(!keepScroll){window.scrollTo(0,0);$('#pt').focus({preventScroll:true});}}
document.addEventListener('click',function(e){var t=e.target.closest('[data-check],[data-reset]');if(!t)return;if(t.hasAttribute('data-check'))check(t.getAttribute('data-check'));else reset(t.getAttribute('data-reset'));});
window.addEventListener('hashchange',function(){var id=location.hash.slice(1);closeMenu();if(pageById(id))render(id);});

/* search */
var IDX=P.map(function(p){var t=p.title+" "+strip(p.html||"")+" "+strip(p.case||"");(p.qids||[]).forEach(function(id){var q=Q[id];t+=" "+strip(q.pre||"")+" "+strip(q.stem)+" "+q.opts.map(strip).join(" ")+" "+strip(q.rat);});if(p.kind==="terms")D.terms.forEach(function(x){t+=" "+x.t+" "+x.d;});return {id:p.id,title:p.title,t:t};});
function rx(s){return new RegExp(s.replace(/[.*+?^${}()|[\]\\]/g,"\\$&"),"gi");}
function highlight(root,term){if(!term||term.length<2)return;var re=rx(term),w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode.closest('script,style,mark,button,h1')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT;}}),ns=[];
  while(w.nextNode())if(re.test(w.currentNode.nodeValue)){ns.push(w.currentNode);}re.lastIndex=0;
  ns.forEach(function(n){var f=document.createDocumentFragment(),s=n.nodeValue,last=0;s.replace(re,function(m,off){f.appendChild(document.createTextNode(s.slice(last,off)));var k=document.createElement('mark');k.textContent=m;f.appendChild(k);last=off+m.length;});f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n);});}
function unhighlight(root){root.querySelectorAll('mark').forEach(function(k){k.replaceWith(document.createTextNode(k.textContent));});root.normalize();}
var tmr;$('#q').addEventListener('input',function(){clearTimeout(tmr);var v=this.value.trim();tmr=setTimeout(function(){doSearch(v);},150);});
function doSearch(v){var ul=$('#results'),m=$('#main');unhighlight(m);if(v.length<2){ul.innerHTML="";return;}
  var re=rx(v),out=[];IDX.forEach(function(x){var mm=x.t.match(re);if(mm){var i=x.t.search(re),a=Math.max(0,i-40),sn=(a?"…":"")+x.t.slice(a,i+v.length+60)+"…";out.push({id:x.id,title:x.title,n:mm.length,sn:sn});}});
  ul.innerHTML=out.length?out.map(function(o){return '<li><a href="#'+o.id+'" data-hl="1">'+esc(o.title)+' <span class="snip">'+o.n+' match'+(o.n>1?"es":"")+' · '+esc(o.sn).replace(rx(esc(v)),function(z){return '<mark>'+z+'</mark>';})+'</span></a></li>';}).join(""):'<li class="hint">No matches.</li>';
  highlight(m,v);}
$('#results').addEventListener('click',function(e){var a=e.target.closest('a');if(!a)return;e.preventDefault();pendingHL=$('#q').value.trim();var id=a.getAttribute('href').slice(1);closeMenu();if(id===cur)render(id,true);else location.hash=id;});

/* start */
render(pageById(location.hash.slice(1))?location.hash.slice(1):"home",true);
})();
