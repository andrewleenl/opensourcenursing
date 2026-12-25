
(function(){
const D = JSON.parse(document.getElementById('data').textContent);
const M = D.meta, PAGES = D.pages, QS = {}; D.questions.forEach(q=>QS[q.id]=q);
const $ = s=>document.querySelector(s);
const esc = s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let S = {read:{}, ans:{}, learn:{}, theme:'auto'};
try{ const raw = localStorage.getItem(M.store); if(raw){ S = Object.assign(S, JSON.parse(raw)); } }catch(e){}
function save(){ try{ localStorage.setItem(M.store, JSON.stringify(S)); }catch(e){} }

/* theme */
function applyTheme(){ const h=document.documentElement; if(S.theme==='auto') h.removeAttribute('data-theme'); else h.setAttribute('data-theme',S.theme);
  const b=$('#theme'); b.textContent='Theme: '+S.theme[0].toUpperCase()+S.theme.slice(1); b.setAttribute('aria-label','Colour theme: '+S.theme+'. Activate to change.'); }
$('#theme').addEventListener('click',()=>{ S.theme = {auto:'light',light:'dark',dark:'auto'}[S.theme]||'auto'; applyTheme(); save(); });
applyTheme();

/* menu */
const side=$('#side'), mb=$('#menu');
mb.addEventListener('click',()=>{ const o=side.classList.toggle('open'); mb.setAttribute('aria-expanded',o); if(o) side.querySelector('a,input,button').focus(); });
document.addEventListener('keydown',e=>{ if(e.key==='Escape' && side.classList.contains('open')){ side.classList.remove('open'); mb.setAttribute('aria-expanded','false'); mb.focus(); }});

/* groups */
const GROUP = p => (['summary','terms','case-1','practice-2','case-3','practice-4'].includes(p.id) ? 'Study' : (['references','about'].includes(p.id) ? 'Back matter' : 'Chapter'));
const qPages = PAGES.filter(p=>p.qids);
const readable = PAGES.filter(p=>p.id!=='home');
function qScore(p){ let c=0; p.qids.forEach(id=>{ if(S.ans[id] && S.ans[id].ok) c++; }); return c; }

function buildToc(cur){
  const groups = {}; PAGES.forEach(p=>{ (groups[GROUP(p)]=groups[GROUP(p)]||[]).push(p); });
  let h=''; ['Chapter','Study','Back matter'].forEach(g=>{ if(!groups[g]) return; h+='<h2>'+g+'</h2><ul>';
    groups[g].forEach(p=>{ let st=''; if(p.qids) st=qScore(p)+'/'+p.qids.length; else if(S.read[p.id]) st='✓';
      h+='<li><a href="#'+p.id+'"'+(p.id===cur?' aria-current="page"':'')+'><span>'+esc(p.title)+'</span>'+(st?'<span class="st" aria-label="'+(p.qids?st.replace('/',' of ')+' correct':'read')+'">'+st+'</span>':'')+'</a></li>'; });
    h+='</ul>'; });
  $('#toc').innerHTML=h;
  const nr = readable.filter(p=>S.read[p.id]).length, nq = D.questions.length, nc = D.questions.filter(q=>S.ans[q.id]&&S.ans[q.id].ok).length;
  $('#meter').innerHTML = '<div>'+nr+' of '+readable.length+' pages read · '+nc+' of '+nq+' questions correct</div><div class="bar" role="progressbar" aria-label="Pages read" aria-valuemin="0" aria-valuemax="'+readable.length+'" aria-valuenow="'+nr+'"><span style="width:'+(100*nr/readable.length)+'%"></span></div><div class="bar" role="progressbar" aria-label="Questions correct" aria-valuemin="0" aria-valuemax="'+nq+'" aria-valuenow="'+nc+'"><span style="width:'+(100*nc/nq)+'%"></span></div>';
}

/* questions */
function qHTML(q){
  const L='abcdef', st=S.ans[q.id], type=q.multi?'checkbox':'radio';
  let h='<div class="qcard" id="card-'+q.id+'"><p class="qmeta">Question '+q.n+'<span class="tag">'+esc(q.tag)+'</span><span class="tag">'+esc(q.level)+'</span>'+(q.multi?'<span class="tag">Select all</span>':'')+'</p>';
  h+='<fieldset><legend>'+q.stem+'</legend>';
  q.opts.forEach((o,i)=>{ const id=q.id+'-'+L[i]; h+='<label class="opt" for="'+id+'"><input type="'+type+'" name="'+q.id+'" id="'+id+'" value="'+L[i]+'"><span class="lt">'+L[i].toUpperCase()+'.</span><span class="ot">'+o+'</span><span class="mk" aria-hidden="true"></span></label>'; });
  h+='</fieldset><div class="qbtns"><button class="btn chk" data-q="'+q.id+'">Check answer</button><button class="btn sec rst" data-q="'+q.id+'">Try again</button></div><div class="fb" id="fb-'+q.id+'" aria-live="polite" hidden></div></div>';
  return h;
}
function showFeedback(q, sel){
  const card=document.getElementById('card-'+q.id), L='abcdef', ok = sel.length===q.ans.length && sel.every(a=>q.ans.includes(a));
  card.querySelectorAll('.opt').forEach((lab,i)=>{ const l=L[i], inp=lab.querySelector('input'); inp.checked = sel.includes(l); inp.disabled=true; lab.classList.remove('correct','wrong'); const mk=lab.querySelector('.mk'); mk.textContent='';
    if(q.ans.includes(l)){ lab.classList.add('correct'); mk.textContent='✓ Correct answer'; } else if(sel.includes(l)){ lab.classList.add('wrong'); mk.textContent='✗ Not correct'; } });
  const fb=document.getElementById('fb-'+q.id); fb.hidden=false; fb.className='fb '+(ok?'ok':'no');
  fb.innerHTML='<p class="verdict">'+(ok?'Correct.':'Not quite. The correct answer'+(q.ans.length>1?'s are ':' is ')+q.ans.map(a=>a.toUpperCase()).join(', ')+'.')+'</p><div>'+q.rat+'</div>';
  card.querySelector('.chk').disabled=true;
}
function wireQuestions(root){
  root.querySelectorAll('.chk').forEach(b=>b.addEventListener('click',()=>{ const q=QS[b.dataset.q]; const sel=[...root.querySelectorAll('input[name="'+q.id+'"]:checked')].map(i=>i.value);
    if(!sel.length){ const fb=document.getElementById('fb-'+q.id); fb.hidden=false; fb.className='fb'; fb.textContent='Select an answer first.'; return; }
    const ok = sel.length===q.ans.length && sel.every(a=>q.ans.includes(a)); S.ans[q.id]={sel:sel,ok:ok}; save(); showFeedback(q,sel); buildToc(cur); }));
  root.querySelectorAll('.rst').forEach(b=>b.addEventListener('click',()=>{ const q=QS[b.dataset.q]; delete S.ans[q.id]; save(); const card=document.getElementById('card-'+q.id); card.outerHTML=qHTML(q); wireQuestions(document.getElementById('main')); buildToc(cur); document.getElementById(q.id+'-a').focus(); }));
  Object.keys(S.ans).forEach(id=>{ if(QS[id] && document.getElementById('card-'+id) && !document.getElementById('card-'+id).querySelector('.chk').disabled) showFeedback(QS[id], S.ans[id].sel); });
}

/* flashcards */
function termsHTML(){
  return '<div class="fc-wrap"><p>Flip each card to check your understanding. Mark terms you are still learning to review them later.</p>'+
   '<div class="fc-filter" role="group" aria-label="Card filter"><button class="btn sec" id="fAll" aria-pressed="true">All</button><button class="btn sec" id="fLearn" aria-pressed="false">Still learning</button></div>'+
   '<button class="card" id="card" aria-live="polite"></button><p class="fc-count" id="fcCount"></p>'+
   '<div class="qbtns"><button class="btn sec" id="prev">Previous</button><button class="btn" id="flip">Flip</button><button class="btn sec" id="next">Next</button><button class="btn sec" id="mark"></button></div></div>'+
   '<h2>Glossary</h2><dl class="gloss">'+D.terms.map(t=>'<dt>'+esc(t.t)+'</dt><dd>'+esc(t.d)+'</dd>').join('')+'</dl>';
}
function wireTerms(){
  let mode='all', i=0, back=false;
  const list=()=> mode==='all'? D.terms : D.terms.filter(t=>S.learn[t.t]);
  function draw(){ const L=list(); const c=$('#card');
    if(!L.length){ c.innerHTML='No cards marked "Still learning" yet.'; $('#fcCount').textContent=''; $('#mark').hidden=true; return; }
    $('#mark').hidden=false; i=(i+L.length)%L.length; const t=L[i];
    c.innerHTML= back ? '<span>'+esc(t.d)+'</span>' : '<span class="ft">'+esc(t.t)+'</span>';
    c.setAttribute('aria-label',(back?'Definition of '+t.t+': '+t.d:'Term: '+t.t)+'. Activate to flip.');
    $('#fcCount').textContent='Card '+(i+1)+' of '+L.length+(S.learn[t.t]?' · marked still learning':'');
    $('#mark').textContent = S.learn[t.t] ? 'Got it' : 'Still learning'; }
  $('#card').addEventListener('click',()=>{back=!back;draw();}); $('#flip').addEventListener('click',()=>{back=!back;draw();});
  $('#next').addEventListener('click',()=>{i++;back=false;draw();}); $('#prev').addEventListener('click',()=>{i--;back=false;draw();});
  $('#mark').addEventListener('click',()=>{ const t=list()[i]; if(!t) return; if(S.learn[t.t]) delete S.learn[t.t]; else S.learn[t.t]=1; save(); if(mode==='learn' && !S.learn[t.t]) i=Math.max(0,i); draw(); });
  $('#fAll').addEventListener('click',()=>{mode='all';i=0;back=false;$('#fAll').setAttribute('aria-pressed','true');$('#fLearn').setAttribute('aria-pressed','false');draw();});
  $('#fLearn').addEventListener('click',()=>{mode='learn';i=0;back=false;$('#fLearn').setAttribute('aria-pressed','true');$('#fAll').setAttribute('aria-pressed','false');draw();});
  draw();
}

/* home & about */
function homeHTML(){
  const secs = PAGES.filter(p=>p.id!=='home');
  return '<div class="home-hero"><p>'+esc(M.book)+'</p><h1>Chapter '+esc(M.chapter)+': '+esc(M.title)+'</h1><p>'+esc(M.author)+'</p><p>'+esc(M.version)+' · '+esc(M.licence)+'</p></div>'+
  '<div class="content"><h2>About this chapter</h2><p>This chapter explains how the kidneys keep the internal environment stable, and what happens when they fail suddenly (acute kidney injury) or gradually (chronic kidney disease). It follows each condition from cause and mechanism through assessment, diagnostics, collaborative management and nursing care, using Canadian guidelines, statistics and SI units throughout.</p>'+
  '<h2>How to use this chapter</h2><ul><li>Work through the sections in order. Your progress is saved in this browser.</li><li>Callout boxes add depth: <em>Going Deeper</em> boxes are required for RN students and optional for PN students.</li><li>The first time a medication is named on a page, its drug class follows in square brackets, for example furosemide [loop diuretic].</li><li>Test yourself with the two unfolding cases and the practice questions. Questions tagged <em>Core</em> are for all students; questions tagged <em>RN</em> reflect more complex, less predictable client situations.</li><li>Use the search box to find any term across the chapter.</li></ul>'+
  '<h2>Contents</h2><div class="grid">'+secs.map(p=>'<a href="#'+p.id+'"><strong>'+esc(p.title)+'</strong></a>').join('')+'</div></div>';
}
function aboutHTML(){ return '<div class="content">'+D.pages.filter(function(p){return p.kind==="about";})[0].html+'</div>'; }

/* render */
let cur='home', hl='';
function render(){
  const id=(location.hash||'#home').slice(1); let p=PAGES.find(x=>x.id===id);
  let anchor=null; if(!p){ const el=null; p=PAGES.find(x=>x.html && x.html.includes('id="'+id+'"')); if(p) anchor=id; else p=PAGES[0]; }
  cur=p.id; const idx=PAGES.indexOf(p); let body='';
  if(p.kind==='home') body=homeHTML();
  else if(p.kind==='about') body=aboutHTML();
  else if(p.kind==='terms') body=termsHTML();
  else if(p.kind==='text') body='<div class="content">'+p.html+'</div>';
  else {
    let used=new Set(), c='';
    if(p.case){ const tmp=document.createElement('div'); tmp.innerHTML=p.case; let out='';
      [...tmp.childNodes].forEach(n=>{ if(n.nodeType===1 && n.matches('section.stage')){ const ids=(n.dataset.qids||'').split(',').filter(Boolean); out+=n.outerHTML+ids.map(i=>{used.add(i);return qHTML(QS[i]);}).join(''); } else out+=(n.outerHTML||n.textContent||''); });
      c='<div class="case-wrap content">'+out+'</div>'; }
    const rest=p.qids.filter(i=>!used.has(i)).map(i=>qHTML(QS[i])).join('');
    body=(p.kind==='questions'?'<p class="content">Answer each question, then select <em>Check answer</em> to see the rationale.</p>':'')+c+rest;
  }
  const prev=PAGES[idx-1], next=PAGES[idx+1];
  const kicker = p.kind==='home' ? 'Chapter '+M.chapter : 'Chapter '+M.chapter+' · '+M.title;
  $('#main').innerHTML = (p.kind==='home'?'':'<header class="pg-head"><p class="kicker">'+esc(kicker)+'</p><h1 id="pgtitle" tabindex="-1">'+esc(p.title)+'</h1></header>')+body+
    '<nav class="pager" aria-label="Page navigation">'+(prev?'<a href="#'+prev.id+'" rel="prev"><small>Previous</small>'+esc(prev.title)+'</a>':'<span></span>')+(next?'<a href="#'+next.id+'" rel="next"><small>Next</small>'+esc(next.title)+'</a>':'<span></span>')+'</nav>';
  document.title = p.title+' · Chapter '+M.chapter+' · '+M.book;
  if(p.qids) wireQuestions($('#main')); if(p.kind==='terms') wireTerms();
  if(p.id!=='home'){ S.read[p.id]=1; save(); }
  buildToc(cur);
  if(hl){ highlight($('#main'), hl); const m=$('#main mark'); if(m) m.scrollIntoView({block:'center'}); hl=''; }
  else if(anchor){ const a=document.getElementById(anchor); if(a) a.scrollIntoView(); }
  else { window.scrollTo(0,0); const t=$('#pgtitle'); if(t) t.focus({preventScroll:true}); }
  side.classList.remove('open'); mb.setAttribute('aria-expanded','false');
}
window.addEventListener('hashchange',render);

/* search */
const plain = h=>{ const d=document.createElement('template'); d.innerHTML=String(h).replace(/<img[^>]*>/g,''); return (d.content.textContent||'').replace(/\s+/g,' '); };
const INDEX = PAGES.map(p=>{ let t=p.title+' '+plain(p.html||'')+' '+plain(p.case||''); if(p.qids) t+=' '+p.qids.map(i=>plain(QS[i].stem+' '+QS[i].opts.join(' ')+' '+QS[i].rat)).join(' '); if(p.kind==='terms') t+=' '+D.terms.map(x=>x.t+' '+x.d).join(' '); return {p:p,t:t}; });
function highlight(root, term){ if(!term) return; const re=new RegExp(term.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi'); const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentNode.closest('script,style,mark,button')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT}); const nodes=[]; while(w.nextNode()) nodes.push(w.currentNode);
  const re1=new RegExp(re.source,'i'); nodes.forEach(n=>{ if(!re1.test(n.nodeValue)) return; re.lastIndex=0; const f=document.createDocumentFragment(); let last=0; n.nodeValue.replace(re,(m,o)=>{ f.appendChild(document.createTextNode(n.nodeValue.slice(last,o))); const mk=document.createElement('mark'); mk.textContent=m; f.appendChild(mk); last=o+m.length; }); f.appendChild(document.createTextNode(n.nodeValue.slice(last))); n.parentNode.replaceChild(f,n); }); }
let qt; $('#q').addEventListener('input',e=>{ clearTimeout(qt); qt=setTimeout(()=>{ const v=e.target.value.trim(), R=$('#results'); if(v.length<2){ R.innerHTML=''; $('#rstat').textContent=''; return; }
  const lv=v.toLowerCase(); const hits=INDEX.filter(x=>x.t.toLowerCase().includes(lv));
  R.innerHTML=hits.map(x=>{ const i=x.t.toLowerCase().indexOf(lv), s=Math.max(0,i-50); const snip=esc(x.t.slice(s,i))+'<mark>'+esc(x.t.slice(i,i+v.length))+'</mark>'+esc(x.t.slice(i+v.length,i+v.length+60)); return '<li><a href="#'+x.p.id+'" data-term="'+esc(v)+'"><span class="rt">'+esc(x.p.title)+'</span>…'+snip+'…</a></li>'; }).join('');
  $('#rstat').textContent = hits.length+' page'+(hits.length===1?'':'s')+' found';
  R.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{ hl=a.dataset.term; if(location.hash==='#'+a.getAttribute('href').slice(1)) render(); })); },150); });

render();
})();
