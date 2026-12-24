"""A very busy student: on every chart tab of every simulation, fill in every box and press every button, at three points in the shift.
Then run each debrief rule directly, so an error inside a rule (which the simulator would quietly show as 'missed') is reported."""
import collections
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids, AXE
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve()
TEXT="Called the prescriber by SBAR: pain 7/10, reassessed, held the dose, notified the RN and charge nurse, family taught with teach-back, interpreter booked, consent, home care referral, oxygen applied, bleeding, fall, sepsis, stroke, potassium, glucose, incident report, disclosure, capacity, substitute decision-maker, comfort, smudge, Elder, safety plan, suicide, privacy, boundaries, discharge, follow-up."
FILL=r"""(TEXT)=>{ const root=document.querySelector('#modalRoot .modal')||document.getElementById('panel'); if(!root) return 0; let n=0;
  const V={vTemp:'37.1',vHr:'84',vRr:'18',vSbp:'128',vDbp:'76',vSpo2:'96',vPain:'3',mdPain:'6',mdRR:'16',mdBG:'6.4',mdAmt:'1 tab'};
  root.querySelectorAll('input,select,textarea').forEach(e=>{ if(!e.getClientRects().length||e.disabled||e.readOnly||e.id==='scanIn'||e.id==='mdScanIn') return;
    if(e.tagName==='SELECT'){ if(e.options.length>1&&!e.value) e.selectedIndex=1+Math.floor(Math.random()*(e.options.length-1)); }
    else if(e.type==='checkbox'){ if(Math.random()<.7) e.checked=true; }
    else if(e.type==='radio'){ if(Math.random()<.5) e.checked=true; }
    else if(!e.value){ const k=Object.keys(V).find(k=>k.toLowerCase()===e.id.toLowerCase()); const num=e.type==='number'||e.inputMode==='decimal'||e.inputMode==='numeric'||/mono/.test(e.className);
      e.value=k?V[k]:e.type==='time'?'08:00':num?(e.min&&e.max?String(Math.round((+e.min+ +e.max)/2)):'5'):TEXT; }
    e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); n++; });
  return n }"""
RULES=r"""()=>{ const out=[]; (DEBRIEF||[]).forEach(d=>{ if(!S.assigned.includes(d.pid)) return; try{ const r=d.fn(P(d.pid),S); if(r!==null&&typeof r!=='boolean') out.push('not yes/no ('+JSON.stringify(r)+'): '+d.label) }catch(e){ out.push('ERROR '+e.message+' in: '+d.label) } });
  Object.values(S.pts).forEach(p=>{ try{monitor(p)}catch(e){out.push('monitor '+p.id+': '+e.message)} try{tasks(p)}catch(e){out.push('tasks '+p.id+': '+e.message)} }); return out }"""
BADTEXT=r"""()=>{ const t=(document.getElementById('app').innerText+' '+document.getElementById('modalRoot').innerText); const m=t.match(/.{0,30}(\bundefined\b|\bNaN\b|\[object Object\]).{0,20}/g); return m?[...new Set(m.map(x=>x.replace(/\s+/g,' ')))].slice(0,3):[] }"""
SKIP={'tab','census','openChart','goTab','openLabels','openReport','showBrief','noteType','toggleStrip','jump','endAsk','resetAsk','pullMonitor','reportPdf','printReport','downloadReport','printLabels','saveLabelsPdf'}
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        pg=b.new_page(viewport={'width':1180,'height':820}); pg.set_default_timeout(4000); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('dialog',lambda d:d.dismiss())
        pg.goto(B+F); pg.wait_for_selector('#app *'); ids=pg.evaluate("Object.keys(SCN)"); faults=collections.defaultdict(set); clicks=0; acts_seen=set()
        for sid in ids:
            if ONLY and sid not in ONLY: continue
            try:
                u=pg.evaluate("id=>(SCN[id].units||[]).find(k=>UNITS[k])",sid)
                pg.evaluate("([u,id])=>{ACT.openUnit({dataset:{u}});ui.name='Test Student';ACT.startScenario({dataset:{id}})}",[u,sid])
                span=pg.evaluate("Math.max(120,...EVENTS.map(e=>e.at-UNIT.shiftStart+30))")
                for stage in range(3):
                    for pid in pg.evaluate("S.assigned"):
                        for tab in pg.evaluate("p=>chartTabs(S.pts[p]).map(t=>t[0])",pid):
                            pg.evaluate("([p,t])=>{ui.modal&&closeModal();ui.view='chart';ui.pid=p;ui.tab=t;render()}",[pid,tab])
                            acts=pg.evaluate("[...new Set([...document.querySelectorAll('#panel [data-act]')].filter(e=>e.getClientRects().length&&e.tagName!=='FORM'&&!e.disabled).map(e=>e.dataset.act))]")
                            for a in acts:
                                if a in SKIP: continue
                                where='%s %s %s'%(sid,tab,a)
                                try:
                                    pg.evaluate("([p,t])=>{ui.modal&&closeModal();if(ui.view!=='chart'||ui.tab!==t||ui.pid!==p){ui.view='chart';ui.pid=p;ui.tab=t;render()}}",[pid,tab])
                                    n=pg.evaluate("a=>document.querySelectorAll('#panel [data-act=\"'+a+'\"]').length",a)
                                    for k in range(min(n,3)):
                                        if pg.evaluate("ui.view!=='chart'"): break
                                        pg.evaluate(FILL,TEXT)
                                        ok=pg.evaluate("([a,k])=>{const e=[...document.querySelectorAll('#panel [data-act=\"'+a+'\"]')].filter(e=>e.getClientRects().length&&!e.disabled)[k]; if(!e) return false; e.click(); return true}",[a,k])
                                        if not ok: break
                                        clicks+=1; acts_seen.add(a); pg.wait_for_timeout(15)
                                        for step in range(4):      # a window: fill it and press its main button, up to four times (override reasons, second pages)
                                            if not pg.evaluate("!!ui.modal"): break
                                            for x in pg.evaluate(BADTEXT): faults['odd text: '+x].add(where)
                                            pg.evaluate(FILL,TEXT)
                                            pg.evaluate("()=>{const f=[...document.querySelectorAll('#modalRoot footer button:not(.ghost):not([disabled])')].pop(); if(f){f.click();return} const g=document.querySelector('#modalRoot .mbody [data-act]:not([disabled])'); g&&g.click()}"); clicks+=1; pg.wait_for_timeout(15)
                                        pg.evaluate("ui.modal&&closeModal()")
                                        for x in pg.evaluate(BADTEXT): faults['odd text: '+x].add(where)
                                        if er: faults['PAGE ERROR '+er[0][:220]].add(where); er.clear()
                                except Exception as e:
                                    faults['HARNESS '+str(e).split('\n')[0][:120]].add(where)
                    for x in pg.evaluate(RULES): faults[x].add('%s stage %d'%(sid,stage))
                    pg.evaluate("s=>{ui.modal&&closeModal();for(let i=0;i<Math.ceil(s/3/5);i++){setClock(now()+5);tick();}ui.modal&&closeModal()}",span)
                pg.evaluate("()=>{ui.view='report';render()}"); 
                for x in pg.evaluate(BADTEXT): faults['odd text in report: '+x].add(sid)
                pg.evaluate("()=>{S.ended=now();S.clock.running=false;ui.view='debrief';render()}")
                for x in pg.evaluate(BADTEXT): faults['odd text in debrief: '+x].add(sid)
                for x in pg.evaluate(RULES): faults[x].add(sid+' end')
                if er: faults['PAGE ERROR '+er[0][:220]].add(sid+' end'); er.clear()
            except Exception as e:
                faults['HARNESS '+str(e).split('\n')[0][:160]].add(sid)
            pg.evaluate("()=>{try{ui.modal&&closeModal();localStorage.clear();S=null;clearDrafts();ui.view='start';render()}catch(e){}}")
        print('%s: %d presses, %d kinds of action used, %d kinds of fault'%(F,clicks,len(acts_seen),len(faults)))
        for k,v in sorted(faults.items(),key=lambda kv:-len(kv[1])): print('%4d  %s   [%s]'%(len(v),k[:260],'; '.join(sorted(v)[:3])))
        pg.close()
    b.close()
