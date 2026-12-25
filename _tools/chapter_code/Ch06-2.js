
(function(){
'use strict';
var D=JSON.parse(document.getElementById('data').textContent);
var M=D.meta, P=D.pages, QS={}, idx={};
D.questions.forEach(function(q){QS[q.id]=q;});
P.forEach(function(p,i){idx[p.id]=i;});
var LET='abcdefgh';
// ---------- storage ----------
var S={read:{},ans:{},learn:{},theme:'auto'};
function load(){try{var r=localStorage.getItem(M.store);if(r){var o=JSON.parse(r);for(var k in o)S[k]=o[k];}}catch(e){}}
function save(){try{localStorage.setItem(M.store,JSON.stringify(S));}catch(e){}}
load();
// ---------- helpers ----------
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function strip(h){return String(h).replace(/<img[^>]*>/g,' ').replace(/<[^>]+>/g,' ').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/\s+/g,' ').trim();}
var elemPage={};
P.forEach(function(p){var h=p.html||'';var re=/\sid="([^"]+)"/g,m;while((m=re.exec(h))){elemPage[m[1]]=p.id;}
  (p.qids||[]).forEach(function(id){var q=QS[id];if(q&&q.pre){var r2=/\sid="([^"]+)"/g,m2;while((m2=r2.exec(q.pre))){elemPage[m2[1]]=p.id;}}});});
function pageText(p){var t=p.title+' '+strip(p.html||'')+' '+strip(p.case||'');(p.qids||[]).forEach(function(id){var q=QS[id];t+=' '+strip(q.pre||'')+' '+strip(q.stem)+' '+strip(q.opts.join(' '))+' '+strip(q.rat);});if(p.kind==='terms'){D.terms.forEach(function(t2){t+=' '+t2.t+' '+t2.d;});}return t;}
var TEXT=P.map(pageText);
// ---------- theme ----------
var themeBtn=document.getElementById('themeBtn');
function applyTheme(){var t=S.theme||'auto';if(t==='auto')document.documentElement.removeAttribute('data-theme');else document.documentElement.setAttribute('data-theme',t);themeBtn.textContent='Theme: '+(t==='auto'?'Auto':t==='light'?'Light':'Dark');themeBtn.setAttribute('aria-label','Colour theme: '+themeBtn.textContent.replace('Theme: ','')+'. Activate to change.');}
themeBtn.addEventListener('click',function(){S.theme=S.theme==='auto'?'light':S.theme==='light'?'dark':'auto';save();applyTheme();});
applyTheme();
// ---------- menu ----------
var side=document.getElementById('side'),menuBtn=document.getElementById('menuBtn');
menuBtn.addEventListener('click',function(){var o=side.classList.toggle('open');menuBtn.setAttribute('aria-expanded',o?'true':'false');});
// ---------- progress ----------
function qScore(p){var c=0,n=(p.qids||[]).length;(p.qids||[]).forEach(function(id){if(S.ans[id]&&S.ans[id].ok)c++;});return{c:c,n:n};}
function meter(){var r=0;P.forEach(function(p){if(S.read[p.id])r++;});var c=0;D.questions.forEach(function(q){if(S.ans[q.id]&&S.ans[q.id].ok)c++;});
  var pct=Math.round(100*r/P.length);
  document.getElementById('meter').innerHTML=r+' of '+P.length+' pages read · '+c+' of '+D.questions.length+' questions correct<div class="bar" role="progressbar" aria-label="Pages read" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+pct+'"><span style="width:'+pct+'%"></span></div>';}
// ---------- TOC ----------
var GROUPS=[['Chapter',function(p){return['home','outcomes','introduction','summary'].indexOf(p.id)>-1||/^s\d/.test(p.id);}],['Study',function(p){return['terms','case','questions'].indexOf(p.kind)>-1;}],['Back matter',function(p){return['references','about'].indexOf(p.id)>-1;}]];
function toc(cur){var h='';GROUPS.forEach(function(g){var items=P.filter(g[1]);if(!items.length)return;h+='<h2>'+g[0]+'</h2><ol>';items.forEach(function(p){var st='';if(p.qids&&p.qids.length){var s=qScore(p);st=s.c+'/'+s.n;}else if(S.read[p.id])st='✓<span class="sr-only" style="position:absolute;left:-9999px"> read</span>';h+='<li><a class="toc-link" href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':'')+'><span>'+esc(p.title)+'</span><span class="st">'+st+'</span></a></li>';});h+='</ol>';});document.getElementById('toc').innerHTML=h;}
// ---------- renderers ----------
function pager(i){var h='<nav class="pager" aria-label="Page navigation">';if(i>0)h+='<a class="prev" href="#'+P[i-1].id+'"><small>← Previous</small><b>'+esc(P[i-1].title)+'</b></a>';if(i<P.length-1)h+='<a class="next" href="#'+P[i+1].id+'"><small>Next →</small><b>'+esc(P[i+1].title)+'</b></a>';return h+'</nav>';}
function home(){var h='<section class="hero"><p class="kicker">Chapter '+esc(M.chapter)+'</p><h1>'+esc(M.title)+'</h1><p class="byline">'+esc(M.book)+'<br>'+esc(M.author)+' · '+esc(M.org)+' · '+esc(M.version)+'</p><div class="actions"><a class="btn primary" href="#'+P[1].id+'">Start reading →</a><a class="btn" href="#terms">Key terms</a><a class="btn" href="#case-1">Anchor case</a></div></section>';
  h+='<p>This chapter explains how the body defends tissue oxygen delivery, how nurses recognize the early cues of clinical deterioration, and how the four types of shock (hypovolemic, cardiogenic, obstructive, and distributive) are assessed and managed in Canadian acute care. It includes 16 figures, an unfolding anchor case, a second case, two practice sets, and '+D.questions.length+' questions with full rationales.</p>';
  h+='<h2>In this chapter</h2><ol class="inchapter">';P.slice(1).forEach(function(p){h+='<li><a href="#'+p.id+'">'+esc(p.title)+'</a></li>';});return h+'</ol>';}
function about(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function terms(){var mode=S.deckMode||'all';var list=D.terms.filter(function(t){return mode==='all'||S.learn[t.t];});
 var h='<h1>Key Terms</h1><p>Flip each card to check your understanding. Mark the terms you are still learning to build a focused review deck.</p><div class="deck-controls" role="group" aria-label="Deck"><button class="btn small" type="button" data-deck="all" aria-pressed="'+(mode==='all')+'">All ('+D.terms.length+')</button><button class="btn small" type="button" data-deck="learn" aria-pressed="'+(mode==='learn')+'">Still learning ('+Object.keys(S.learn).filter(function(k){return S.learn[k];}).length+')</button><button class="btn small" type="button" id="listBtn" aria-expanded="false" aria-controls="termList">Show all terms as a list</button></div>';
 if(!list.length){h+='<p class="note">No terms marked as still learning yet. Choose <strong>All</strong> and mark terms as you review.</p>';}
 else{var i=Math.min(S.cardIdx||0,list.length-1);var t=list[i];var flipped=!!S.flip;
  h+='<button class="card" type="button" id="card" aria-live="polite" aria-label="'+(flipped?'Definition of '+esc(t.t)+'. Activate to show the term.':'Term: '+esc(t.t)+'. Activate to show the definition.')+'"><span class="side-label">'+(flipped?'Definition':'Term')+' · '+(i+1)+' of '+list.length+'</span>'+(flipped?'<span class="def">'+esc(t.d)+'</span>':'<span class="term">'+esc(t.t)+'</span>')+'</button>';
  h+='<div class="card-nav"><button class="btn small" type="button" id="cPrev">← Previous</button><button class="btn small" type="button" id="cLearn" aria-pressed="'+(!!S.learn[t.t])+'">'+(S.learn[t.t]?'Marked: still learning':'Mark as still learning')+'</button><button class="btn small" type="button" id="cNext">Next →</button></div>';}
 h+='<div id="termList" hidden><dl class="termlist">'+D.terms.map(function(t){return '<dt>'+esc(t.t)+'</dt><dd>'+esc(t.d)+'</dd>';}).join('')+'</dl></div>';return h;}
function bindTerms(){var pg=document.getElementById('page');
 pg.querySelectorAll('[data-deck]').forEach(function(b){b.addEventListener('click',function(){S.deckMode=b.getAttribute('data-deck');S.cardIdx=0;S.flip=false;save();rerender();});});
 var mode=S.deckMode||'all';var list=D.terms.filter(function(t){return mode==='all'||S.learn[t.t];});
 var card=document.getElementById('card');if(card){card.addEventListener('click',function(){S.flip=!S.flip;save();rerender('card');});
  document.getElementById('cPrev').addEventListener('click',function(){S.cardIdx=((S.cardIdx||0)-1+list.length)%list.length;S.flip=false;save();rerender('cPrev');});
  document.getElementById('cNext').addEventListener('click',function(){S.cardIdx=((S.cardIdx||0)+1)%list.length;S.flip=false;save();rerender('cNext');});
  document.getElementById('cLearn').addEventListener('click',function(){var t=list[Math.min(S.cardIdx||0,list.length-1)];S.learn[t.t]=!S.learn[t.t];save();rerender('cLearn');});}
 var lb=document.getElementById('listBtn'),tl=document.getElementById('termList');lb.addEventListener('click',function(){var open=tl.hidden;tl.hidden=!open;lb.setAttribute('aria-expanded',open?'true':'false');lb.textContent=open?'Hide the term list':'Show all terms as a list';});}
function qhtml(q){var st=S.ans[q.id];var done=st&&st.checked;var type=q.multi?'checkbox':'radio';
 var h='';if(q.pre)h+=q.pre;
 h+='<div class="q" id="'+q.id+'"><div class="q-head"><span class="q-num">Question '+q.n+'</span><span class="badge'+(q.tag==='RN'?' rn':'')+'">'+esc(q.tag)+'</span><span class="badge">'+esc(q.level)+'</span>'+(q.multi?'<span class="badge">Select all that apply</span>':'')+'</div><fieldset><legend>'+q.stem+'</legend>';
 q.opts.forEach(function(o,i){var L=LET[i];var sel=st&&st.sel&&st.sel.indexOf(L)>-1;var cls='opt';if(done){var isAns=q.ans.indexOf(L)>-1;if(isAns)cls+=' correct';else if(sel)cls+=' wrong';}
  h+='<label class="'+cls+'"><input type="'+type+'" name="'+q.id+'" value="'+L+'"'+(sel?' checked':'')+(done?' disabled':'')+'><span class="letter">'+L.toUpperCase()+'.</span><span>'+o+'</span></label>';});
 h+='</fieldset><div class="q-actions">'+(done?'<button class="btn small" type="button" data-retry="'+q.id+'">Try again</button>':'<button class="btn primary small" type="button" data-check="'+q.id+'">Check answer</button>')+'</div>';
 if(done){h+='<div class="feedback '+(st.ok?'ok':'bad')+'" role="status"><p class="verdict">'+(st.ok?'Correct.':'Not quite. The correct answer'+(q.ans.length>1?'s are ':' is ')+q.ans.map(function(a){return a.toUpperCase();}).join(', ')+'.')+'</p><p>'+q.rat+'</p></div>';}
 return h+'</div>';}
function qpage(p){var h='<h1>'+esc(p.title)+'</h1>';if(p.case)h+=p.case;else h+='<p>Answer each question, then check your answer to see the rationale. Your answers are saved in this browser.</p>';var s=qScore(p);h+='<p class="score-line" id="score">Score: '+s.c+' of '+s.n+' correct</p>';p.qids.forEach(function(id){h+=qhtml(QS[id]);});return h;}
function bindQ(p){var pg=document.getElementById('page');
 pg.querySelectorAll('[data-check]').forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-check'),q=QS[id];var sel=[].slice.call(pg.querySelectorAll('input[name="'+id+'"]:checked')).map(function(i){return i.value;});
   if(!sel.length){var leg=pg.querySelector('#'+id+' legend');b.textContent='Choose an answer first';setTimeout(function(){b.textContent='Check answer';},1500);return;}
   var ok=sel.length===q.ans.length&&sel.every(function(x){return q.ans.indexOf(x)>-1;});S.ans[id]={sel:sel,ok:ok,checked:true};save();rerender(null,id);});});
 pg.querySelectorAll('[data-retry]').forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-retry');delete S.ans[id];save();rerender(null,id);});});}
// ---------- highlight ----------
var curQ='';
function highlight(root,term){if(!term||term.length<2)return;var re=new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi');var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){var t=n.parentNode&&n.parentNode.nodeName;return /SCRIPT|STYLE|MARK|BUTTON|TEXTAREA/.test(t)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT;}});var nodes=[];while(w.nextNode())nodes.push(w.currentNode);var first=null;
 nodes.forEach(function(n){if(!re.test(n.nodeValue))return;re.lastIndex=0;var f=document.createDocumentFragment(),last=0,m,s=n.nodeValue;while((m=re.exec(s))){f.appendChild(document.createTextNode(s.slice(last,m.index)));var mk=document.createElement('mark');mk.textContent=m[0];f.appendChild(mk);if(!first)first=mk;last=m.index+m[0].length;}f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n);});return first;}
// ---------- search ----------
var qIn=document.getElementById('q'),res=document.getElementById('results');
function doSearch(){var t=qIn.value.trim();curQ=t;if(t.length<2){res.innerHTML='';return;}var lt=t.toLowerCase(),out=[];
 P.forEach(function(p,i){var tx=TEXT[i],k=tx.toLowerCase().indexOf(lt);if(k<0)return;var n=tx.toLowerCase().split(lt).length-1;var a=Math.max(0,k-50),b=Math.min(tx.length,k+t.length+70);var snip=(a>0?'… ':'')+esc(tx.slice(a,k))+'<mark>'+esc(tx.slice(k,k+t.length))+'</mark>'+esc(tx.slice(k+t.length,b))+(b<tx.length?' …':'');out.push('<li><a class="res" href="#'+p.id+'"><b>'+esc(p.title)+' ('+n+')</b>'+snip+'</a></li>');});
 res.innerHTML=out.length?out.join(''):'<li class="none">No matches.</li>';}
qIn.addEventListener('input',doSearch);
// ---------- router ----------
var current=null;
function render(focusMain){var h=decodeURIComponent((location.hash||'').slice(1));var target=null,pid=h;
 if(!(h in idx)){if(elemPage[h]){pid=elemPage[h];target=h;}else pid=P[0].id;}
 var i=idx[pid],p=P[i];current=p.id;var html='';
 if(p.kind==='home')html=home();else if(p.kind==='about')html=about();else if(p.kind==='terms')html=terms();else if(p.kind==='case'||p.kind==='questions')html=qpage(p);else html='<h1>'+esc(p.title)+'</h1>'+p.html;
 var pg=document.getElementById('page');pg.innerHTML=html+pager(i);
 if(p.kind==='terms')bindTerms();if(p.qids)bindQ(p);
 S.read[p.id]=true;save();toc(p.id);meter();document.title=p.title+' · Chapter '+M.chapter+': '+M.title;
 side.classList.remove('open');menuBtn.setAttribute('aria-expanded','false');
 var mk=curQ?highlight(pg,curQ):null;
 if(target){var el=document.getElementById(target);if(el){el.scrollIntoView();return;}}
 if(mk){mk.scrollIntoView({block:'center'});return;}
 window.scrollTo(0,0);if(focusMain)document.getElementById('main').focus({preventScroll:true});}
function rerender(focusId,qid){var y=window.scrollY;var p=P[idx[current]];var i=idx[current];var pg=document.getElementById('page');var html=p.kind==='terms'?terms():qpage(p);pg.innerHTML=html+pager(i);if(p.kind==='terms')bindTerms();if(p.qids)bindQ(p);toc(p.id);meter();window.scrollTo(0,y);
 if(focusId){var f=document.getElementById(focusId);if(f)f.focus();}
 if(qid){var q=document.getElementById(qid);if(q){var b=q.querySelector('button');if(b)b.focus({preventScroll:true});}}}
window.addEventListener('hashchange',function(){render(true);});
document.getElementById('chapTitle').textContent='Chapter '+M.chapter+': '+M.title;
render(false);
})();
