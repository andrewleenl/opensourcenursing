"""Run every simulation's clock from start to end in 5-minute steps. At each step read every monitor, task list, chart tab and the debrief, in both modes and roles."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids, AXE
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve()
RUN=r"""([id,mode,role])=>{ const errs=[], note=(w,e)=>{const m=w+': '+(e&&e.message||e); if(!errs.includes(m)) errs.push(m)};
  try{ newShift('Test Student',id,mode,role); }catch(e){ return ['newShift: '+e.message] }
  const tabs=p=>chartTabs(p).map(t=>t[0]); let steps=0;
  const end=Math.max(UNIT.shiftStart+240, ...EVENTS.map(e=>e.at+60));
  for(let t=UNIT.shiftStart; t<=end; t+=5){ steps++;
    try{ setClock(t); tick(); }catch(e){ note('tick@'+hm(t),e) }
    for(const p of Object.values(S.pts)){
      try{ const m=monitor(p); for(const k of ['hr','rr','sbp','dbp','spo2','temp']) if(m[k]!=null&&m[k]!==''&&isNaN(+m[k])) note(p.id+' monitor '+k+'@'+hm(t),m[k]); }catch(e){ note(p.id+' monitor@'+hm(t),e) }
      try{ tasks(p) }catch(e){ note(p.id+' tasks@'+hm(t),e) }
    }
    if(steps%6===0){ try{ debriefAll() }catch(e){ note('debrief@'+hm(t),e) }
      for(const pid of S.assigned) for(const tb of tabs(S.pts[pid])){ try{ ui.modal&&closeModal(); ui.view='chart'; ui.pid=pid; ui.tab=tb; render() }catch(e){ note(pid+' tab '+tb+'@'+hm(t),e) } }
      try{ ui.view='census'; render() }catch(e){ note('census@'+hm(t),e) } }
  }
  try{ ui.view='report'; render() }catch(e){ note('report',e) }
  try{ S.ended=now(); S.clock.running=false; ui.view='debrief'; render(); const all=debriefAll(); if(!all.length) note('debrief','no items'); all.forEach(r=>{ if(!r.label||!r.step) note('debrief item','missing label or step: '+JSON.stringify(r).slice(0,80)); if(r.r!==null&&typeof r.r!=='boolean') note('debrief item','result is not yes/no: '+r.label+' = '+JSON.stringify(r.r)); }); }catch(e){ note('debrief end',e) }
  const und=document.getElementById('app').innerText.match(/undefined|NaN|\[object Object\]|null(?![a-z])/g); if(und) note('debrief text',[...new Set(und)].join(','));
  const st={fired:S.fired.length,events:EVENTS.length,log:S.log.length,bytes:JSON.stringify(S).length};
  try{ ui.modal&&closeModal(); localStorage.clear(); S=null; clearDrafts(); ui.view='start'; render() }catch(e){}
  return {errs,st} }"""
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        pg=b.new_page(viewport={'width':1180,'height':820}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
        pg.goto(B+F); pg.wait_for_selector('#app *'); ids=[i for i in pg.evaluate("Object.keys(SCN)") if not ONLY or i in ONLY]; bad=0; runs=0; mx=0
        for sid in ids:
            roles=pg.evaluate("id=>{const u=(SCN[id].units||[]).find(k=>UNITS[k]);ui.unit=u;return typeof unitRoles==='function'?unitRoles(u):[UNITS[u].role]}",sid)
            for mode in ('learn','test'):
                for role in roles:
                    r=pg.evaluate(RUN,[sid,mode,role]); runs+=1
                    if isinstance(r,list): print('  ',F,sid,mode,role,r); bad+=1; continue
                    mx=max(mx,r['st']['bytes'])
                    if r['errs']: bad+=1; print('  ',F,sid,mode,role,'|',' ; '.join(r['errs'][:4])[:420])
                    if r['st']['fired']!=r['st']['events']: print('  ',F,sid,mode,role,'events fired',r['st']['fired'],'of',r['st']['events'])
        print('%s: %d runs, %d with faults, page errors %d, largest saved shift %d bytes'%(F,runs,bad,len(er),mx)); 
        if er: print('   ',er[:3])
        pg.close()
    b.close()
