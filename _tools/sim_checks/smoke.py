"""House-rule check: every simulation starts, opens a chart, scans its wristband and one medication, documents the dose, and ends with a debrief."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids, AXE
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve(); bad=0
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        pg=b.new_page(viewport={'width':1180,'height':820}); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.on('console',lambda m:m.type=='error' and er.append('console: '+m.text))
        pg.goto(B+F); pg.wait_for_selector('#app *'); ids=[i for i in pg.evaluate("Object.keys(SCN)") if not ONLY or i in ONLY]; ok=0; nomed=[]; fails=[]
        for sid in ids:
            try:
                u=pg.evaluate("id=>(SCN[id].units||[]).find(k=>UNITS[k])",sid)
                pg.evaluate("([u,id])=>{ACT.openUnit({dataset:{u}});ui.name='Test Student';ACT.startScenario({dataset:{id}})}",[u,sid])
                assert pg.evaluate("ui.view")=='census' and pg.locator('table.census').count()==1,'no census'
                done=False
                for pid in pg.evaluate("S.assigned"):
                    pg.click('button[data-act="openChart"][data-id="%s"]'%pid)
                    for box in pg.locator('#modalRoot input[id^=ppe]').all(): box.check()   # isolation: PPE at the door
                    if pg.locator('#modalRoot [data-act="ppeGo"]').count(): pg.click('#modalRoot [data-act="ppeGo"]')
                    assert pg.evaluate("ui.view")=='chart'
                    pg.click('[data-act="tab"][data-tab="mar"]')
                    # the first dose that is not one of the simulation's own traps (an order not yet acknowledged, or a drug the patient is allergic to)
                    i=pg.evaluate("[...document.querySelectorAll('#panel [data-act=docMed]')].findIndex(b=>{const o=P().orders.find(x=>x.id===b.dataset.id||x.id===b.dataset.order||x.id===b.dataset.o);return o&&o.status!=='new'&&!allergyHit(P(),o.med.name)})")
                    if i<0: continue
                    pg.locator('#panel [data-act="docMed"]').nth(i).click(); pg.wait_for_selector('#mdScanIn')
                    mrn=pg.evaluate("P().mrn"); code=pg.evaluate("P().orders.find(x=>x.id===ui.md.orderId).med.code")
                    pg.fill('#mdScanIn','PT'+mrn); pg.press('#mdScanIn','Enter'); pg.wait_for_timeout(30)
                    pg.fill('#mdScanIn',code); pg.press('#mdScanIn','Enter'); pg.wait_for_timeout(30)
                    assert pg.evaluate("P().scan.band && P().scan.meds.length===1"),'scan not recorded'
                    assert pg.locator('#modalRoot .pill.ok').count()==2,'scan pills'
                    for fid,v in (('mdAmt','1 tab'),('mdBG','6.2'),('mdReason','pain 6/10'),('mdPain','6'),('mdRR','16'),('mdDC','B. Nurse'),('mdWaste','none'),('mdWit','B. Nurse')):
                        if pg.locator('#'+fid).count(): pg.fill('#'+fid,v)
                    for sel in ('mdSite','mdPoss'):
                        if pg.locator('#'+sel).count() and pg.locator('#%s option'%sel).count()>1: pg.select_option('#'+sel,index=1)
                    pg.click('#modalRoot [data-act="mdSave"]'); pg.wait_for_timeout(30)
                    if pg.locator('#mdOv').count(): pg.fill('#mdOv','checked with the prescriber'); pg.click('#modalRoot [data-act="mdSave"]'); pg.wait_for_timeout(30)
                    assert not pg.evaluate("!!ui.modal"),'dose window did not close: '+pg.inner_text('#toast')
                    assert pg.evaluate("Object.keys(P().mar).length+P().prn.filter(d=>d.student).length")>=1,'dose not on the record'
                    done=True; break
                if not done: nomed.append(sid)
                pg.evaluate("ui.view='census';render()"); pg.click('[data-act="endAsk"]'); pg.wait_for_selector('#modalRoot [data-act="endGo"]'); pg.click('#modalRoot [data-act="endGo"]')
                assert pg.evaluate("ui.view")=='debrief' and pg.locator('#app li.met, #app li.miss, #app li.na').count()>3,'no debrief'
                pg.evaluate("ui.view='report';render()"); assert pg.locator('.rp').count()==1,'no report'
                assert not er,'page error '+er[0][:200]
                ok+=1
            except Exception as e:
                fails.append('%s: %s'%(sid,str(e).split('\n')[0][:200])); er.clear()
            pg.evaluate("()=>{try{ui.modal&&closeModal();localStorage.clear();S=null;clearDrafts();ui.view='start';render()}catch(e){}}")
        print('%s: %d of %d simulations pass%s%s'%(F,ok,len(ids),'; no dose to give at the start in '+', '.join(nomed) if nomed else '','\n  '+'\n  '.join(fails) if fails else '')); bad+=len(fails); pg.close()
    b.close()
sys.exit(1 if bad else 0)
