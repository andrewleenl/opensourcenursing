
(function(){
"use strict";
var D=JSON.parse(document.getElementById('data').textContent);
var M=D.meta, P=D.pages, Q={}, LET="abcdefgh";
D.questions.forEach(function(q){Q[q.id]=q;});
var KEY=M.store, S={read:{},ans:{},fc:{},theme:"auto"};
function load(){try{var s=localStorage.getItem(KEY);if(s){var o=JSON.parse(s);for(var k in o)S[k]=o[k];}}catch(e){}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
load();
var $=function(id){return document.getElementById(id);};
var root=document.documentElement;
function applyTheme(){root.setAttribute('data-theme',S.theme||'auto');$('themeBtn').textContent='Theme: '+({auto:'Auto',light:'Light',dark:'Dark'})[S.theme||'auto'];}
$('themeBtn').addEventListener('click',function(){var o=['auto','light','dark'];S.theme=o[(o.indexOf(S.theme||'auto')+1)%3];applyTheme();save();});
applyTheme();
$('bookTitle').textContent=M.book;
$('chapTitle').textContent='Chapter '+M.chapter+': '+M.title;
document.title='Chapter '+M.chapter+': '+M.title+' | '+M.book;
var menu=$('menuBtn'),side=$('side');
menu.addEventListener('click',function(){var o=side.classList.toggle('open');menu.setAttribute('aria-expanded',o?'true':'false');});
var GROUPS=[["Chapter",function(p){return ["home","outcomes","introduction","summary","terms"].indexOf(p.id)>-1||/^s\d/.test(p.id);}],
["Study",function(p){return p.kind==="case"||p.kind==="questions";}],
["Back matter",function(p){return p.id==="references"||p.id==="about";}]];
function score(p){if(!p.qids)return null;var c=0;p.qids.forEach(function(id){var a=S.ans[id];if(a&&a.ok)c++;});return c+'/'+p.qids.length;}
function totals(){var r=0,c=0,n=D.questions.length;P.forEach(function(p){if(S.read[p.id])r++;});D.questions.forEach(function(q){var a=S.ans[q.id];if(a&&a.ok)c++;});
$('progText').textContent=r+' of '+P.length+' pages read · '+c+' of '+n+' questions correct';$('progBar').style.width=Math.round(100*(r/P.length))+'%';}
function buildToc(cur){var h='';GROUPS.forEach(function(g){var items=P.filter(g[1]);if(!items.length)return;h+='<h2>'+g[0]+'</h2><ol>';
items.forEach(function(p){var st=p.qids?score(p):(S.read[p.id]?'✓':'');var lab=p.qids?(st+' correct'):(S.read[p.id]?'read':'');
h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':'')+'><span>'+esc(p.title)+'</span><span class="st"'+(lab?' aria-label="'+lab+'"':'')+'>'+(st||'')+'</span></a></li>';});h+='</ol>';});
$('toc').innerHTML=h;totals();}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function strip(h){var d=document.createElement('div');d.innerHTML=h;return d.textContent||'';}
/* ---------- renderers ---------- */
function homeHtml(){var first=P.filter(function(p){return /^s\d/.test(p.id);});
var h='<div class="hero"><div class="kicker">Chapter '+esc(M.chapter)+'</div><h1>'+esc(M.title)+'</h1><p>'+esc(M.book)+'<br>'+esc(M.author)+' · '+esc(M.version)+'</p></div>';
h+='<p>This chapter explains how blood is made, used and replaced, what happens when each part of that cycle fails, and how nurses give blood components safely. Read the sections in order, then test yourself with the two unfolding cases and two practice sets. Your progress and answers are saved in this browser.</p>';
h+='<div class="cards"><a class="card" href="#outcomes"><strong>Learning Outcomes</strong>What you will be able to do</a><a class="card" href="#introduction"><strong>Normal Baseline</strong>Hematopoiesis, red cells and hemostasis</a>';
first.forEach(function(p){h+='<a class="card" href="#'+p.id+'"><strong>'+esc(p.title)+'</strong></a>';});
h+='<a class="card" href="#case-1"><strong>Anchor Case</strong>Four-stage unfolding case</a><a class="card" href="#terms"><strong>Key Terms</strong>Flashcard deck</a></div>';
h+='<h2>How to use this chapter</h2><ul><li>Callout boxes are colour-coded. <em>Going Deeper</em> boxes are required for RN students and optional for PN students.</li><li>The first time a medication is named on a page, its drug class follows in square brackets, for example furosemide [loop diuretic].</li><li>Laboratory values use Canadian SI units. Always interpret results against the reference range on the client\'s own report.</li><li>Questions tagged <strong>Core</strong> are for all students; questions tagged <strong>RN</strong> reflect RN-level complexity.</li></ul>';return h;}
function aboutHtml(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function termsHtml(){return '<h2>Key Terms</h2><p>Study the '+D.terms.length+' key terms as flashcards. Select a card (or press Enter or Space) to flip it. Mark each card <em>Got it</em> or <em>Still learning</em>, then switch decks to review only the terms you are still learning.</p>'+
'<div class="fc-controls" role="group" aria-label="Choose deck"><button class="btn secondary" type="button" id="deckAll" aria-pressed="true">All</button><button class="btn secondary" type="button" id="deckLearn" aria-pressed="false">Still learning</button><span id="fcCount" aria-live="polite"></span></div>'+
'<button class="flash" type="button" id="flash" aria-describedby="fcHint"></button><p class="sr-only" id="fcHint">Flips between the term and its definition.</p>'+
'<div class="fc-nav"><button class="btn secondary" type="button" id="fcPrev">← Previous</button><span><button class="btn secondary" type="button" id="fcLearn">Still learning</button> <button class="btn" type="button" id="fcGot">Got it</button></span><button class="btn secondary" type="button" id="fcNext">Next →</button></div>'+
'<details style="margin-top:1.5rem"><summary>Show all terms as a list</summary><dl class="glossary">'+D.terms.map(function(t){return '<dt>'+t.t+'</dt><dd>'+t.d+'</dd>';}).join('')+'</dl></details>';}
function initFlash(){var deck='all',i=0,flip=false;function list(){return D.terms.map(function(t,k){return k;}).filter(function(k){return deck==='all'||S.fc[k]!=='got';});}
function draw(){var L=list();if(!L.length){$('flash').innerHTML='<span class="term">All done!</span><span class="hint">Every term is marked Got it. Switch to All to review again.</span>';$('fcCount').textContent='0 cards';return;}
if(i>=L.length)i=0;var t=D.terms[L[i]];$('flash').innerHTML=flip?'<span class="def">'+t.d+'</span><span class="hint">'+t.t+' · select to flip back</span>':'<span class="term">'+t.t+'</span><span class="hint">Select to show definition</span>';
$('fcCount').textContent='Card '+(i+1)+' of '+L.length+(S.fc[L[i]]==='got'?' · marked Got it':S.fc[L[i]]==='learn'?' · marked Still learning':'');}
$('flash').onclick=function(){flip=!flip;draw();};
$('fcNext').onclick=function(){i++;flip=false;draw();};$('fcPrev').onclick=function(){var L=list();i=(i-1+L.length)%Math.max(L.length,1);flip=false;draw();};
$('fcGot').onclick=function(){var L=list();if(!L.length)return;S.fc[L[i]]='got';save();if(deck==='all')i++;flip=false;draw();};
$('fcLearn').onclick=function(){var L=list();if(!L.length)return;S.fc[L[i]]='learn';save();i++;flip=false;draw();};
$('deckAll').onclick=function(){deck='all';i=0;this.setAttribute('aria-pressed','true');$('deckLearn').setAttribute('aria-pressed','false');draw();};
$('deckLearn').onclick=function(){deck='learn';i=0;this.setAttribute('aria-pressed','true');$('deckAll').setAttribute('aria-pressed','false');draw();};draw();}
function qHtml(q){var type=q.multi?'checkbox':'radio';var h='<div class="qcard" id="card-'+q.id+'"><div class="qmeta"><span>Question '+q.n+'</span><span>'+q.tag+'</span><span>'+q.level+'</span><span>'+(q.multi?'Select all that apply':'Multiple choice')+'</span></div>';
h+='<p class="qstem" id="stem-'+q.id+'">'+q.stem+'</p><fieldset aria-describedby="stem-'+q.id+'"><legend>Question '+q.n+' options</legend>';
q.opts.forEach(function(o,k){var L=LET[k];h+='<label class="opt" id="opt-'+q.id+'-'+L+'"><input type="'+type+'" name="'+q.id+'" value="'+L+'"><span><span class="ltr">'+L.toUpperCase()+'.</span> '+o+'</span></label>';});
h+='</fieldset><div class="qactions"><button class="btn" type="button" data-check="'+q.id+'">Check answer</button><button class="btn secondary" type="button" data-reset="'+q.id+'">Try again</button></div><div class="fbw" id="fb-'+q.id+'" aria-live="polite"></div></div>';return h;}
function showFb(id,sel){var q=Q[id],ok=sel.length===q.ans.length&&sel.every(function(x){return q.ans.indexOf(x)>-1;});
q.opts.forEach(function(o,k){var L=LET[k],el=$('opt-'+id+'-'+L);el.classList.remove('correct','wrong');if(q.ans.indexOf(L)>-1)el.classList.add('correct');else if(sel.indexOf(L)>-1)el.classList.add('wrong');
var inp=el.querySelector('input');inp.checked=sel.indexOf(L)>-1;});
$('fb-'+id).innerHTML='<div class="feedback '+(ok?'ok':'no')+'"><p class="verdict">'+(ok?'Correct.':'Not quite. The correct answer is '+q.ans.map(function(a){return a.toUpperCase();}).join(', ')+'.')+'</p><p>'+q.rat+'</p></div>';return ok;}
function wireQs(){document.querySelectorAll('[data-check]').forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-check');var sel=[].slice.call(document.querySelectorAll('input[name="'+id+'"]:checked')).map(function(i){return i.value;});
if(!sel.length){$('fb-'+id).innerHTML='<div class="feedback no"><p>Select an answer first.</p></div>';return;}var ok=showFb(id,sel);S.ans[id]={sel:sel,ok:ok};save();buildToc(cur);});});
document.querySelectorAll('[data-reset]').forEach(function(b){b.addEventListener('click',function(){var id=b.getAttribute('data-reset');delete S.ans[id];save();
document.querySelectorAll('input[name="'+id+'"]').forEach(function(i){i.checked=false;i.closest('.opt').classList.remove('correct','wrong');});$('fb-'+id).innerHTML='';buildToc(cur);});});
Object.keys(S.ans).forEach(function(id){if($('card-'+id))showFb(id,S.ans[id].sel);});}
function questionsHtml(p){var h='<h2>'+esc(p.title)+'</h2>';var used={};
if(p.case){h+=p.case.replace(/<!--Q:([\w,]+)-->/g,function(m,ids){return ids.split(',').map(function(id){used[id]=1;return qHtml(Q[id]);}).join('');});}
p.qids.forEach(function(id){if(!used[id])h+=qHtml(Q[id]);});return h;}
/* ---------- router ---------- */
var cur=null;
function findPage(h){for(var i=0;i<P.length;i++)if(P[i].id===h)return [P[i],null];
for(var j=0;j<P.length;j++){if(P[j].html&&P[j].html.indexOf('id="'+h+'"')>-1)return [P[j],h];}return [P[0],null];}
function render(){var h=decodeURIComponent(location.hash.slice(1))||'home';var r=findPage(h),p=r[0];cur=p.id;var c='';
if(p.kind==='home')c=homeHtml();else if(p.kind==='about')c=aboutHtml();else if(p.kind==='terms')c=termsHtml();else if(p.kind==='case'||p.kind==='questions')c=questionsHtml(p);else c=p.html;
var idx=P.indexOf(p),prev=P[idx-1],next=P[idx+1];
c+='<nav class="pager" aria-label="Page navigation">'+(prev?'<a href="#'+prev.id+'">← '+esc(prev.title)+'</a>':'<span></span>')+(next?'<a href="#'+next.id+'">'+esc(next.title)+' →</a>':'<span></span>')+'</nav>';
var pg=$('page');pg.innerHTML=c;if(p.kind==='terms')initFlash();if(p.qids)wireQs();
S.read[p.id]=1;save();buildToc(p.id);highlight();
side.classList.remove('open');menu.setAttribute('aria-expanded','false');
if(r[1]){var el=document.getElementById(r[1]);if(el){el.scrollIntoView();}}else{window.scrollTo(0,0);$('main').focus({preventScroll:true});}}
window.addEventListener('hashchange',render);
/* ---------- search ---------- */
var IDX=P.map(function(p){var t='';if(p.kind==='case'||p.kind==='questions'){t=strip(p.case||'')+' '+p.qids.map(function(id){var q=Q[id];return strip(q.stem+' '+q.opts.join(' ')+' '+q.rat);}).join(' ');}
else if(p.kind==='terms'){t=D.terms.map(function(x){return strip(x.t+' '+x.d);}).join(' ');}else t=strip(p.html||'');return {p:p,t:t.replace(/\s+/g,' ')};});
var term='';
function reEsc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}
$('q').addEventListener('input',function(){term=this.value.trim();var out=$('results');if(term.length<2){out.innerHTML='';highlight();return;}
var re=new RegExp(reEsc(term),'gi'),h='',n=0;IDX.forEach(function(x){var m=x.t.match(re);if(!m)return;n++;var i=x.t.search(re),s=Math.max(0,i-40),snip=esc(x.t.slice(s,i+term.length+60));
h+='<li><a href="#'+x.p.id+'"><strong>'+esc(x.p.title)+' ('+m.length+')</strong>…'+snip.replace(new RegExp(reEsc(esc(term)),'gi'),function(z){return '<mark>'+z+'</mark>';})+'…</a></li>';});
out.innerHTML=h||'<li class="none">No matches</li>';highlight();});
function highlight(){var pg=$('page');pg.querySelectorAll('mark.hit').forEach(function(m){var t=document.createTextNode(m.textContent);m.parentNode.replaceChild(t,m);});pg.normalize();
if(term.length<2)return;var re=new RegExp(reEsc(term),'i');var w=document.createTreeWalker(pg,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode.closest('script,style,button,input,label.opt')?NodeFilter.FILTER_REJECT:(re.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_SKIP);}});
var nodes=[];while(w.nextNode())nodes.push(w.currentNode);nodes.forEach(function(n){var f=document.createDocumentFragment(),s=n.nodeValue,last=0;s.replace(new RegExp(reEsc(term),'gi'),function(m,o){f.appendChild(document.createTextNode(s.slice(last,o)));var k=document.createElement('mark');k.className='hit';k.textContent=m;f.appendChild(k);last=o+m.length;});f.appendChild(document.createTextNode(s.slice(last)));n.parentNode.replaceChild(f,n);});}
render();
})();
