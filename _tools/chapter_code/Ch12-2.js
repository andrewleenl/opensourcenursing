
(function(){
"use strict";
var D=JSON.parse(document.getElementById('data').textContent);
var M=D.meta, P=D.pages, QS={}, TERMS=D.terms;
D.questions.forEach(function(q){QS[q.id]=q;});
var KEY=M.store;
function load(){try{var s=localStorage.getItem(KEY);return s?JSON.parse(s):null;}catch(e){return null;}}
var S=load()||{read:{},ans:{},learn:{},theme:'auto'};
S.read=S.read||{};S.ans=S.ans||{};S.learn=S.learn||{};
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
var $=function(id){return document.getElementById(id);};
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
var GROUPS=[['Chapter',['home','outcomes','introduction','s12-1','s12-2','s12-3','s12-4','s12-5','s12-6','s12-7','summary']],['Study',['terms','case-1','practice-2','case-3','practice-4']],['Back matter',['references','about']]];
var byId={};P.forEach(function(p,i){p.i=i;byId[p.id]=p;});
var chapLabel='Chapter '+M.chapter+': '+M.title;
$('hdr-book').textContent=M.book;$('side-book').textContent=M.book;$('side-chap').textContent=chapLabel;
document.title=chapLabel+' | '+M.book;
/* theme */
function applyTheme(){var r=document.documentElement;if(S.theme==='auto'){r.removeAttribute('data-theme');}else{r.setAttribute('data-theme',S.theme);}
 $('theme-btn').textContent='Theme: '+S.theme.charAt(0).toUpperCase()+S.theme.slice(1);}
$('theme-btn').addEventListener('click',function(){S.theme=S.theme==='auto'?'light':S.theme==='light'?'dark':'auto';save();applyTheme();});
applyTheme();
/* menu */
var side=$('side'),mb=$('menu-btn');
mb.addEventListener('click',function(){var o=side.classList.toggle('open');mb.setAttribute('aria-expanded',o?'true':'false');});
function closeMenu(){side.classList.remove('open');mb.setAttribute('aria-expanded','false');}
/* scoring */
function qResult(id){var a=S.ans[id];return a?a.correct:null;}
function pageScore(p){if(!p.qids||!p.qids.length)return null;var c=0,d=0;p.qids.forEach(function(id){var r=qResult(id);if(r!==null&&r!==undefined){d++;if(r)c++;}});return {c:c,d:d,n:p.qids.length};}
function progress(){var tot=P.length,r=P.filter(function(p){return S.read[p.id];}).length;var nq=D.questions.length,cq=D.questions.filter(function(q){return qResult(q.id)===true;}).length;
 $('progress').textContent=r+' of '+tot+' pages read · '+cq+' of '+nq+' questions correct';$('meter').style.width=Math.round(100*r/tot)+'%';}
function toc(cur){var h='';GROUPS.forEach(function(g){h+='<h2>'+g[0]+'</h2><ul>';g[1].forEach(function(id){var p=byId[id];if(!p)return;var sc=pageScore(p);var right=sc?'<span class="tick">'+sc.c+'/'+sc.n+'</span>':(S.read[id]?'<span class="tick" aria-label="read">✓</span>':'');
 h+='<li><a href="#'+id+'"'+(id===cur?' aria-current="page"':'')+'><span>'+esc(p.title)+'</span>'+right+'</a></li>';});h+='</ul>';});$('toc').innerHTML=h;}
/* question rendering */
var L='abcdefgh';
function qHTML(id,showN){var q=QS[id];if(!q)return '';var type=q.multi?'checkbox':'radio';var h='<div class="q" id="'+id+'" data-q="'+id+'"><div class="q-meta"><span class="chip">Question '+q.n+'</span><span class="chip">'+(q.tag==='RN'?'RN':'Core')+'</span><span class="chip">'+q.level+'</span><span class="chip">'+(q.multi?'Select all that apply':'Multiple choice')+'</span></div><fieldset><legend>'+q.stem+'</legend>';
 q.opts.forEach(function(o,i){var v=L[i];h+='<label class="opt" data-v="'+v+'"><input type="'+type+'" name="'+id+'" value="'+v+'"><span class="let">'+v.toUpperCase()+'.</span><span>'+o+'</span></label>';});
 h+='</fieldset><div class="q-actions"><button type="button" class="btn primary check">Check answer</button><button type="button" class="btn reset">Try again</button></div><div class="fb" hidden aria-live="polite"></div></div>';return h;}
function setEq(a,b){if(a.length!==b.length)return false;a=a.slice().sort();b=b.slice().sort();return a.every(function(x,i){return x===b[i];});}
function showFb(el,q,sel){var ok=setEq(sel,q.ans);el.querySelectorAll('.opt').forEach(function(o){var v=o.getAttribute('data-v');o.classList.remove('correct','wrong');if(q.ans.indexOf(v)>=0)o.classList.add('correct');else if(sel.indexOf(v)>=0)o.classList.add('wrong');});
 var fb=el.querySelector('.fb');fb.hidden=false;fb.className='fb '+(ok?'ok':'no');fb.innerHTML='<p class="verdict">'+(ok?'Correct.':'Not quite. The correct answer is '+q.ans.map(function(x){return x.toUpperCase();}).join(', ')+'.')+'</p><div>'+q.rat+'</div>';}
function wireQs(root,onChange){root.querySelectorAll('.q').forEach(function(el){var id=el.getAttribute('data-q'),q=QS[id];var prev=S.ans[id];
 if(prev){prev.sel.forEach(function(v){var i=el.querySelector('input[value="'+v+'"]');if(i)i.checked=true;});showFb(el,q,prev.sel);}
 el.querySelector('.check').addEventListener('click',function(){var sel=[].map.call(el.querySelectorAll('input:checked'),function(i){return i.value;});var fb=el.querySelector('.fb');
  if(!sel.length){fb.hidden=false;fb.className='fb';fb.innerHTML='<p class="verdict">Choose an answer first.</p>';return;}
  S.ans[id]={sel:sel,correct:setEq(sel,q.ans)};save();showFb(el,q,sel);progress();toc(cur);if(onChange)onChange();});
 el.querySelector('.reset').addEventListener('click',function(){delete S.ans[id];save();el.querySelectorAll('input').forEach(function(i){i.checked=false;});el.querySelectorAll('.opt').forEach(function(o){o.classList.remove('correct','wrong');});var fb=el.querySelector('.fb');fb.hidden=true;progress();toc(cur);if(onChange)onChange();});});}
function scoreLine(p){var s=pageScore(p);return '<p class="score" id="score">Score: '+s.c+' of '+s.n+' correct ('+s.d+' answered)</p>';}
/* page renderers */
var cur=null;
function renderHome(){var list=P.filter(function(p){return p.id!=='home';}).map(function(p){return '<li><a href="#'+p.id+'">'+esc(p.title)+'</a></li>';}).join('');
 return '<section class="hero"><p class="eyebrow">'+esc(M.book)+'</p><h1>Chapter '+esc(M.chapter)+': '+esc(M.title)+'</h1><p class="byline">'+esc(M.author)+' · '+esc(M.org)+' · '+esc(M.version)+'</p><p>'+esc(D.home.blurb)+'</p><div class="actions"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#terms">Key terms</a><a class="btn" href="#case-1">Go to Case 1</a></div></section><h2>In this chapter</h2><ul class="in-chapter">'+list+'</ul><p class="small">'+D.questions.length+' practice questions with full rationales · '+TERMS.length+' key terms · Licensed '+esc(M.licence)+'</p>';}
function renderAbout(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function renderQuestions(p){var h='<h1>'+esc(p.title)+'</h1><p>Answer each question, then select <strong>Check answer</strong> to see the rationale. Your answers are saved in this browser.</p>'+scoreLine(p);p.qids.forEach(function(id){h+=qHTML(id);});return h;}
function renderCase(p){var parts=p.case.split(/<!--Q:([^>]*)-->/);var h='<h1>'+esc(p.title)+'</h1>'+scoreLine(p);var stages=[];
 for(var i=0;i<parts.length;i+=2){var seg=parts[i]||'',qs=parts[i+1]?parts[i+1].split(','):[];stages.push({html:seg,qs:qs});}
 stages.forEach(function(s,k){var block=s.html+s.qs.map(function(id){return qHTML(id.trim());}).join('');if(!block.trim())return;
  if(k===0){h+='<div class="stage-wrap" data-k="0">'+block+'</div>';}
  else{var m=s.html.match(/<h2>([^<]*)<\/h2>/);var label=m?m[1]:'next part';h+='<div class="stage-gate" data-k="'+k+'"><button type="button" class="btn reveal" data-k="'+k+'">Continue to '+esc(label)+' →</button></div><div class="stage-wrap" data-k="'+k+'" hidden>'+block+'</div>';}});
 return h;}
function renderTerms(){return '<h1>Key Terms</h1><p>Flip through the cards, mark the ones you are still learning, and come back to them later.</p><div class="deck-ctrl" role="group" aria-label="Choose cards"><button type="button" class="btn small" id="f-all" aria-pressed="true">All</button><button type="button" class="btn small" id="f-learn" aria-pressed="false">Still learning</button><button type="button" class="btn small" id="f-list">Show all terms as a list</button></div><div id="deck"></div>';}
function deck(){var mode='all',i=0,showDef=false;var el=$('deck');
 function cards(){return TERMS.filter(function(t){return mode==='all'||S.learn[t.t];});}
 function draw(){var c=cards();if(!c.length){el.innerHTML='<div class="card"><p>No cards marked "still learning" yet.</p></div>';return;}if(i>=c.length)i=0;if(i<0)i=c.length-1;var t=c[i];
  el.innerHTML='<div class="card" aria-live="polite">'+(showDef?'<p class="term">'+esc(t.t)+'</p><p class="def">'+esc(t.d)+'</p>':'<p class="term">'+esc(t.t)+'</p><p class="small">Think of the definition, then flip the card.</p>')+'<p class="count">Card '+(i+1)+' of '+c.length+(S.learn[t.t]?' · still learning':'')+'</p></div><div class="deck-ctrl"><button type="button" class="btn small" id="d-prev">← Previous</button><button type="button" class="btn small primary" id="d-flip">'+(showDef?'Show term only':'Flip card')+'</button><button type="button" class="btn small" id="d-mark">'+(S.learn[t.t]?'Got it':'Still learning')+'</button><button type="button" class="btn small" id="d-next">Next →</button></div>';
  $('d-prev').onclick=function(){i--;showDef=false;draw();};$('d-next').onclick=function(){i++;showDef=false;draw();};$('d-flip').onclick=function(){showDef=!showDef;draw();};
  $('d-mark').onclick=function(){if(S.learn[t.t])delete S.learn[t.t];else S.learn[t.t]=1;save();draw();};}
 $('f-all').onclick=function(){mode='all';i=0;$('f-all').setAttribute('aria-pressed','true');$('f-learn').setAttribute('aria-pressed','false');draw();};
 $('f-learn').onclick=function(){mode='learn';i=0;$('f-learn').setAttribute('aria-pressed','true');$('f-all').setAttribute('aria-pressed','false');draw();};
 $('f-list').onclick=function(){el.innerHTML='<dl class="term-list">'+TERMS.map(function(t){return '<dt>'+esc(t.t)+'</dt><dd>'+esc(t.d)+'</dd>';}).join('')+'</dl>';};
 draw();}
function pager(p){var prev=P[p.i-1],next=P[p.i+1];var h='<nav class="pager" aria-label="Page navigation">';
 if(prev)h+='<a class="prev" href="#'+prev.id+'"><small>← Previous</small><b>'+esc(prev.title)+'</b></a>';else h+='<span></span>';
 if(next)h+='<a class="next" href="#'+next.id+'"><small>Next →</small><b>'+esc(next.title)+'</b></a>';
 return h+'</nav>';}
function findPageFor(id){if(byId[id])return {page:id,target:null};for(var k=0;k<P.length;k++){var p=P[k];var hay=(p.html||'')+(p.case||'');if(hay.indexOf('id="'+id+'"')>=0)return {page:p.id,target:id};}
 for(var j=0;j<P.length;j++){if(P[j].qids&&P[j].qids.indexOf(id)>=0)return {page:P[j].id,target:id};}return null;}
var pendingMark=null;
function route(){var h=decodeURIComponent((location.hash||'#home').slice(1))||'home';var f=findPageFor(h)||{page:'home',target:null};render(f.page,f.target);}
function render(id,target){var p=byId[id];cur=id;var el=$('page');var h;
 if(p.kind==='home')h=renderHome();else if(p.kind==='about')h=renderAbout();else if(p.kind==='questions')h=renderQuestions(p);else if(p.kind==='case')h=renderCase(p);else if(p.kind==='terms')h=renderTerms();else h=p.html;
 el.innerHTML=h+pager(p);
 if(p.kind==='questions'||p.kind==='case'){var upd=function(){var s=$('score');if(s)s.outerHTML=scoreLine(p);};wireQs(el,upd);}
 if(p.kind==='case'){el.querySelectorAll('.reveal').forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-k');var w=el.querySelector('.stage-wrap[data-k="'+k+'"]');w.hidden=false;b.parentNode.remove();var hh=w.querySelector('h2');if(hh){hh.setAttribute('tabindex','-1');hh.focus();}});});
  /* auto-open stages that already have answers */
  el.querySelectorAll('.stage-wrap[hidden]').forEach(function(w){if(w.querySelector('.fb:not([hidden])')){w.hidden=false;var g=el.querySelector('.stage-gate[data-k="'+w.getAttribute('data-k')+'"]');if(g)g.remove();}});}
 if(p.kind==='terms')deck();
 S.read[id]=1;save();progress();toc(id);closeMenu();
 if(pendingMark){highlight(el,pendingMark);pendingMark=null;}
 if(target){var t=document.getElementById(target);if(t){var w=t.closest('.stage-wrap[hidden]');if(w){w.hidden=false;}t.scrollIntoView();return;}}
 window.scrollTo(0,0);$('main').focus({preventScroll:true});}
window.addEventListener('hashchange',route);
/* search */
var IDX=P.map(function(p){var src=p.kind==='home'?'':p.kind==='terms'?TERMS.map(function(t){return t.t+' '+t.d;}).join(' '):p.kind==='questions'||p.kind==='case'?(p.case||'')+' '+p.qids.map(function(id){var q=QS[id];return q.stem+' '+q.opts.join(' ')+' '+q.rat;}).join(' '):p.html||'';
 var tmp=document.createElement('div');tmp.innerHTML=src.replace(/<img[^>]*>/g,'');return {id:p.id,title:p.title,text:(tmp.textContent||'').replace(/\s+/g,' ')};});
function highlight(root,term){if(!term||term.length<2)return;var re=new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi');var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),nodes=[],n;while((n=w.nextNode())){if(n.parentNode.closest('script,style,mark,button'))continue;if(re.test(n.nodeValue))nodes.push(n);re.lastIndex=0;}
 var first=null;nodes.forEach(function(node){var frag=document.createDocumentFragment(),s=node.nodeValue,last=0;s.replace(re,function(m,off){frag.appendChild(document.createTextNode(s.slice(last,off)));var mk=document.createElement('mark');mk.textContent=m;frag.appendChild(mk);if(!first)first=mk;last=off+m.length;});frag.appendChild(document.createTextNode(s.slice(last)));node.parentNode.replaceChild(frag,node);});
 if(first){var w2=first.closest('.stage-wrap[hidden]');if(w2)w2.hidden=false;setTimeout(function(){first.scrollIntoView({block:'center'});},30);}}
var qi=$('q'),res=$('results');
qi.addEventListener('input',function(){var t=qi.value.trim();if(t.length<2){res.innerHTML='';return;}var tl=t.toLowerCase();var out=[];
 IDX.forEach(function(x){var pos=x.text.toLowerCase().indexOf(tl);if(pos<0&&x.title.toLowerCase().indexOf(tl)<0)return;var cnt=x.text.toLowerCase().split(tl).length-1;var snip=pos>=0?x.text.slice(Math.max(0,pos-40),pos+60):'';out.push({id:x.id,title:x.title,cnt:cnt,snip:snip});});
 res.innerHTML=out.length?out.map(function(o){return '<li><button type="button" data-id="'+o.id+'">'+esc(o.title)+' ('+o.cnt+')<small>…'+esc(o.snip)+'…</small></button></li>';}).join(''):'<li class="small">No matches.</li>';
 res.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){pendingMark=t;var id=b.getAttribute('data-id');if(location.hash==='#'+id){render(id,null);}else{location.hash=id;}});});});
route();
})();
