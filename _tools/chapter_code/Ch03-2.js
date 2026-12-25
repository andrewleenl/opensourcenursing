
(function(){
"use strict";
var D=JSON.parse(document.getElementById('data').textContent);
var M=D.meta, P=D.pages, QS={}, TERMS=D.terms;
D.questions.forEach(function(q){QS[q.id]=q;});
var STORE=M.store;
function load(){try{var s=localStorage.getItem(STORE);return s?JSON.parse(s):{};}catch(e){return {};}}
function save(){try{localStorage.setItem(STORE,JSON.stringify(st));}catch(e){}}
var st=load(); st.read=st.read||{}; st.ans=st.ans||{}; st.learn=st.learn||{};
var GROUPS={Chapter:[],Study:[],"Back matter":[]};
P.forEach(function(p){
 var g=(p.kind==='terms'||p.kind==='case'||p.kind==='questions')?'Study':((p.id==='references'||p.id==='about')?'Back matter':'Chapter');
 p.group=g; GROUPS[g].push(p);
});
var byId={}; P.forEach(function(p,i){byId[p.id]=p;p.idx=i;});
var anchorMap={};
var tmp=document.createElement('div');
P.forEach(function(p){ if(!p.html) return; tmp.innerHTML=p.html; tmp.querySelectorAll('[id]').forEach(function(el){ if(!byId[el.id]) anchorMap[el.id]=p.id; }); p.text=(tmp.textContent||'').replace(/\s+/g,' '); });
P.forEach(function(p){ if(p.kind==='terms') p.text=TERMS.map(function(t){return t.t+' '+t.d;}).join(' '); if(p.qids){ p.text=(p.text||'')+' '+p.qids.map(function(id){var q=QS[id];return q.stem+' '+q.opts.join(' ');}).join(' ');} });

var $=function(s,r){return (r||document).querySelector(s);};
var main=$('#main'), toc=$('#toc'), side=$('#side');

function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function pageScore(p){ if(!p.qids) return null; var c=0; p.qids.forEach(function(id){ if(st.ans[id]&&st.ans[id].ok) c++; }); return c+'/'+p.qids.length; }

function buildToc(){
 var h='';
 Object.keys(GROUPS).forEach(function(g){
  h+='<h2>'+g+'</h2><ol>';
  GROUPS[g].forEach(function(p){
   var sc=pageScore(p), mark='';
   if(sc!==null){ mark='<span class="st'+(sc.split('/')[0]===sc.split('/')[1]?' done':'')+'">'+sc+'</span>'; }
   else if(st.read[p.id]){ mark='<span class="st done" aria-label="read">✓</span>'; }
   h+='<li><a href="#'+p.id+'" data-id="'+p.id+'">'+'<span>'+esc(p.title)+'</span>'+mark+'</a></li>';
  });
  h+='</ol>';
 });
 toc.innerHTML=h;
 updateMeter();
}
function updateMeter(){
 var r=P.filter(function(p){return st.read[p.id];}).length;
 var c=D.questions.filter(function(q){return st.ans[q.id]&&st.ans[q.id].ok;}).length;
 $('#meter').textContent=r+' of '+P.length+' pages read · '+c+' of '+D.questions.length+' questions correct';
 $('#bar').style.width=Math.round(100*r/P.length)+'%';
}

function qHTML(q){
 var type=q.multi?'checkbox':'radio', h='<div class="qcard" data-qid="'+q.id+'">';
 h+='<div class="qmeta"><span class="chip">Question '+q.n+'</span><span class="chip'+(q.tag==='RN'?' rn':'')+'">'+q.tag+'</span><span class="chip">'+q.level+'</span>'+(q.multi?'<span class="chip">Select all that apply</span>':'')+'</div>';
 h+='<fieldset><legend>'+q.stem+'</legend>';
 q.opts.forEach(function(o,i){ var L='abcdef'[i]; h+='<label class="opt" data-l="'+L+'"><input type="'+type+'" name="'+q.id+'" value="'+L+'"><span><strong>'+L.toUpperCase()+'.</strong> '+o+'</span></label>'; });
 h+='</fieldset><div class="qactions"><button type="button" class="btn primary chk">Check answer</button><button type="button" class="btn rst">Try again</button></div><div class="fb" hidden aria-live="polite"></div></div>';
 return h;
}
function wireQ(card){
 var id=card.getAttribute('data-qid'), q=QS[id];
 var fb=card.querySelector('.fb');
 function show(sel){
  var ok=sel.length===q.ans.length&&sel.every(function(s){return q.ans.indexOf(s)>-1;});
  card.querySelectorAll('.opt').forEach(function(o){ var L=o.getAttribute('data-l'); o.classList.remove('correct','wrong'); if(q.ans.indexOf(L)>-1) o.classList.add('correct'); else if(sel.indexOf(L)>-1) o.classList.add('wrong'); });
  fb.hidden=false; fb.className='fb '+(ok?'ok':'bad');
  fb.innerHTML='<p class="verdict">'+(ok?'Correct.':'Not quite. Correct answer: '+q.ans.map(function(a){return a.toUpperCase();}).join(', ')+'.')+'</p><p>'+q.rat+'</p>';
  return ok;
 }
 card.querySelector('.chk').addEventListener('click',function(){
  var sel=[].map.call(card.querySelectorAll('input:checked'),function(i){return i.value;});
  if(!sel.length){ fb.hidden=false; fb.className='fb'; fb.innerHTML='<p class="verdict">Choose an answer first.</p>'; return; }
  var ok=show(sel); st.ans[id]={sel:sel,ok:ok}; save(); buildToc(); markCurrent(); updateScore();
 });
 card.querySelector('.rst').addEventListener('click',function(){
  card.querySelectorAll('input').forEach(function(i){i.checked=false;});
  card.querySelectorAll('.opt').forEach(function(o){o.classList.remove('correct','wrong');});
  fb.hidden=true; delete st.ans[id]; save(); buildToc(); markCurrent(); updateScore();
 });
 var prev=st.ans[id];
 if(prev){ prev.sel.forEach(function(v){ var i=card.querySelector('input[value="'+v+'"]'); if(i) i.checked=true; }); show(prev.sel); }
}
var curPage=null;
function updateScore(){ var el=$('#pscore'); if(el&&curPage) el.textContent='Score: '+pageScore(curPage); }

function renderHome(){
 var list=P.filter(function(p){return p.id!=='home';}).map(function(p){return '<li><a href="#'+p.id+'">'+esc(p.title)+'</a></li>';}).join('');
 return '<section class="hero"><p class="kicker">Chapter '+M.chapter+'</p><h1>'+esc(M.title)+'</h1><p class="by">'+esc(M.author)+' · '+esc(M.version)+'</p>'+
  '<p>'+M.blurb+'</p><div class="actions"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#terms">Key terms</a><a class="btn" href="#case-1">Anchor case</a></div></section>'+
  '<h2>In this chapter</h2><ol class="inthis">'+list+'</ol>'+
  '<p>'+esc(M.book)+' · '+esc(M.org)+' · '+esc(M.licence)+'</p>';
}
var deckIdx=0, deckMode='all', flipped=false;
function deckList(){ return deckMode==='all'?TERMS:TERMS.filter(function(t){return st.learn[t.t];}); }
function renderTerms(){
 return '<p>Use the flashcards to review the '+TERMS.length+' key terms in this chapter. Select a card to flip it. Mark terms you are still learning to build a shorter review deck.</p>'+
 '<div class="deck-ctrl" role="group" aria-label="Deck"><button type="button" class="btn small" id="dAll" aria-pressed="true">All</button><button type="button" class="btn small" id="dLearn" aria-pressed="false">Still learning</button><span class="deck-pos" id="dPos" aria-live="polite"></span></div>'+
 '<button type="button" class="card" id="card"></button>'+
 '<div class="deck-ctrl"><button type="button" class="btn" id="dPrev">← Previous</button><button type="button" class="btn" id="dMark"></button><button type="button" class="btn primary" id="dNext">Next →</button></div>'+
 '<details><summary>Show all terms as a list</summary><dl class="termlist">'+TERMS.map(function(t){return '<dt>'+esc(t.t)+'</dt><dd>'+esc(t.d)+'</dd>';}).join('')+'</dl></details>';
}
function drawCard(){
 var L=deckList(), c=$('#card'); if(!c) return;
 if(!L.length){ c.innerHTML='<span class="cd">No terms marked as still learning yet.</span>'; $('#dPos').textContent=''; $('#dMark').textContent='Mark as still learning'; return; }
 if(deckIdx>=L.length) deckIdx=0; if(deckIdx<0) deckIdx=L.length-1;
 var t=L[deckIdx];
 c.innerHTML=flipped?'<span class="cd">'+esc(t.d)+'</span><span class="hint">Select to see the term</span>':'<span class="ct">'+esc(t.t)+'</span><span class="hint">Select to see the definition</span>';
 c.setAttribute('aria-label',(flipped?'Definition of '+t.t+': '+t.d:'Term: '+t.t)+'. Select to flip.');
 $('#dPos').textContent='Card '+(deckIdx+1)+' of '+L.length;
 $('#dMark').textContent=st.learn[t.t]?'Got it (remove from still learning)':'Mark as still learning';
}
function wireTerms(){
 deckIdx=0; flipped=false; deckMode='all';
 $('#card').addEventListener('click',function(){flipped=!flipped;drawCard();});
 $('#dNext').addEventListener('click',function(){deckIdx++;flipped=false;drawCard();});
 $('#dPrev').addEventListener('click',function(){deckIdx--;flipped=false;drawCard();});
 $('#dMark').addEventListener('click',function(){ var L=deckList(); if(!L.length) return; var t=L[deckIdx]; if(st.learn[t.t]) delete st.learn[t.t]; else st.learn[t.t]=1; save(); drawCard(); });
 $('#dAll').addEventListener('click',function(){deckMode='all';deckIdx=0;flipped=false;$('#dAll').setAttribute('aria-pressed','true');$('#dLearn').setAttribute('aria-pressed','false');drawCard();});
 $('#dLearn').addEventListener('click',function(){deckMode='learn';deckIdx=0;flipped=false;$('#dLearn').setAttribute('aria-pressed','true');$('#dAll').setAttribute('aria-pressed','false');drawCard();});
 drawCard();
}

function render(id,anchor,hl){
 var p=byId[id]||P[0]; curPage=p;
 var h='<article class="page" aria-labelledby="ptitle">';
 if(p.kind!=='home') h+='<h1 id="ptitle" tabindex="-1">'+esc(p.title)+'</h1>';
 else h+='<span id="ptitle" class="sr-only" tabindex="-1">'+esc(M.title)+'</span>';
 if(p.kind==='home') h+=renderHome();
 else if(p.kind==='terms') h+=renderTerms();
 else if(p.kind==='case'){ h+='<p class="score" id="pscore"></p>'+p.html.replace(/<div class="qslot" data-q="(q\d+)"><\/div>/g,function(m,qid){return qHTML(QS[qid]);}); }
 else if(p.kind==='questions'){ h+='<p>'+p.intro+'</p><p class="score" id="pscore"></p>'+p.qids.map(function(qid){return qHTML(QS[qid]);}).join(''); }
 else h+=p.html;
 var pv=P[p.idx-1], nx=P[p.idx+1];
 h+='<nav class="pager" aria-label="Pages">'+(pv?'<a class="prev" href="#'+pv.id+'"><span class="lbl">← Previous</span><b>'+esc(pv.title)+'</b></a>':'<span></span>')+(nx?'<a class="next" href="#'+nx.id+'"><span class="lbl">Next →</span><b>'+esc(nx.title)+'</b></a>':'')+'</nav></article>';
 main.innerHTML=h;
 main.querySelectorAll('.qcard').forEach(wireQ);
 if(p.kind==='terms') wireTerms();
 updateScore();
 st.read[p.id]=1; save(); buildToc(); markCurrent();
 document.title=p.title+' · Chapter '+M.chapter+' · '+M.book;
 if(hl) highlight(hl);
 if(anchor){ var el=document.getElementById(anchor); if(el){ el.scrollIntoView(); return; } }
 window.scrollTo(0,0); var t=$('#ptitle'); if(t) t.focus({preventScroll:true});
}
function markCurrent(){ toc.querySelectorAll('a').forEach(function(a){ if(curPage&&a.getAttribute('data-id')===curPage.id) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); }); }
function route(){
 var hsh=decodeURIComponent(location.hash.slice(1));
 if(!hsh){ render('home'); return; }
 if(byId[hsh]){ render(hsh); }
 else if(anchorMap[hsh]){ if(!curPage||curPage.id!==anchorMap[hsh]) render(anchorMap[hsh],hsh); else { var el=document.getElementById(hsh); if(el) el.scrollIntoView(); } }
 else render('home');
 side.classList.remove('open'); $('#menuBtn').setAttribute('aria-expanded','false');
}
window.addEventListener('hashchange',route);

/* search */
var qi=$('#q'), res=$('#results');
function highlight(term){
 if(!term||term.length<2) return;
 var re=new RegExp('('+term.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','gi');
 var walker=document.createTreeWalker(main,NodeFilter.SHOW_TEXT,{acceptNode:function(n){ return n.parentNode&&/^(SCRIPT|STYLE|MARK)$/.test(n.parentNode.nodeName)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT; }});
 var nodes=[],n; while((n=walker.nextNode())) if(re.test(n.nodeValue)) nodes.push(n);
 nodes.forEach(function(node){ var span=document.createElement('span'); span.innerHTML=esc(node.nodeValue).replace(re,'<mark>$1</mark>'); node.parentNode.replaceChild(span,node); });
 var first=main.querySelector('mark'); if(first) first.scrollIntoView({block:'center'});
}
qi.addEventListener('input',function(){
 var v=qi.value.trim(); res.innerHTML='';
 if(v.length<2) return;
 var lv=v.toLowerCase(), out=0;
 P.forEach(function(p){
  var t=(p.text||p.title), i=t.toLowerCase().indexOf(lv);
  if(i<0&&p.title.toLowerCase().indexOf(lv)<0) return;
  if(out++>=25) return;
  var snip=i>=0?t.substr(Math.max(0,i-50),v.length+110):'';
  var re=new RegExp('('+v.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','gi');
  var li=document.createElement('li');
  li.innerHTML='<button type="button" class="res btn"><span class="rt">'+esc(p.title).replace(re,'<mark>$1</mark>')+'</span><span class="rs">…'+esc(snip).replace(re,'<mark>$1</mark>')+'…</span></button>';
  li.firstChild.addEventListener('click',function(){ history.pushState(null,'','#'+p.id); render(p.id,null,v); side.classList.remove('open'); });
  res.appendChild(li);
 });
 if(!out) res.innerHTML='<li class="rs">No matches.</li>';
});

/* theme */
var themes=['auto','light','dark'];
function applyTheme(){ var t=st.theme||'auto'; if(t==='auto') document.documentElement.removeAttribute('data-theme'); else document.documentElement.setAttribute('data-theme',t); var b=$('#themeBtn'); b.textContent='Theme: '+t.charAt(0).toUpperCase()+t.slice(1); b.setAttribute('aria-label','Colour theme: '+t+'. Select to change.'); }
$('#themeBtn').addEventListener('click',function(){ var i=themes.indexOf(st.theme||'auto'); st.theme=themes[(i+1)%3]; save(); applyTheme(); });
applyTheme();

/* menu */
$('#menuBtn').addEventListener('click',function(){ var o=side.classList.toggle('open'); this.setAttribute('aria-expanded',o?'true':'false'); if(o) qi.focus(); });
document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&side.classList.contains('open')){ side.classList.remove('open'); $('#menuBtn').setAttribute('aria-expanded','false'); $('#menuBtn').focus(); } });

buildToc(); route();
})();

