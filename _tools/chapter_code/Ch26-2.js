
(function(){
"use strict";
var D=JSON.parse(document.getElementById('data').textContent);
var M=D.meta, P=D.pages, QS={}, L="abcdefghij";
D.questions.forEach(function(q){QS[q.id]=q;});
var KEY=M.store;
function load(){try{var s=localStorage.getItem(KEY);return s?JSON.parse(s):{};}catch(e){return {};}}
var S=load(); S.read=S.read||{}; S.ans=S.ans||{}; S.rev=S.rev||{}; S.learn=S.learn||{}; S.theme=S.theme||"auto";
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
var main=document.getElementById('main'), toc=document.getElementById('toc'), qIn=document.getElementById('q');

/* heading index: any id inside page html -> page id */
var IDX={}, TEXT={};
var tmp=document.createElement('div');
P.forEach(function(p){
  IDX[p.id]=p.id;
  var h=p.html||'';
  if(p.case) h+=p.case;
  (p.qids||[]).forEach(function(id){var q=QS[id]; if(q.reveal) h+=q.reveal; h+=' '+q.stem+' '+q.opts.join(' ')+' '+q.rat;});
  if(p.kind==='terms') D.terms.forEach(function(t){h+=' '+t.t+' '+t.d;});
  var re=/id="([^"]+)"/g,m; while((m=re.exec(h))){ if(!IDX[m[1]]) IDX[m[1]]=p.id; }
  tmp.innerHTML=h.replace(/<img[^>]*>/g,''); TEXT[p.id]=(tmp.textContent||'').replace(/\s+/g,' ');
});
document.getElementById('sbBook').textContent=M.book;
document.getElementById('sbChap').textContent='Chapter '+M.chapter+': '+M.title;

/* theme */
var tb=document.getElementById('themeBtn');
function applyTheme(){document.documentElement.setAttribute('data-theme',S.theme);tb.textContent='Theme: '+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);}
tb.addEventListener('click',function(){S.theme={auto:'light',light:'dark',dark:'auto'}[S.theme]||'auto';save();applyTheme();});
applyTheme();

/* menu */
var side=document.getElementById('side'), mb=document.getElementById('menuBtn');
mb.addEventListener('click',function(){var o=side.classList.toggle('open');mb.setAttribute('aria-expanded',o?'true':'false');});
function closeMenu(){side.classList.remove('open');mb.setAttribute('aria-expanded','false');}

function qScore(p){var c=0;(p.qids||[]).forEach(function(id){if(S.ans[id]&&S.ans[id].ok)c++;});return c;}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}

function buildToc(cur){
  var groups={}, order=[];
  P.forEach(function(p){if(!groups[p.group]){groups[p.group]=[];order.push(p.group);}groups[p.group].push(p);});
  var h='';
  order.forEach(function(g){
    h+='<h2>'+esc(g)+'</h2><ul>';
    groups[g].forEach(function(p){
      var st='';
      if(p.qids&&p.qids.length){var n=p.qids.filter(function(id){return S.ans[id];}).length; if(n) st=qScore(p)+'/'+p.qids.length;}
      else if(S.read[p.id]) st='✓<span class="sr-only"> read</span>';
      h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':'')+'><span>'+esc(p.title)+'</span>'+(st?'<span class="st">'+st+'</span>':'')+'</a></li>';
    });
    h+='</ul>';
  });
  toc.innerHTML=h;
  var r=Object.keys(S.read).filter(function(k){return IDX[k]===k;}).length, tq=D.questions.length;
  var c=D.questions.filter(function(q){return S.ans[q.id]&&S.ans[q.id].ok;}).length;
  document.getElementById('progText').textContent=r+' of '+P.length+' pages read · '+c+' of '+tq+' questions correct';
  document.getElementById('barFill').style.width=Math.round(100*r/P.length)+'%';
}

function pager(i){
  var h='<nav class="pager" aria-label="Previous and next page">';
  h+= i>0?'<a href="#'+P[i-1].id+'"><small>Previous</small>'+esc(P[i-1].title)+'</a>':'<span></span>';
  h+= i<P.length-1?'<a href="#'+P[i+1].id+'" style="text-align:right"><small>Next</small>'+esc(P[i+1].title)+'</a>':'<span></span>';
  return h+'</nav>';
}

/* questions */
function qHtml(q){
  var type=q.multi?'checkbox':'radio', h='<div class="q" id="'+q.id+'"><fieldset><legend><span class="tags">'+(q.multi?'Select all that apply':'Multiple choice')+' · '+esc(q.tag)+' · '+esc(q.level)+'</span><span class="qn">Question '+q.n+'.</span> '+q.stem+'</legend>';
  q.opts.forEach(function(o,i){
    var id=q.id+'-'+L[i];
    h+='<label class="opt" for="'+id+'"><input type="'+type+'" name="'+q.id+'" id="'+id+'" value="'+L[i]+'"><span class="lt">'+L[i].toUpperCase()+'.</span><span>'+o+'</span></label>';
  });
  h+='</fieldset><div class="qbtns"><button class="btn" type="button" data-check="'+q.id+'">Check answer</button><button class="btn ghost" type="button" data-reset="'+q.id+'" hidden>Try again</button></div><div class="fbwrap" aria-live="polite"></div></div>';
  return h;
}
function showResult(q,el){
  var a=S.ans[q.id]; if(!a) return;
  el.querySelectorAll('input').forEach(function(inp){
    inp.checked=a.sel.indexOf(inp.value)>-1; inp.disabled=true;
    var lab=inp.parentNode, isAns=q.ans.indexOf(inp.value)>-1;
    lab.classList.toggle('right',isAns); lab.classList.toggle('wrong',inp.checked&&!isAns);
  });
  el.querySelector('[data-check]').disabled=true; el.querySelector('[data-reset]').hidden=false;
  var keys=q.ans.map(function(x){return x.toUpperCase();}).join(', ');
  el.querySelector('.fbwrap').innerHTML='<div class="fb '+(a.ok?'ok':'no')+'"><p class="verdict">'+(a.ok?'Correct.':'Not quite. The correct answer'+(q.ans.length>1?'s are ':' is ')+keys+'.')+'</p>'+q.rat+'</div>';
}
function bindQuestions(p){
  main.querySelectorAll('[data-check]').forEach(function(b){
    b.addEventListener('click',function(){
      var q=QS[b.getAttribute('data-check')], el=document.getElementById(q.id);
      var sel=[].slice.call(el.querySelectorAll('input:checked')).map(function(x){return x.value;});
      if(!sel.length){el.querySelector('.fbwrap').innerHTML='<div class="fb no"><p class="verdict">Choose an answer first.</p></div>';return;}
      var ok=sel.length===q.ans.length&&sel.every(function(x){return q.ans.indexOf(x)>-1;});
      S.ans[q.id]={sel:sel,ok:ok}; save(); showResult(q,el); updateGates(p); buildToc(p.id);
    });
  });
  main.querySelectorAll('[data-reset]').forEach(function(b){
    b.addEventListener('click',function(){
      var q=QS[b.getAttribute('data-reset')], el=document.getElementById(q.id);
      delete S.ans[q.id]; save();
      el.querySelectorAll('input').forEach(function(inp){inp.disabled=false;inp.checked=false;inp.parentNode.classList.remove('right','wrong');});
      el.querySelector('[data-check]').disabled=false; b.hidden=true; el.querySelector('.fbwrap').innerHTML='';
      buildToc(p.id); el.querySelector('input').focus();
    });
  });
  main.querySelectorAll('[data-reveal]').forEach(function(b){
    b.addEventListener('click',function(){S.rev[b.getAttribute('data-reveal')]=1;save();updateGates(p,true);});
  });
  p.qids.forEach(function(id){var el=document.getElementById(id); if(el) showResult(QS[id],el);});
  updateGates(p);
}
function updateGates(p,focus){
  if(p.kind!=='case') return;
  var open=true;
  p.qids.forEach(function(id,i){
    var q=QS[id];
    if(q.reveal){
      var prev=p.qids[i-1], ok=open&&(S.ans[prev]||S.rev[id]);
      var r=document.getElementById('rv-'+id), g=document.getElementById('gt-'+id);
      if(ok&&r.hidden&&focus){ r.hidden=false; var hh=r.querySelector('h3'); if(hh){hh.setAttribute('tabindex','-1');hh.focus();} }
      r.hidden=!ok; g.hidden=!!ok; if(!ok) open=false;
    }
    var qe=document.getElementById(id); if(qe) qe.hidden=!open;
  });
}

/* terms */
var fcIdx=0, fcFlip=false, fcMode='all';
function termsList(){return fcMode==='all'?D.terms:D.terms.filter(function(t){return S.learn[t.t];});}
function renderCard(){
  var list=termsList(), box=document.getElementById('fc');
  if(!box) return;
  if(!list.length){box.innerHTML='<p>No terms marked as still learning. Choose <strong>All</strong> to review every term.</p>';return;}
  if(fcIdx>=list.length) fcIdx=0;
  var t=list[fcIdx];
  box.innerHTML='<button class="card" id="card" type="button" aria-label="'+(fcFlip?'Definition shown. Activate to show term.':'Term: '+esc(t.t)+'. Activate to show definition.')+'">'+(fcFlip?'<span class="def">'+t.d+'</span>':'<span class="term">'+esc(t.t)+'</span>')+'<span class="hint">'+(fcFlip?'Showing definition':'Select to flip')+'</span></button>'+
    '<div class="fc-nav"><button class="btn ghost" type="button" id="fcPrev">← Previous</button><span aria-live="polite">Card '+(fcIdx+1)+' of '+list.length+'</span>'+
    '<button class="btn ghost" type="button" id="fcLearn" aria-pressed="'+(S.learn[t.t]?'true':'false')+'">'+(S.learn[t.t]?'✓ Still learning':'Mark still learning')+'</button>'+
    '<button class="btn ghost" type="button" id="fcNext">Next →</button></div>';
  document.getElementById('card').onclick=function(){fcFlip=!fcFlip;renderCard();document.getElementById('card').focus();};
  document.getElementById('fcPrev').onclick=function(){fcIdx=(fcIdx-1+list.length)%list.length;fcFlip=false;renderCard();};
  document.getElementById('fcNext').onclick=function(){fcIdx=(fcIdx+1)%list.length;fcFlip=false;renderCard();};
  document.getElementById('fcLearn').onclick=function(){if(S.learn[t.t])delete S.learn[t.t];else S.learn[t.t]=1;save();renderCard();document.getElementById('fcLearn').focus();};
}

/* highlight search term in rendered page */
function highlight(term){
  if(!term||term.length<2) return null;
  var re=new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi'), first=null;
  var w=document.createTreeWalker(main,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode.closest('script,style,mark,button')?NodeFilter.FILTER_REJECT:(re.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_SKIP);}});
  var nodes=[],n; while((n=w.nextNode())) nodes.push(n);
  nodes.forEach(function(node){
    re.lastIndex=0; var frag=document.createDocumentFragment(), s=node.nodeValue, last=0, m;
    while((m=re.exec(s))){frag.appendChild(document.createTextNode(s.slice(last,m.index)));var mk=document.createElement('mark');mk.textContent=m[0];frag.appendChild(mk);if(!first)first=mk;last=m.index+m[0].length;}
    frag.appendChild(document.createTextNode(s.slice(last))); node.parentNode.replaceChild(frag,node);
  });
  return first;
}

var hlTerm='';
function render(){
  var hash=decodeURIComponent(location.hash.slice(1))||'home';
  if(hash.indexOf('search=')===0){qIn.value=hash.slice(7);renderSearch(qIn.value);hash='home';}
  var pid=IDX[hash]||'home', i=P.findIndex(function(p){return p.id===pid;}), p=P[i];
  var h='<p class="kicker">Chapter '+M.chapter+(p.id==='home'?'':' · '+esc(M.title))+'</p>';
  if(p.kind==='home'){
    h+='<h1>'+esc(M.title)+'</h1><p class="meta-line">'+esc(M.book)+' · '+esc(M.author)+' · '+esc(M.version)+'</p>'+p.html+'<h2 id="home-contents">Contents</h2><div class="home-grid">';
    P.forEach(function(x){if(x.id!=='home')h+='<a href="#'+x.id+'"><strong>'+esc(x.title)+'</strong></a>';});
    h+='</div><p><a class="btn" href="#outcomes" style="display:inline-block;text-decoration:none">Begin the chapter →</a></p>';
  } else {
    h+='<h1>'+esc(p.title)+'</h1>';
    if(p.kind==='text'||p.kind==='about') h+=p.html;
    if(p.kind==='terms'){
      h+='<p>Every term in bold in this chapter is listed here. Flip the cards to test yourself, and mark the ones you are still learning so you can review just those.</p>';
      h+='<div class="fc-ctrl" role="group" aria-label="Choose cards"><button class="btn ghost" type="button" data-mode="all" aria-pressed="'+(fcMode==='all')+'">All ('+D.terms.length+')</button><button class="btn ghost" type="button" data-mode="learn" aria-pressed="'+(fcMode==='learn')+'">Still learning ('+Object.keys(S.learn).length+')</button></div><div id="fc"></div>';
      h+='<h2 id="terms-list">All terms</h2><dl class="glossary">';
      D.terms.forEach(function(t){h+='<dt>'+esc(t.t)+'</dt><dd>'+t.d+'</dd>';});
      h+='</dl>';
    }
    if(p.kind==='case'||p.kind==='questions'){
      if(p.kind==='case') h+='<p>This case unfolds as you work through it. New information appears after you answer the question before it.</p><div class="case">'+p.case+'</div>';
      else h+='<p>Answer each question, then check your answer to see the rationale.</p>';
      p.qids.forEach(function(id){
        var q=QS[id];
        if(p.kind==='case'&&q.reveal){
          h+='<div class="gate" id="gt-'+id+'"><p>Answer question '+(q.n-1)+' to continue the case, or <button class="btn ghost" type="button" data-reveal="'+id+'">show the next part now</button>.</p></div>';
          h+='<div class="case reveal" id="rv-'+id+'" hidden>'+q.reveal+'</div>';
        }
        h+=qHtml(q);
      });
    }
  }
  h+=pager(i);
  main.innerHTML=h;
  document.title=(p.id==='home'?'':p.title+' · ')+'Chapter '+M.chapter+': '+M.title;
  S.read[p.id]=1; save(); buildToc(p.id); closeMenu();
  if(p.kind==='terms'){
    main.querySelectorAll('[data-mode]').forEach(function(b){b.onclick=function(){fcMode=b.getAttribute('data-mode');fcIdx=0;fcFlip=false;render();};});
    renderCard();
  }
  if(p.qids&&p.qids.length) bindQuestions(p);
  var first=hlTerm?highlight(hlTerm):null; hlTerm='';
  var target=(hash!==pid)?document.getElementById(hash):null;
  if(target){ var qd=target.closest('[hidden]'); if(!qd){ target.scrollIntoView(); } else window.scrollTo(0,0); }
  else if(first){ first.scrollIntoView({block:'center'}); }
  else { window.scrollTo(0,0); main.focus({preventScroll:true}); }
}

/* Results are listed under the search box, so the reader keeps their page and an open phone menu cannot cover them. */
function renderSearch(term){
  term=term.trim(); var h='', n=0, box=document.getElementById('results');
  if(term.length>1){
    var lt=term.toLowerCase(), re=new RegExp('('+esc(term).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','gi');
    P.forEach(function(p){var t=TEXT[p.id], k=t.toLowerCase().indexOf(lt); if(k<0) return; n++;
      h+='<li><a href="#'+p.id+'"><strong>'+esc(p.title)+'</strong>…'+esc(t.slice(Math.max(0,k-40),k+term.length+60)).replace(re,'<mark>$1</mark>')+'…</a></li>';});
  }
  box.innerHTML=h;
  document.getElementById('hitCount').textContent=term.length<2?'':n?n+(n===1?' page':' pages')+' found':'No matches. Try a shorter or different term.';
}
document.getElementById('results').addEventListener('click',function(e){var a=e.target.closest('a'); if(!a) return; e.preventDefault();
  hlTerm=qIn.value.trim(); var h=a.getAttribute('href'); if(location.hash===h) render(); else location.hash=h;});
var st;
qIn.addEventListener('input',function(){clearTimeout(st);st=setTimeout(function(){renderSearch(qIn.value);},250);});
qIn.addEventListener('keydown',function(e){if(e.key==='Escape'){qIn.value='';renderSearch('');}});
window.addEventListener('hashchange',render);
render();
})();
