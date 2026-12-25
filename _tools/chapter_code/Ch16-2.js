
(function(){
var D=JSON.parse(document.getElementById('data').textContent);
var M=D.meta, P=D.pages, QS={}; D.questions.forEach(function(q){QS[q.id]=q;});
var KEY=M.store, S={read:{},ans:{},theme:'auto',flag:{}};
try{var raw=localStorage.getItem(KEY); if(raw){var o=JSON.parse(raw); for(var k in o) S[k]=o[k];}}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var main=$('#main'), tocEl=$('#toc');
var idx={}; P.forEach(function(p,i){idx[p.id]=i;});
var anchorPage={}; P.forEach(function(p){var re=/id="([^"]+)"/g,m; var h=(p.html||'')+(p.case||''); while((m=re.exec(h))){anchorPage[m[1]]=p.id;}});
var GROUPS=[['Chapter',['home','outcomes','introduction','s16-1','s16-2','s16-3','s16-4','s16-5','s16-6','s16-7','summary']],['Study',['terms','case-1','practice-2','case-3','practice-4']],['Back matter',['references','about']]];
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function qScore(p){if(!p.qids)return null; var c=0,n=p.qids.length; p.qids.forEach(function(id){var a=S.ans[id]; if(a&&a.ok)c++;}); return [c,n];}
function buildToc(cur){
  var h='';
  GROUPS.forEach(function(g){h+='<h2>'+g[0]+'</h2><ul>';
    g[1].forEach(function(id){var p=P[idx[id]]; if(!p)return; var sc=qScore(p), extra='';
      if(sc){extra='<span class="score">'+sc[0]+'/'+sc[1]+'</span>';} else if(S.read[id]){extra='<span class="tick" aria-label="read">✓</span>';}
      h+='<li><a href="#'+id+'"'+(id===cur?' aria-current="page"':'')+'><span>'+esc(p.title)+'</span>'+extra+'</a></li>';});
    h+='</ul>';});
  tocEl.innerHTML=h; updateProgress();
}
function updateProgress(){
  var textPages=P.filter(function(p){return !p.qids;}), r=textPages.filter(function(p){return S.read[p.id];}).length;
  var qn=D.questions.length, qc=D.questions.filter(function(q){return S.ans[q.id]&&S.ans[q.id].ok;}).length;
  $('#progress-text').textContent=r+' of '+textPages.length+' pages read · '+qc+' of '+qn+' questions correct';
  $('#progress-bar').style.width=Math.round(100*(r+qc)/(textPages.length+qn))+'%';
}
function qHTML(q){
  var type=q.multi?'checkbox':'radio', L='abcdef';
  var h='<div class="q" id="'+q.id+'" data-q="'+q.id+'"><div class="qmeta">Question '+q.n+' · '+q.tag+' · '+q.level+(q.multi?' · Select all that apply':'')+'</div><fieldset><legend>'+q.stem+'</legend>';
  q.opts.forEach(function(o,i){var l=L[i]; h+='<label class="opt" data-l="'+l+'"><input type="'+type+'" name="'+q.id+'" value="'+l+'"><span class="ltr">'+l.toUpperCase()+'.</span><span>'+o+'</span></label>';});
  h+='</fieldset><div class="actions"><button type="button" class="primary check">Check answer</button><button type="button" class="reset">Try again</button></div><div class="feedback" hidden aria-live="polite"></div></div>';
  return h;
}
function wireQ(el){
  var q=QS[el.getAttribute('data-q')], fb=$('.feedback',el);
  function show(sel){
    var ok=sel.length===q.ans.length&&sel.every(function(x){return q.ans.indexOf(x)>-1;});
    $$('.opt',el).forEach(function(o){var l=o.getAttribute('data-l'); o.classList.remove('right','wrong'); if(q.ans.indexOf(l)>-1)o.classList.add('right'); else if(sel.indexOf(l)>-1)o.classList.add('wrong');});
    fb.hidden=false; fb.className='feedback '+(ok?'ok':'no');
    fb.innerHTML='<p class="verdict">'+(ok?'Correct.':'Not quite. The correct answer'+(q.ans.length>1?'s are ':' is ')+q.ans.map(function(a){return a.toUpperCase();}).join(', ')+'.')+'</p><p>'+q.rat+'</p>';
    return ok;
  }
  $('.check',el).addEventListener('click',function(){
    var sel=$$('input:checked',el).map(function(i){return i.value;});
    if(!sel.length){fb.hidden=false; fb.className='feedback'; fb.innerHTML='<p>Choose '+(q.multi?'one or more answers':'an answer')+' first.</p>'; return;}
    var ok=show(sel); S.ans[q.id]={sel:sel,ok:ok}; save(); buildToc(cur); setScore();
  });
  $('.reset',el).addEventListener('click',function(){$$('input',el).forEach(function(i){i.checked=false;}); $$('.opt',el).forEach(function(o){o.classList.remove('right','wrong');}); fb.hidden=true; delete S.ans[q.id]; save(); buildToc(cur); setScore();});
  var prev=S.ans[q.id]; if(prev){prev.sel.forEach(function(v){var i=$('input[value="'+v+'"]',el); if(i)i.checked=true;}); show(prev.sel);}
}
function setScore(){var s=$('.setscore'); if(!s)return; var p=P[idx[cur]], sc=qScore(p); s.textContent='Score: '+sc[0]+' of '+sc[1]+' correct';}
var cur=null;
function renderHome(){
  var list=P.filter(function(p){return /^s16|^introduction|^outcomes|^summary/.test(p.id);}).map(function(p){return '<li><a href="#'+p.id+'">'+esc(p.title)+'</a></li>';}).join('');
  return '<section class="hero"><p class="kicker">'+esc(M.book)+' · Chapter '+esc(M.chapter)+'</p><h2>'+esc(M.title)+'</h2><p>'+esc(M.author)+'</p><div class="actions"><a class="btn primary" href="#outcomes">Start reading →</a><a class="btn" href="#terms">Key terms</a><a class="btn" href="#case-1">Anchor case</a></div></section>'+
  '<h3>In this chapter</h3><ul class="chapter-list">'+list+'</ul><h3>Study tools</h3><p>Two unfolding cases and two practice sets ('+D.questions.length+' questions with rationales) help you apply the content. Your answers and the pages you have read are saved on this device only.</p>'+
  '<p class="meta-list">'+esc(M.version)+' · Licensed '+esc(M.licence)+' · Figures carry their own open licences.</p>';
}
function renderAbout(){ return D.pages.filter(function(p){return p.kind==="about";})[0].html; }
function renderTerms(){
  var T=D.terms.slice().sort(function(a,b){return a.t.localeCompare(b.t);});
  var h='<h2>Key Terms</h2><p>Use the flashcards to study the key terms in this chapter. Select a card to flip it. Mark the terms you are still learning to review them separately.</p>'+
  '<div class="deck-tools" role="group" aria-label="Deck"><button type="button" class="small" data-deck="all" aria-pressed="true">All</button><button type="button" class="small" data-deck="learn" aria-pressed="false">Still learning</button><span class="count" aria-live="polite"></span></div>'+
  '<button type="button" class="card" aria-live="polite"></button><div class="deck-nav"><button type="button" class="prevc">← Previous card</button><button type="button" class="flag">Mark as still learning</button><button type="button" class="nextc">Next card →</button></div>'+
  '<details style="margin-top:1.5rem"><summary>Show all terms as a list</summary><dl class="termlist">'+T.map(function(x){return '<dt>'+esc(x.t)+'</dt><dd>'+esc(x.d)+'</dd>';}).join('')+'</dl></details>';
  main.innerHTML='<div class="content">'+h+'</div>';
  var mode='all', i=0, back=false;
  function deck(){return mode==='all'?T:T.filter(function(x){return S.flag[x.t];});}
  function draw(){var d=deck(), card=$('.card',main), cnt=$('.count',main), fl=$('.flag',main);
    if(!d.length){card.innerHTML='<span class="def">No terms marked as still learning yet.</span>'; cnt.textContent='0 cards'; fl.disabled=true; return;}
    fl.disabled=false; if(i>=d.length)i=0; var x=d[i];
    card.innerHTML=back?'<span class="face-label">Definition</span><span class="term">'+esc(x.t)+'</span><span class="def">'+esc(x.d)+'</span>':'<span class="face-label">Term · select to flip</span><span class="term">'+esc(x.t)+'</span>';
    card.setAttribute('aria-label',back?(x.t+': '+x.d):(x.t+'. Select to show the definition.'));
    cnt.textContent='Card '+(i+1)+' of '+d.length; fl.textContent=S.flag[x.t]?'Got it, remove from still learning':'Mark as still learning';}
  $('.card',main).addEventListener('click',function(){back=!back; draw();});
  $('.nextc',main).addEventListener('click',function(){var d=deck(); if(d.length){i=(i+1)%d.length;} back=false; draw();});
  $('.prevc',main).addEventListener('click',function(){var d=deck(); if(d.length){i=(i-1+d.length)%d.length;} back=false; draw();});
  $('.flag',main).addEventListener('click',function(){var d=deck(); var x=d[i]; if(!x)return; if(S.flag[x.t])delete S.flag[x.t]; else S.flag[x.t]=1; save(); if(mode==='learn'&&!S.flag[x.t]){back=false;} draw();});
  $$('[data-deck]',main).forEach(function(b){b.addEventListener('click',function(){mode=b.getAttribute('data-deck'); i=0; back=false; $$('[data-deck]',main).forEach(function(z){z.setAttribute('aria-pressed',String(z===b));}); draw();});});
  draw();
}
function pager(id){var i=idx[id], pr=P[i-1], nx=P[i+1], h='<nav class="pager" aria-label="Page navigation">';
  h+=pr?'<a class="prev" href="#'+pr.id+'"><small>← Previous</small><b>'+esc(pr.title)+'</b></a>':'<span></span>';
  h+=nx?'<a class="next" href="#'+nx.id+'"><small>Next →</small><b>'+esc(nx.title)+'</b></a>':'';
  return h+'</nav>';}
function render(id,anchor){
  var p=P[idx[id]]; cur=id; document.body.classList.remove('nav-open'); $('#menu-btn').setAttribute('aria-expanded','false');
  if(p.kind==='terms'){renderTerms();}
  else{
    var h='';
    if(p.kind==='home')h=renderHome();
    else if(p.kind==='about')h=renderAbout();
    else if(p.kind==='case'||p.kind==='questions'){
      h='<h2>'+esc(p.title)+'</h2>'; var body=p.case||'', used={};
      body=body.replace(/\[\[Q:(q\d+)\]\]/g,function(_,qid){used[qid]=1; return qHTML(QS[qid]);});
      h+=body; if(p.kind==='questions')h+='<p>Answer each question, then check your answer to see the rationale.</p>';
      p.qids.forEach(function(qid){if(!used[qid])h+=qHTML(QS[qid]);});
      h+='<p class="setscore" aria-live="polite"></p>';
    }
    else h=p.html;
    main.innerHTML='<div class="content">'+h+'</div>';
    $$('.q',main).forEach(wireQ); setScore();
  }
  main.insertAdjacentHTML('beforeend',pager(id));
  document.title=p.title+' · Chapter '+M.chapter+' · '+M.book;
  buildToc(id);
  if(!p.qids){S.read[id]=1; save(); buildToc(id);}
  var q=$('#q').value.trim(); if(q.length>1)highlight(main,q);
  if(anchor){var el=document.getElementById(anchor); if(el){el.scrollIntoView(); setTimeout(function(){el.scrollIntoView();},120); return;}}
  window.scrollTo(0,0); var h2=$('h2',main); if(h2){h2.setAttribute('tabindex','-1'); h2.focus({preventScroll:true});}
}
function route(){
  var h=decodeURIComponent(location.hash.slice(1))||'home';
  if(idx[h]!==undefined)return render(h);
  if(anchorPage[h])return render(anchorPage[h],h);
  if(QS[h]){for(var i=0;i<P.length;i++){if(P[i].qids&&P[i].qids.indexOf(h)>-1)return render(P[i].id,h);}}
  render('home');
}
function textOf(p){var t=(p.html||'')+' '+(p.case||''); if(p.qids)p.qids.forEach(function(id){var q=QS[id]; t+=' '+q.stem+' '+q.opts.join(' ')+' '+q.rat;}); if(p.kind==='terms')D.terms.forEach(function(x){t+=' '+x.t+' '+x.d;}); return t.replace(/<[^>]+>/g,' ').replace(/&amp;/g,'&').replace(/\s+/g,' ');}
var TXT=P.map(textOf);
function unhighlight(root){$$('mark',root).forEach(function(m){var t=document.createTextNode(m.textContent); m.parentNode.replaceChild(t,m);}); root.normalize();}
function highlight(root,q){
  unhighlight(root);
  var re=new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'gi'), w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:function(n){return n.parentNode.closest('script,style,mark,button,label')?NodeFilter.FILTER_REJECT:(re.test(n.nodeValue)?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT);}}), nodes=[], n;
  while((n=w.nextNode()))nodes.push(n);
  nodes.forEach(function(t){re.lastIndex=0; var f=document.createDocumentFragment(), s=t.nodeValue, last=0, m; re.lastIndex=0;
    while((m=re.exec(s))){f.appendChild(document.createTextNode(s.slice(last,m.index))); var mk=document.createElement('mark'); mk.textContent=m[0]; f.appendChild(mk); last=m.index+m[0].length;}
    f.appendChild(document.createTextNode(s.slice(last))); t.parentNode.replaceChild(f,t);});
}
$('#q').addEventListener('input',function(){
  var q=this.value.trim(), out=$('#results'); out.innerHTML='';
  if(q.length<2){unhighlight(main);return;}
  var ql=q.toLowerCase(), n=0;
  P.forEach(function(p,i){var t=TXT[i], k=t.toLowerCase().indexOf(ql); if(k<0)return; n++;
    var a=Math.max(0,k-40), snip=esc(t.slice(a,k))+'<mark>'+esc(t.substr(k,q.length))+'</mark>'+esc(t.slice(k+q.length,k+q.length+60));
    var li=document.createElement('li'); li.innerHTML='<button type="button"><b>'+esc(p.title)+'</b>…'+snip+'…</button>';
    li.firstChild.addEventListener('click',function(){if(location.hash==='#'+p.id)render(p.id); else location.hash=p.id;}); out.appendChild(li);});
  if(!n)out.innerHTML='<li>No matches.</li>';
  highlight(main,q);
});
var THEMES=['auto','light','dark'];
function applyTheme(){var t=S.theme; if(t==='auto')document.documentElement.removeAttribute('data-theme'); else document.documentElement.setAttribute('data-theme',t); var b=$('#theme-btn'); b.textContent='Theme: '+t.charAt(0).toUpperCase()+t.slice(1);
  var meta=document.querySelector('meta[name=theme-color]'); if(meta)meta.setAttribute('content','#1E3A5F');}
$('#theme-btn').addEventListener('click',function(){S.theme=THEMES[(THEMES.indexOf(S.theme)+1)%3]; save(); applyTheme();});
$('#menu-btn').addEventListener('click',function(){var o=document.body.classList.toggle('nav-open'); this.setAttribute('aria-expanded',String(o));});
$('#side-title').textContent='Chapter '+M.chapter+': '+M.title; $('#side-book').textContent=M.book; $('#hdr-book').textContent=M.book;
applyTheme();
window.addEventListener('hashchange',route); route();
})();
