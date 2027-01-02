"""Every simulation, every chart tab and every lobby screen at four screen sizes: page errors, sideways overflow, touch targets under 44 px, fields under 16 px, controls with no name, arrow characters, and axe-core if it is there. One file per run."""
import json,collections
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids, AXE
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); F=FILES[0]; SIZES=[(1180,820,'ipad-land'),(820,1180,'ipad-port'),(390,844,'iphone'),(320,568,'small')]
if os.environ.get('SIM_SIZES'): SIZES=[(int(a),int(b),a+'x'+b) for a,b in (x.split('x') for x in os.environ['SIM_SIZES'].split(','))]   # for example SIM_SIZES=667x375 for a phone held sideways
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
  // a table that is filled in or read across never hides a column
  document.querySelectorAll('.scroll > table.simple').forEach(e=>{ const w=e.parentElement; if(vis(e) && e.querySelector('input,select') && w.scrollWidth>w.clientWidth+1) out.push('fields off the edge of a table: '+(e.innerText||'').replace(/\s+/g,' ').slice(0,40)) });
  // text cut off inside its box
  document.querySelectorAll('#app button, #app .pill, #app th').forEach(e=>{ if(vis(e) && e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflow!=='visible') out.push('cut off: '+e.tagName+'.'+e.className+' "'+(e.innerText||'').slice(0,30)+'"') });
  return out;
}"""
faults=collections.defaultdict(set)
def note(where,items):
    for i in items: faults[i].add(where)
with sync_playwright() as p:
    b=launch(p)
    for w,h,name in SIZES:
        touch=True
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:m.type=='error' and er.append('console: '+m.text))
        pg.goto(B+F); pg.wait_for_selector('#app *')
        ids=pg.evaluate("Object.keys(SCN)"); 
        if ONLY: ids=[i for i in ids if i in ONLY]
        def check(where,axe=False):
            note(name+' '+where,pg.evaluate(CHECK,touch))
            if er: note(name+' '+where,['PAGE ERROR '+e[:200] for e in er]); er.clear()
            if axe and AXE:
                pg.evaluate(AXE) if not pg.evaluate("!!window.axe") else None
                v=pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}).then(r=>r.violations.map(v=>'axe '+v.id+': '+v.nodes[0].html.slice(0,110)))"); note(name+' '+where,v)
        check('start',True)
        for extra in ('showGcdPage','showVerify'):
            if pg.locator('[data-act="%s"]'%extra).count(): pg.click('[data-act="%s"]'%extra); check(extra,True); pg.evaluate("ui.view='start';render()")
        units=pg.evaluate("[...document.querySelectorAll('[data-act=openUnit]')].map(e=>e.dataset.u)")
        for u in units:
            pg.evaluate("u=>ACT.openUnit({dataset:{u}})",u); check('unit '+u,name=='ipad-land')
        for n,sid in enumerate(ids):
            try:
                pg.evaluate("ui.view='start';render()")
                u=pg.evaluate("id=>(SCN[id].units||[]).find(k=>UNITS[k])",sid)
                if not u: note(name,['no unit for '+sid]); continue
                pg.evaluate("([u,id])=>{ACT.openUnit({dataset:{u}});ACT.openBrief({dataset:{id}})}",[u,sid]); check(sid+' brief',n<3 and name=='ipad-land')
                pg.evaluate("id=>ACT.openLabels({dataset:{id}})",sid); pg.wait_for_timeout(50); check(sid+' labels',n<2 and name=='ipad-land')
                role=pg.evaluate("id=>{const s=SCN[id];return (s.roles&&s.roles[0])||'RN'}",sid)
                pg.evaluate("([id,role])=>{newShift('Test Student',id,'learn',role);ui.view='census';render()}",[sid,role]); check(sid+' census',n<3)
                for pid in pg.evaluate("S.assigned"):
                    for t in pg.evaluate("p=>chartTabs(S.pts[p]).map(t=>t[0])",pid):
                        pg.evaluate("([p,t])=>{ui.view='chart';ui.pid=p;ui.tab=t;render()}",[pid,t]); check(sid+' '+t,n<2 and name in('ipad-land','iphone'))
                # run the clock to the end so every event, reply and result has arrived, then look again
                pg.evaluate("()=>{for(let i=0;i<24;i++){setClock(now()+10);tick();}ui.modal&&closeModal();}")
                for pid in pg.evaluate("S.assigned")[:1]:
                    for t in pg.evaluate("p=>chartTabs(S.pts[p]).map(t=>t[0])",pid):
                        pg.evaluate("([p,t])=>{ui.view='chart';ui.pid=p;ui.tab=t;render()}",[pid,t]); check(sid+' later '+t)
                pg.evaluate("ui.view='report';render()"); check(sid+' report',n<2 and name=='ipad-land')
                pg.evaluate("()=>{S.ended=now();S.clock.running=false;save();ui.view='debrief';render()}"); check(sid+' debrief',n<2 and name in('ipad-land','iphone'))
                pg.evaluate("()=>{localStorage.clear();S=null;ui.view='start';render()}")
            except Exception as e:
                note(name+' '+sid,['HARNESS '+str(e).split('\n')[0][:260]]); pg.evaluate("()=>{try{localStorage.clear();S=null;ui.modal&&closeModal();ui.view='start';render()}catch(e){}}")
        c.close()
    b.close()
print(F,'kinds of fault:',len(faults))
for k,v in sorted(faults.items(),key=lambda kv:-len(kv[1])):
    print('%4d  %s   [%s]'%(len(v),k[:230],'; '.join(sorted(v)[:3])))
