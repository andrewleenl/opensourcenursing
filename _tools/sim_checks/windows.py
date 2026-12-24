"""Open every pop-up window on every chart tab and check it. Prints faults only."""
import json,collections
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids, AXE
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); F=FILES[0]; SIZES=[(1180,820,'ipad-land'),(390,844,'iphone'),(320,568,'small')]
B=serve()
CHECK=r"""(touch)=>{
  const out=[], vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
  const over=document.documentElement.scrollWidth-innerWidth; if(over>1) out.push('wide by '+over);
  // which element sticks out
  if(over>1){ let worst=null; document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect(); if(r.right>innerWidth+1&&r.width>0&&r.width<innerWidth*3){ let sc=false; for(let p=e.parentElement;p;p=p.parentElement){const o=getComputedStyle(p).overflowX; if(o==='auto'||o==='scroll'||o==='hidden'){sc=true;break}} if(!sc&&(!worst||r.right>worst[1])) worst=[e.tagName+'.'+e.className,Math.round(r.right)]; }}); if(worst) out.push('  from '+worst[0]+' right='+worst[1]); }
  document.querySelectorAll('a:not(.linkbtn):not(.btn)').forEach(a=>{ if(vis(a)) out.push('link, not a button: '+a.outerHTML.slice(0,90)) });
  document.querySelectorAll('button,[role=button],input,select,textarea,summary,[data-act]').forEach(e=>{ if(!vis(e)||e.closest('[hidden]')) return; let r=e.getBoundingClientRect(); const bf=getComputedStyle(e,'::before'); if(bf.content!=='none'&&bf.position==='absolute'){const t=parseFloat(bf.top)||0,bt=parseFloat(bf.bottom)||0,l=parseFloat(bf.left)||0,rt=parseFloat(bf.right)||0; r={width:r.width-Math.min(0,l)-Math.min(0,rt),height:r.height-Math.min(0,t)-Math.min(0,bt)};}
    if(/[←→]/.test(e.innerText||'')) out.push('arrow character on '+(e.innerText||'').slice(0,40));
    if(touch && (r.height<43.5 || r.width<24) && e.type!=='hidden' && !(e.tagName==='INPUT'&&(e.type==='checkbox'||e.type==='radio')&&e.closest('label')&&e.closest('label').getBoundingClientRect().height>=43.5) && !(e.tagName==='TR')) out.push('small target '+Math.round(r.width)+'x'+Math.round(r.height)+' '+e.tagName+'.'+(e.className||'')+'#'+(e.id||'')+' "'+(e.innerText||e.getAttribute('aria-label')||'').replace(/\s+/g,' ').slice(0,30)+'"');
    if((e.tagName==='INPUT'||e.tagName==='SELECT'||e.tagName==='TEXTAREA') && e.type!=='checkbox'&&e.type!=='radio' && parseFloat(getComputedStyle(e).fontSize)<16) out.push('field under 16px '+e.id+'.'+e.className);
  });
  document.querySelectorAll('input,select,textarea').forEach(e=>{ if(!vis(e)||e.type==='hidden') return; const named=e.getAttribute('aria-label')||e.getAttribute('aria-labelledby')||e.closest('label')||(e.id&&document.querySelector('label[for="'+e.id+'"]'))||e.title; if(!named) out.push('field with no name: '+e.tagName+'#'+e.id.replace(/\d+$/,'N')+'.'+e.className) });
  document.querySelectorAll('button,[role=button]').forEach(e=>{ if(vis(e)&&!(e.innerText||'').trim()&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')&&!e.title) out.push('button with no name: '+e.outerHTML.slice(0,80)) });
  document.querySelectorAll('img').forEach(e=>{ if(vis(e)&&!e.hasAttribute('alt')) out.push('picture with no alt: '+e.outerHTML.slice(0,60)) });
  // text cut off inside its box
  document.querySelectorAll('#app button, #app .pill, #app th').forEach(e=>{ if(vis(e) && e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflow!=='visible') out.push('cut off: '+e.tagName+'.'+e.className+' "'+(e.innerText||'').slice(0,30)+'"') });
  return out;
}"""

MOD=r"""()=>{const out=[],m=document.querySelector('#modalRoot .modal'); if(!m) return out; const r=m.getBoundingClientRect();
  if(r.left<-1||r.right>innerWidth+1) out.push('window wider than the screen '+Math.round(r.left)+'..'+Math.round(r.right));
  if(r.top<-1||r.bottom>innerHeight+1) out.push('window taller than the screen '+Math.round(r.top)+'..'+Math.round(r.bottom)+' of '+innerHeight);
  const f=m.querySelector('footer'); if(f){const fr=f.getBoundingClientRect(); if(fr.bottom>innerHeight+1||fr.top<0) out.push('window buttons off the screen');}
  const b=m.querySelector('.mbody'); if(b&&b.scrollWidth>b.clientWidth+1) out.push('window body scrolls sideways by '+(b.scrollWidth-b.clientWidth));
  if(!m.contains(document.activeElement)) out.push('focus is not in the window: '+document.activeElement.tagName);
  return out}"""
faults=collections.defaultdict(set); seen=collections.Counter()
def note(where,items):
    for i in items: faults[i].add(where)
with sync_playwright() as p:
    b=launch(p)
    for w,h,name in SIZES:
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:m.type=='error' and er.append('console: '+m.text))
        pg.goto(B+F); pg.wait_for_selector('#app *'); AXE and pg.evaluate(AXE)
        ids=pg.evaluate("Object.keys(SCN)")
        if ONLY: ids=[i for i in ids if i in ONLY]
        for sid in ids:
            u=pg.evaluate("id=>(SCN[id].units||[]).find(k=>UNITS[k])",sid)
            pg.evaluate("([u,id])=>{ACT.openUnit({dataset:{u}});ui.name='Test Student';ACT.startScenario({dataset:{id}})}",[u,sid])
            pg.evaluate("()=>{for(let i=0;i<6;i++){setClock(now()+10);tick();}ui.modal&&closeModal();}")
            pid=pg.evaluate("S.assigned[0]")
            places=[('census',None)]+[('chart',t) for t in pg.evaluate("p=>chartTabs(S.pts[p]).map(t=>t[0])",pid)]
            for view,tab in places:
                pg.evaluate("([v,p,t])=>{ui.modal&&closeModal();ui.view=v;ui.pid=v==='chart'?p:null;if(t)ui.tab=t;render()}",[view,pid,tab])
                acts=pg.evaluate("[...new Set([...document.querySelectorAll('#app [data-act], .banner [data-act]')].filter(e=>e.getClientRects().length&&e.tagName!=='FORM'&&e.tagName!=='TR').map(e=>e.dataset.act))]")
                for a in acts:
                    if a in ('tab','census','openChart','goTab','openLabels','openReport','showBrief','noteType','toggleStrip','jump'): continue
                    where='%s %s %s %s'%(name,sid,tab or view,a)
                    try:
                        pg.evaluate("([v,p,t])=>{ui.modal&&closeModal();if(ui.view!==v||(t&&ui.tab!==t)){ui.view=v;ui.pid=v==='chart'?p:null;if(t)ui.tab=t;render()}}",[view,pid,tab])
                        el=pg.locator('#app [data-act="%s"]:visible'%a).first
                        if not el.count(): continue
                        el.click(timeout=2000); pg.wait_for_timeout(60)
                        if pg.evaluate("!!ui.modal"):
                            title=pg.inner_text('#mTitle')[:40]; seen[title]+=1
                            note(where+' ['+title+']',pg.evaluate(MOD)+[x for x in pg.evaluate(CHECK,True) if not x.startswith('wide by')])
                            if AXE and seen[title]<=2 and name in('ipad-land','iphone'):
                                v=pg.evaluate("axe.run(document.getElementById('modalRoot'),{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}).then(r=>r.violations.map(v=>'axe '+v.id+': '+v.nodes[0].html.slice(0,110)))"); note(where+' ['+title+']',v)
                        if er: note(where,['PAGE ERROR '+e[:200] for e in er]); er.clear()
                    except Exception as e:
                        note(where,['HARNESS '+str(e).split('\n')[0][:160]])
            pg.evaluate("()=>{try{ui.modal&&closeModal();localStorage.clear();S=null;clearDrafts();ui.view='start';render()}catch(e){}}")
        c.close()
    b.close()
print(F,'windows seen:',len(seen),'| kinds of fault:',len(faults))
print('  ',', '.join(sorted(seen)))
for k,v in sorted(faults.items(),key=lambda kv:-len(kv[1])):
    print('%4d  %s   [%s]'%(len(v),k[:230],'; '.join(sorted(v)[:3])))
