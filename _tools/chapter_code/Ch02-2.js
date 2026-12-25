
(function(){
"use strict";
var D=JSON.parse(document.getElementById('data').textContent);
var M=D.meta,P=D.pages,QS={};D.questions.forEach(function(q){QS[q.id]=q});
var KEY=M.store, S={read:{},ans:{},theme:'auto',learn:{}};
function load(){try{var x=JSON.parse(localStorage.getItem(KEY)||'{}');for(var k in x)S[k]=x[k]}catch(e){}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
load();
var $=function(id){return document.getElementById(id)};
var LET='abcdefgh';
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function strip(h){var d=document.createElement('div');d.innerHTML=h;return d.textContent||''}
// theme
function applyTheme(){document.documentElement.setAttribute('data-theme',S.theme);document.querySelectorAll('[data-th]').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-th')===S.theme?'true':'false')})}
document.querySelectorAll('[data-th]').forEach(function(b){b.addEventListener('click',function(){S.theme=b.getAttribute('data-th');save();applyTheme()})});
applyTheme();
$('bookName').textContent=M.book;$('chName').textContent='Chapter '+M.chapter+': '+M.title;
// menu
var side=$('side'),mb=$('menuBtn');
mb.addEventListener('click',function(){var o=side.classList.toggle('open');mb.setAttribute('aria-expanded',o?'true':'false');mb.textContent=o?'Close':'Menu'});
function closeMenu(){side.classList.remove('open');mb.setAttribute('aria-expanded','false');mb.textContent='Menu'}
// groups
var GROUP={home:'Chapter',outcomes:'Chapter',introduction:'Chapter',summary:'Chapter',terms:'Study','case-1':'Study','practice-2':'Study','case-3':'Study','practice-4':'Study',references:'Back matter',about:'Back matter'};
function grp(p){return GROUP[p.id]||'Chapter'}
function qScore(p){if(!p.qids)return null;var c=0;p.qids.forEach(function(id){var a=S.ans[id];if(a&&a.ok)c++});return c+'/'+p.qids.length}
function renderTOC(cur){var h='',g='';P.forEach(function(p){var gg=grp(p);if(gg!==g){if(g)h+='</ul>';h+='<h3>'+gg+'</h3><ul>';g=gg}
 var st=p.qids?qScore(p):(S.read[p.id]?'✓':'');
 h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':'')+'><span>'+esc(p.title)+'</span><span class="st"'+(st==='✓'?' aria-label="read"':'')+'>'+st+'</span></a></li>'});
 $('toc').innerHTML=h+'</ul>';meter()}
function meter(){var r=0;P.forEach(function(p){if(S.read[p.id])r++});var c=0,n=D.questions.length;D.questions.forEach(function(q){if(S.ans[q.id]&&S.ans[q.id].ok)c++});
 $('meter').textContent=r+' of '+P.length+' pages read · '+c+' of '+n+' questions correct';$('barFill').style.width=Math.round(100*r/P.length)+'%'}
function idx(id){for(var i=0;i<P.length;i++)if(P[i].id===id)return i;return -1}
function pager(i){var h='<nav class="pager" aria-label="Page navigation">';
 if(i>0)h+='<a class="prev" href="#'+P[i-1].id+'"><small>← Previous</small><b>'+esc(P[i-1].title)+'</b></a>';
 if(i<P.length-1)h+='<a class="next" href="#'+P[i+1].id+'"><small>Next →</small><b>'+esc(P[i+1].title)+'</b></a>';
 return h+'</nav>'}
// page renderers
function home(){var n=D.questions.length,sata=D.questions.filter(function(q){return q.multi}).length;
 var h='<section class="hero"><div class="eyebrow">Chapter '+M.chapter+' · Concept chapter</div><h2>'+esc(M.title)+'</h2><p class="by">'+esc(M.author)+' · '+esc(M.version)+'</p>'+
 '<p>Why do some people in Canada get sick earlier, more severely and with worse outcomes than others? This chapter explains how income, housing, racism and colonial history become biology, why Indigenous peoples carry a disproportionate share of preventable illness, and what culturally safe, equity-oriented nursing looks like at the bedside.</p>'+
 '<div class="actions"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#terms">Key terms</a><a class="btn" href="#case-1">Anchor case</a></div>'+
 '<p class="content-note"><strong>Content note:</strong> this chapter discusses residential schools, the deaths of children, racism and violence. Support is available 24 hours a day through the Hope for Wellness Help Line (1-855-242-3310) and the National Indian Residential School Crisis Line (1-866-925-4419).</p></section>';
 h+='<h3>In this chapter</h3><ul class="inchap">';P.forEach(function(p){if(p.id!=='home')h+='<li><a href="#'+p.id+'">'+esc(p.title)+'</a></li>'});
 h+='</ul><p>The chapter includes '+D.terms.length+' key terms as flashcards, two clinical cases and '+n+' practice questions ('+(n-sata)+' multiple choice and '+sata+' select-all-that-apply) with full rationales. Your progress is saved in this browser.</p>';return h}
function about(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function terms(){var mode=S.deckMode||'all',list=D.terms.filter(function(t){return mode==='all'||S.learn[t.t]});
 if(!list.length){list=D.terms;mode='all'}
 var i=Math.min(S.deckI||0,list.length-1),t=list[i],flip=!!S.deckFlip;
 var h='<h2>Key Terms</h2><p>Work through the deck: read the term, define it in your own words, then turn the card. Mark cards you are still learning to review them on their own.</p>'+
 '<div class="deck-ctl" role="group" aria-label="Which cards"><button class="btn sm" type="button" data-mode="all" aria-pressed="'+(mode==='all')+'">All ('+D.terms.length+')</button><button class="btn sm" type="button" data-mode="learn" aria-pressed="'+(mode==='learn')+'">Still learning ('+Object.keys(S.learn).filter(function(k){return S.learn[k]}).length+')</button></div>'+
 '<div class="card" aria-live="polite">'+(flip?'<div class="term" style="font-size:1.1rem;margin-bottom:.6rem">'+esc(t.t)+'</div><div class="def">'+esc(t.d)+'</div>':'<div class="term">'+esc(t.t)+'</div>')+'<div class="count">Card '+(i+1)+' of '+list.length+'</div></div>'+
 '<div class="deck-nav"><button class="btn" type="button" id="dPrev"'+(i===0?' disabled':'')+'>← Previous</button><button class="btn primary" type="button" id="dFlip">'+(flip?'Show term':'Show definition')+'</button><button class="btn" type="button" id="dLearn" aria-pressed="'+(!!S.learn[t.t])+'">Still learning</button><button class="btn" type="button" id="dNext"'+(i===list.length-1?' disabled':'')+'>Next →</button></div>'+
 '<details style="margin-top:1.5rem"><summary>Show all terms as a list</summary><dl class="glossary">'+D.terms.map(function(x){return '<dt>'+esc(x.t)+'</dt><dd>'+esc(x.d)+'</dd>'}).join('')+'</dl></details>';
 return h}
function bindTerms(){document.querySelectorAll('[data-mode]').forEach(function(b){b.onclick=function(){S.deckMode=b.getAttribute('data-mode');S.deckI=0;S.deckFlip=false;save();show('terms',true)}});
 var list=D.terms.filter(function(t){return (S.deckMode||'all')==='all'||S.learn[t.t]});if(!list.length)list=D.terms;var i=Math.min(S.deckI||0,list.length-1);
 $('dFlip').onclick=function(){S.deckFlip=!S.deckFlip;save();show('terms',true);$('dFlip').focus()};
 $('dPrev').onclick=function(){S.deckI=Math.max(0,i-1);S.deckFlip=false;save();show('terms',true);$('dPrev').focus()};
 $('dNext').onclick=function(){S.deckI=Math.min(list.length-1,i+1);S.deckFlip=false;save();show('terms',true);var n=$('dNext');(n.disabled?$('dPrev'):n).focus()};
 $('dLearn').onclick=function(){var k=list[i].t;if(S.learn[k])delete S.learn[k];else S.learn[k]=true;save();show('terms',true);$('dLearn').focus()}}
function qhtml(q){var a=S.ans[q.id],sel=a?a.sel:[],done=!!a;
 var h='<article class="qcard" id="card-'+q.id+'"><div class="qmeta"><span class="chip">Question '+q.n+'</span><span class="chip">'+q.tag+'</span><span class="chip">'+q.level+'</span><span class="chip">'+(q.multi?'Select all that apply':'Multiple choice')+'</span></div>'+
 '<fieldset><legend>'+q.stem+'</legend>';
 q.opts.forEach(function(o,j){var L=LET[j],chk=sel.indexOf(L)>=0,cls='';if(done){if(q.ans.indexOf(L)>=0)cls=' right';else if(chk)cls=' wrong'}
  h+='<label class="opt'+cls+'"><input type="'+(q.multi?'checkbox':'radio')+'" name="'+q.id+'" value="'+L+'"'+(chk?' checked':'')+(done?' disabled':'')+'><span class="lt">'+L.toUpperCase()+'.</span><span>'+o+'</span></label>'});
 h+='</fieldset><div class="qbtns">'+(done?'<button class="btn" type="button" data-retry="'+q.id+'">Try again</button>':'<button class="btn primary" type="button" data-check="'+q.id+'">Check answer</button>')+'</div><div aria-live="polite">';
 if(done)h+='<div class="fb '+(a.ok?'ok':'no')+'"><p class="verdict">'+(a.ok?'Correct.':'Not quite. Correct answer: '+q.ans.map(function(x){return x.toUpperCase()}).join(', ')+'.')+'</p>'+q.rat+'</div>';
 return h+'</div></article>'}
function qpage(p){var h='<h2>'+esc(p.title)+'</h2>';
 if(p.kind==='case')h+='<section class="case" aria-label="Case study">'+p['case']+'</section>';
 else h+='<p>These questions apply the sections named in the title. Choose your answer, then check it to read the rationale for every option.</p>';
 h+='<p class="qscore">Score: '+qScore(p)+' correct</p>';p.qids.forEach(function(id){h+=qhtml(QS[id])});return h}
function bindQ(p){document.querySelectorAll('[data-check]').forEach(function(b){b.onclick=function(){var id=b.getAttribute('data-check'),q=QS[id];
 var sel=[].slice.call(document.querySelectorAll('input[name="'+id+'"]:checked')).map(function(x){return x.value});
 if(!sel.length){b.textContent='Choose an answer first';return}
 var ok=sel.length===q.ans.length&&sel.every(function(x){return q.ans.indexOf(x)>=0});S.ans[id]={sel:sel,ok:ok};save();rerenderQ(p,id)}});
 document.querySelectorAll('[data-retry]').forEach(function(b){b.onclick=function(){var id=b.getAttribute('data-retry');delete S.ans[id];save();rerenderQ(p,id)}})}
function rerenderQ(p,id){var c=$('card-'+id);var t=document.createElement('div');t.innerHTML=qhtml(QS[id]);c.replaceWith(t.firstChild);
 document.querySelector('.qscore').textContent='Score: '+qScore(p)+' correct';bindQ(p);renderTOC(p.id);var nb=$('card-'+id).querySelector('.qbtns button');if(nb)nb.focus()}
var cur=null;
function show(id,keep,target){var i=idx(id);if(i<0){i=0;id=P[0].id}var p=P[i];cur=id;
 var h=p.kind==='home'?home():p.kind==='about'?about():p.kind==='terms'?terms():(p.kind==='case'||p.kind==='questions')?qpage(p):p.html;
 $('page').innerHTML=h+pager(i);
 if(p.kind==='terms')bindTerms();if(p.qids)bindQ(p);
 S.read[id]=true;save();renderTOC(id);document.title=p.title+' · Chapter '+M.chapter+' · '+M.book;
 if(QUERY)highlight($('page'),QUERY);
 if(!keep){if(target){var el=document.getElementById(target);if(el){el.scrollIntoView();if(el.tagName==='FIGURE'||/^H[2-4]$/.test(el.tagName)){el.setAttribute('tabindex','-1');el.focus({preventScroll:true})}return}}
  window.scrollTo(0,0);$('main').focus({preventScroll:true})}}
// hash routing: page ids, or element ids inside pages
var ELMAP={};P.forEach(function(p){var src=(p.html||'')+(p['case']||'');src.replace(/id="([^"]+)"/g,function(m,x){ELMAP[x]=p.id})});ELMAP['figure-credits']='references';
function route(){var h=decodeURIComponent((location.hash||'#home').slice(1))||'home';
 if(idx(h)>=0){show(h)}else if(ELMAP[h]){if(cur===ELMAP[h]){var el=document.getElementById(h);if(el)el.scrollIntoView()}else show(ELMAP[h],false,h)}else show('home');closeMenu()}
window.addEventListener('hashchange',route);
// search
var QUERY='';
var IDX=P.map(function(p){var t=p.kind==='terms'?D.terms.map(function(x){return x.t+' '+x.d}).join(' '):p.qids?strip(p['case']||'')+' '+p.qids.map(function(id){var q=QS[id];return strip(q.stem+' '+q.opts.join(' ')+' '+q.rat)}).join(' '):strip(p.html);return{id:p.id,title:p.title,text:t}});
function highlight(root,q){if(q.length<3)return;var re=new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi');var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode.closest('script,style,mark,.pager')?2:1}});var ns=[];while(w.nextNode())ns.push(w.currentNode);
 ns.forEach(function(n){if(!re.test(n.nodeValue))return;re.lastIndex=0;var f=document.createDocumentFragment(),s=n.nodeValue,last=0;s.replace(re,function(m,o){f.appendChild(document.createTextNode(s.slice(last,o)));var mk=document.createElement('mark');mk.textContent=m;f.appendChild(mk);last=o+m.length});f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n)})}
$('q').addEventListener('input',function(){var q=this.value.trim();QUERY=q;var ul=$('results');if(q.length<3){ul.innerHTML='';show(cur,true);return}
 var ql=q.toLowerCase(),out=[];IDX.forEach(function(x){var t=x.text,k=t.toLowerCase().indexOf(ql);if(k>=0||x.title.toLowerCase().indexOf(ql)>=0){var c=(t.toLowerCase().match(new RegExp(ql.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'g'))||[]).length;var sn=k>=0?t.slice(Math.max(0,k-40),k+60):'';out.push('<li><a href="#'+x.id+'">'+esc(x.title)+'<small>'+c+' match'+(c===1?'':'es')+(sn?' · …'+esc(sn)+'…':'')+'</small></a></li>')}});
 ul.innerHTML=out.length?out.join(''):'<li>No matches.</li>';show(cur,true)});
route();
})();
