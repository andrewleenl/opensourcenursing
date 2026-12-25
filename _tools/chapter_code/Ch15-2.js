
(function(){
"use strict";
var D = JSON.parse(document.getElementById('data').textContent);
var M = D.meta, P = D.pages, QS = {};
D.questions.forEach(function(q){ QS[q.id]=q; });
var LET = "abcdefgh".split("");
var main = document.getElementById('main');

/* ---------- storage (always guarded) ---------- */
var mem = {read:{}, ans:{}, learn:{}, theme:"auto"};
function load(){ try{ var s = localStorage.getItem(M.store); if(s){ var o=JSON.parse(s); for(var k in o){ mem[k]=o[k]; } } }catch(e){} }
function save(){ try{ localStorage.setItem(M.store, JSON.stringify(mem)); }catch(e){} }
load();

/* ---------- helpers ---------- */
function el(tag, attrs, html){ var e=document.createElement(tag); if(attrs){ for(var k in attrs){ if(k==='class'){e.className=attrs[k];} else {e.setAttribute(k,attrs[k]);} } } if(html!=null){ e.innerHTML=html; } return e; }
function strip(h){ var d=document.createElement('div'); d.innerHTML=h||''; return (d.textContent||'').replace(/\s+/g,' ').trim(); }
function esc(s){ return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];}); }
function pageById(id){ for(var i=0;i<P.length;i++){ if(P[i].id===id) return P[i]; } return null; }
function idx(id){ for(var i=0;i<P.length;i++){ if(P[i].id===id) return i; } return -1; }
function group(p){ if(p.kind==='case'||p.kind==='questions'||p.kind==='terms') return 'Study'; if(p.id==='references'||p.kind==='about') return 'Back matter'; return 'Chapter'; }

/* ---------- static text ---------- */
document.getElementById('bookTitle').textContent = M.book;
document.getElementById('sideBook').textContent = M.book;
document.getElementById('sideCh').textContent = 'Chapter ' + M.chapter + ': ' + M.title;

/* ---------- theme ---------- */
var themeBtn=document.getElementById('themeBtn');
function applyTheme(){ var t=mem.theme||'auto'; if(t==='auto'){ document.documentElement.removeAttribute('data-theme'); } else { document.documentElement.setAttribute('data-theme',t); } themeBtn.textContent='Theme: '+t.charAt(0).toUpperCase()+t.slice(1); themeBtn.setAttribute('aria-label','Theme: '+t+'. Activate to change theme.'); }
themeBtn.addEventListener('click',function(){ var order=['auto','light','dark']; mem.theme=order[(order.indexOf(mem.theme||'auto')+1)%3]; save(); applyTheme(); });
applyTheme();

/* ---------- mobile menu ---------- */
var side=document.getElementById('side'), menuBtn=document.getElementById('menuBtn');
function setMenu(open){ side.classList.toggle('open',open); menuBtn.setAttribute('aria-expanded',open?'true':'false'); menuBtn.textContent=open?'Close':'Menu'; }
menuBtn.addEventListener('click',function(){ setMenu(!side.classList.contains('open')); });
document.addEventListener('keydown',function(e){ if(e.key==='Escape' && side.classList.contains('open')){ setMenu(false); menuBtn.focus(); } });

/* ---------- scoring ---------- */
function isCorrect(q){ var a=mem.ans[q.id]; if(!a||!a.checked) return false; var s=(a.sel||[]).slice().sort().join(','); return s===q.ans.slice().sort().join(','); }
function pageScore(p){ var n=(p.qids||[]).length, c=0; (p.qids||[]).forEach(function(id){ if(QS[id]&&isCorrect(QS[id])) c++; }); return [c,n]; }
function updateMeter(){
  var countable=P.filter(function(p){return p.kind!=='home';});
  var read=countable.filter(function(p){return mem.read[p.id];}).length;
  var qn=D.questions.length, qc=D.questions.filter(isCorrect).length;
  document.getElementById('meterText').textContent = read+' of '+countable.length+' pages read · '+qc+' of '+qn+' questions correct';
  document.getElementById('meterBar').style.width = Math.round(100*(read+qc)/(countable.length+qn))+'%';
}

/* ---------- table of contents ---------- */
function buildToc(cur){
  var toc=document.getElementById('toc'); toc.innerHTML='';
  ['Chapter','Study','Back matter'].forEach(function(g){
    var items=P.filter(function(p){return group(p)===g;}); if(!items.length) return;
    toc.appendChild(el('h2',null,esc(g)));
    var ol=el('ol');
    items.forEach(function(p){
      var a=el('a',{href:'#'+p.id});
      var label=el('span',null,esc(p.title)); a.appendChild(label);
      var right='';
      if(p.qids&&p.qids.length){ var s=pageScore(p); right=s[0]+'/'+s[1]; }
      else if(mem.read[p.id]){ right='✓'; }
      if(right){ var t=el('span',{class:'tick'},right); if(right==='✓'){ t.setAttribute('aria-label','read'); } else { t.setAttribute('aria-label',right.replace('/',' of ')+' correct'); } a.appendChild(t); }
      if(p.id===cur){ a.setAttribute('aria-current','page'); }
      var li=el('li'); li.appendChild(a); ol.appendChild(li);
    });
    toc.appendChild(ol);
  });
}

/* ---------- question rendering ---------- */
function renderQuestion(q){
  var wrap=el('div',{class:'q',id:'q-'+q.id});
  var meta=el('div',{class:'q-meta'});
  meta.appendChild(el('span',{class:'pill'+(q.tag==='RN'?' rn':'')},esc(q.tag)));
  meta.appendChild(el('span',{class:'pill'},esc(q.level)));
  meta.appendChild(el('span',{class:'pill'},q.multi?'Select all that apply':'Multiple choice'));
  wrap.appendChild(meta);
  var fs=el('fieldset'); var lg=el('legend'); lg.innerHTML='<span class="qn">Question '+q.n+'.</span> '+q.stem; fs.appendChild(lg);
  var state=mem.ans[q.id]||{sel:[],checked:false};
  var type=q.multi?'checkbox':'radio';
  q.opts.forEach(function(o,i){
    var L=LET[i], id='opt-'+q.id+'-'+L;
    var lab=el('label',{class:'opt','for':id});
    var inp=el('input',{type:type,name:'n-'+q.id,id:id,value:L});
    if(state.sel.indexOf(L)>-1) inp.checked=true;
    lab.appendChild(inp);
    lab.appendChild(el('span',{class:'let'},L.toUpperCase()+'.'));
    lab.appendChild(el('span',null,o));
    fs.appendChild(lab);
  });
  wrap.appendChild(fs);
  var actions=el('div',{class:'q-actions'});
  var check=el('button',{type:'button',class:'btn'},'Check answer');
  var reset=el('button',{type:'button',class:'btn secondary'},'Try again');
  actions.appendChild(check); actions.appendChild(reset); wrap.appendChild(actions);
  var fb=el('div',{class:'feedback',role:'status','aria-live':'polite'}); fb.hidden=true; wrap.appendChild(fb);
  function selected(){ return Array.prototype.slice.call(fs.querySelectorAll('input:checked')).map(function(x){return x.value;}); }
  function show(){
    var st=mem.ans[q.id]; var labels=fs.querySelectorAll('.opt');
    labels.forEach(function(l){ l.classList.remove('correct','wrong'); });
    if(!st||!st.checked){ fb.hidden=true; return; }
    labels.forEach(function(l,i){ var L=LET[i]; if(q.ans.indexOf(L)>-1){ l.classList.add('correct'); } else if(st.sel.indexOf(L)>-1){ l.classList.add('wrong'); } });
    var ok=isCorrect(q);
    fb.className='feedback '+(ok?'ok':'no');
    var key=q.ans.map(function(x){return x.toUpperCase();}).join(', ');
    fb.innerHTML='<p class="verdict">'+(ok?'Correct.':'Not quite. The correct answer'+(q.ans.length>1?'s are ':' is ')+key+'.')+'</p><div>'+q.rat+'</div>';
    fb.hidden=false;
  }
  check.addEventListener('click',function(){
    var s=selected();
    if(!s.length){ fb.className='feedback no'; fb.innerHTML='<p class="verdict">Choose '+(q.multi?'at least one option':'an option')+' first.</p>'; fb.hidden=false; return; }
    mem.ans[q.id]={sel:s,checked:true}; save(); show(); updateMeter(); buildToc(currentId); updateScoreLine();
  });
  reset.addEventListener('click',function(){
    delete mem.ans[q.id]; save(); fs.querySelectorAll('input').forEach(function(i){i.checked=false;}); show(); updateMeter(); buildToc(currentId); updateScoreLine();
    var first=fs.querySelector('input'); if(first) first.focus();
  });
  fs.addEventListener('change',function(){ var st=mem.ans[q.id]; if(st&&st.checked){ return; } mem.ans[q.id]={sel:selected(),checked:false}; save(); });
  show();
  return wrap;
}
var scoreLineEl=null;
function updateScoreLine(){ if(!scoreLineEl) return; var p=pageById(currentId); var s=pageScore(p); scoreLineEl.textContent='Score on this page: '+s[0]+' of '+s[1]+' correct'; }

/* ---------- page kinds ---------- */
function renderHome(){
  var h='<div class="hero"><p class="num">Chapter '+esc(M.chapter)+'</p><h2>'+esc(M.title)+'</h2>'+
    '<p class="by">'+esc(M.author)+' · '+esc(M.org)+' · '+esc(M.version)+'</p>'+
    '<p>'+(M.intro||'')+'</p><p><a class="btn" href="#'+P[1].id+'">Start reading</a> <a class="btn secondary" href="#case-1">Go to the anchor case</a></p></div>';
  h+='<h3>In this chapter</h3><ul class="cards">';
  P.forEach(function(p){ if(p.kind==='home') return; var sub=group(p); var extra=''; if(p.qids&&p.qids.length){ extra=' · '+p.qids.length+' questions'; } h+='<li><a href="#'+p.id+'"><b>'+esc(p.title)+'</b><span class="small">'+sub+extra+(mem.read[p.id]?' · read':'')+'</span></a></li>'; });
  h+='</ul><h3>How to use this chapter</h3><p>Read the sections in order, then work through the two unfolding cases and the practice sets. Each question gives you a full rationale after you check your answer. Your progress is saved in this browser when storage is available. Questions tagged <b>Core</b> are for all students; questions tagged <b>RN</b> are written at RN complexity.</p>';
  return h;
}
function renderAbout(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function renderTerms(){
  var terms=D.terms.slice();
  var wrap=el('div');
  wrap.appendChild(el('h2',null,'Key Terms'));
  wrap.appendChild(el('p',null,'Flip each card to check your definition. Mark the terms you are still learning, then switch to <b>Still learning</b> to review only those. A full list follows the deck.'));
  var mode='all', pos=0, flipped=false;
  var ctr=el('div',{class:'fc-controls'});
  var seg=el('div',{class:'seg',role:'group','aria-label':'Which cards to show'});
  var bAll=el('button',{type:'button','aria-pressed':'true'},'All'); var bLearn=el('button',{type:'button','aria-pressed':'false'},'Still learning');
  seg.appendChild(bAll); seg.appendChild(bLearn); ctr.appendChild(seg);
  var count=el('span',{class:'small','aria-live':'polite'}); ctr.appendChild(count);
  wrap.appendChild(ctr);
  var card=el('button',{type:'button',class:'card','aria-live':'polite'});
  wrap.appendChild(card);
  var nav=el('div',{class:'fc-nav'});
  var prev=el('button',{type:'button',class:'btn secondary'},'← Previous');
  var mark=el('button',{type:'button',class:'btn secondary'},'');
  var next=el('button',{type:'button',class:'btn secondary'},'Next →');
  nav.appendChild(prev); nav.appendChild(mark); nav.appendChild(next); wrap.appendChild(nav);
  function deck(){ return mode==='all'?terms:terms.filter(function(t){return mem.learn[t.t];}); }
  function draw(){
    var d=deck(); if(pos>=d.length) pos=Math.max(0,d.length-1);
    count.textContent=d.length?('Card '+(pos+1)+' of '+d.length):'No cards marked as still learning.';
    if(!d.length){ card.innerHTML='<span class="def">Mark cards as "Still learning" in the All view to build this deck.</span>'; mark.disabled=true; prev.disabled=next.disabled=true; return; }
    mark.disabled=false; prev.disabled=next.disabled=d.length<2;
    var t=d[pos];
    card.innerHTML = flipped ? '<span class="face-label">Definition</span><span class="term">'+esc(t.t)+'</span><span class="def">'+t.d+'</span>' : '<span class="face-label">Term · select to flip</span><span class="term">'+esc(t.t)+'</span>';
    card.setAttribute('aria-label', flipped ? (t.t+': '+strip(t.d)) : ('Term: '+t.t+'. Activate to show the definition.'));
    mark.textContent = mem.learn[t.t] ? 'Remove from Still learning' : 'Mark as Still learning';
  }
  card.addEventListener('click',function(){ flipped=!flipped; draw(); });
  prev.addEventListener('click',function(){ var d=deck(); pos=(pos-1+d.length)%d.length; flipped=false; draw(); });
  next.addEventListener('click',function(){ var d=deck(); pos=(pos+1)%d.length; flipped=false; draw(); });
  mark.addEventListener('click',function(){ var t=deck()[pos]; if(!t) return; if(mem.learn[t.t]){ delete mem.learn[t.t]; } else { mem.learn[t.t]=1; } save(); draw(); });
  bAll.addEventListener('click',function(){ mode='all'; pos=0; flipped=false; bAll.setAttribute('aria-pressed','true'); bLearn.setAttribute('aria-pressed','false'); draw(); });
  bLearn.addEventListener('click',function(){ mode='learn'; pos=0; flipped=false; bLearn.setAttribute('aria-pressed','true'); bAll.setAttribute('aria-pressed','false'); draw(); });
  draw();
  wrap.appendChild(el('h3',null,'All terms'));
  var dl=el('dl',{class:'term-list'});
  terms.forEach(function(t){ dl.appendChild(el('dt',null,esc(t.t))); dl.appendChild(el('dd',null,t.d)); });
  wrap.appendChild(dl);
  return wrap;
}
function renderQuestionPage(p){
  var wrap=el('div');
  wrap.appendChild(el('h2',null,esc(p.title)));
  if(p.html) wrap.appendChild(el('div',null,p.html));
  scoreLineEl=el('p',{class:'score-line','aria-live':'polite'}); wrap.appendChild(scoreLineEl);
  var placed={};
  if(p.case){
    var ct=el('div',{class:'case-text'}); ct.innerHTML=p.case; wrap.appendChild(ct);
    ct.querySelectorAll('[data-qids]').forEach(function(sec){
      var ids=sec.getAttribute('data-qids').split(',').map(function(s){return s.trim();});
      var holder=el('div',{class:'stage-qs'});
      ids.forEach(function(id){ if(QS[id]&&(p.qids||[]).indexOf(id)>-1){ holder.appendChild(renderQuestion(QS[id])); placed[id]=1; } });
      sec.parentNode.insertBefore(holder, sec.nextSibling);
    });
  }
  (p.qids||[]).forEach(function(id){ if(!placed[id]&&QS[id]) wrap.appendChild(renderQuestion(QS[id])); });
  return wrap;
}

/* ---------- search ---------- */
var index=P.map(function(p){
  var txt=p.title+' '+strip(p.html)+' '+strip(p.case||'');
  (p.qids||[]).forEach(function(id){ var q=QS[id]; if(q){ txt+=' '+strip(q.stem)+' '+q.opts.map(strip).join(' ')+' '+strip(q.rat); } });
  if(p.kind==='terms') txt+=' '+D.terms.map(function(t){return t.t+' '+strip(t.d);}).join(' ');
  return {id:p.id,title:p.title,text:txt};
});
var qbox=document.getElementById('q'), res=document.getElementById('results'), currentQuery='';
function reEsc(s){ return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'); }
qbox.addEventListener('input',function(){
  var v=qbox.value.trim(); currentQuery=v; res.innerHTML='';
  if(v.length<2) { highlight(); return; }
  var re=new RegExp(reEsc(v),'i'), n=0;
  index.forEach(function(it){
    var m=it.text.search(re); if(m<0) return; n++;
    var s=Math.max(0,m-50), snip=(s?'…':'')+it.text.substr(s,140)+'…';
    var li=el('li'); var a=el('a',{href:'#'+it.id});
    a.innerHTML='<b>'+esc(it.title)+'</b>'+esc(snip).replace(new RegExp(reEsc(esc(v)),'ig'),function(x){return '<mark>'+x+'</mark>';});
    li.appendChild(a); res.appendChild(li);
  });
  if(!n) res.appendChild(el('li',{class:'small'},'No matches.'));
  highlight();
});
function highlight(){
  main.querySelectorAll('mark.hit').forEach(function(m){ var t=document.createTextNode(m.textContent); m.parentNode.replaceChild(t,m); });
  main.normalize();
  var v=currentQuery; if(v.length<2) return;
  var re=new RegExp(reEsc(v),'ig'), tre=new RegExp(reEsc(v),'i');
  var walker=document.createTreeWalker(main,NodeFilter.SHOW_TEXT,{acceptNode:function(n){ if(!n.nodeValue.trim()) return NodeFilter.FILTER_REJECT; var p=n.parentNode; if(p.closest('script,style,mark,button')) return NodeFilter.FILTER_REJECT; return tre.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT; }});
  var nodes=[]; while(walker.nextNode()) nodes.push(walker.currentNode);
  nodes.forEach(function(n){
    var frag=document.createDocumentFragment(), last=0, s=n.nodeValue; re.lastIndex=0; var m;
    while((m=re.exec(s))){ frag.appendChild(document.createTextNode(s.slice(last,m.index))); var mk=el('mark',{class:'hit'}); mk.textContent=m[0]; frag.appendChild(mk); last=m.index+m[0].length; }
    frag.appendChild(document.createTextNode(s.slice(last))); n.parentNode.replaceChild(frag,n);
  });
  var first=main.querySelector('mark.hit'); if(first && !main._noScroll) first.scrollIntoView({block:'center'});
}

/* ---------- router ---------- */
var currentId=null;
function route(){
  var h=decodeURIComponent((location.hash||'').replace(/^#/,''));
  var target=h, anchor=null;
  if(!pageById(h)){
    // An anchor inside a page (e.g., a figure or heading id)
    var found=null;
    if(h){ for(var i=0;i<P.length;i++){ var html=(P[i].html||'')+(P[i].case||''); if(html.indexOf('id="'+h+'"')>-1){ found=P[i].id; break; } } }
    target=found||P[0].id; anchor=found?h:null;
  }
  render(target, anchor);
}
function render(id, anchor){
  var p=pageById(id); currentId=id; scoreLineEl=null;
  main.innerHTML='';
  var g=group(p); var kicker=el('p',{class:'page-kicker'},'Chapter '+esc(M.chapter)+' · '+(g==='Chapter'?'Reading':esc(g)));
  main.appendChild(kicker);
  var body;
  if(p.kind==='home'){ body=el('div',null,renderHome()); }
  else if(p.kind==='about'){ body=el('div',null,renderAbout()); }
  else if(p.kind==='terms'){ body=renderTerms(); }
  else if(p.kind==='case'||p.kind==='questions'){ body=renderQuestionPage(p); }
  else { body=el('div',null,p.html); }
  main.appendChild(body);
  updateScoreLine();
  // pager
  var i=idx(id), pager=el('nav',{class:'pager','aria-label':'Previous and next page'});
  if(i>0){ var pa=el('a',{href:'#'+P[i-1].id}); pa.innerHTML='<span>Previous</span>'+esc(P[i-1].title); pager.appendChild(pa); } else { pager.appendChild(el('span')); }
  if(i<P.length-1){ var na=el('a',{href:'#'+P[i+1].id,style:'text-align:right'}); na.innerHTML='<span>Next</span>'+esc(P[i+1].title); pager.appendChild(na); }
  main.appendChild(pager);
  if(p.kind!=='home'){ mem.read[id]=1; save(); }
  buildToc(id); updateMeter();
  document.title=p.title+' · Chapter '+M.chapter+': '+M.title+' · OpenSourceNursing.ca';
  if(side.classList.contains('open')) setMenu(false);
  main._noScroll=!!anchor;
  highlight();
  if(anchor){ var a=document.getElementById(anchor); if(a){ a.scrollIntoView(); a.setAttribute('tabindex','-1'); a.focus({preventScroll:true}); return; } }
  window.scrollTo(0,0);
  var h2=main.querySelector('h2'); if(h2){ h2.setAttribute('tabindex','-1'); h2.focus({preventScroll:true}); } else { main.focus({preventScroll:true}); }
}
window.addEventListener('hashchange',route);
route();
})();
