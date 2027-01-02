"""What the chart does with what is typed: impossible numbers, decimal commas, warnings that were put right, oxygen, infusions, NEWS2 under 16,
the Canadian Neurological Scale total, and a chart that is read only once the shift has ended. Each line is one fault that was found and fixed."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve(); bad=0
START="""(want)=>{const id=Object.keys(SCN).find(k=>eval('('+want+')')(SCN[k])); if(!id) return null; const u=(SCN[id].units||[]).find(k=>UNITS[k]);
  localStorage.clear(); S=null; clearDrafts(); ui.view='start'; ACT.openUnit({dataset:{u}}); ui.name='Test Student'; ACT.startScenario({dataset:{id}}); const pid=S.assigned[0];
  for(const q of Object.values(S.pts)) q.isolation=null; openChart(pid,'summary'); return id}"""
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        pg=b.new_page(viewport={'width':1180,'height':820}); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); res={}
        pg.goto(B+F); pg.wait_for_selector('#app *')
        ev=pg.evaluate
        start=lambda want='s=>true': ev(START,want)
        tab=lambda t: ev("t=>{ui.tab=t;render()}",t)
        act=lambda a: pg.click('#modalRoot [data-act="%s"]'%a if pg.locator('#modalRoot .modal').count() else '#panel [data-act="%s"]'%a)
        # oxygen
        start(); ev("P().o2={device:'NP',flow:2}"); tab('flow'); res['oxygen list opens on the device in use']=pg.input_value('#o2dev')=='NP'
        pg.fill('#o2flow','4'); act('setO2'); res['changing the flow keeps the device']=ev("P().o2.device+P().o2.flow")=='NP4'
        pg.fill('#o2flow','0'); act('setO2'); res['a device needs a flow']=ev("P().o2.flow")==4
        # NEWS2 is not for children
        if start('s=>s.rooms.some(r=>r[1]&&s.patients[r[1]].noNews)'):
            ev("()=>{const q=Object.values(S.pts).find(x=>x.noNews);q.isolation=null;openChart(q.id,'flow')}"); res['no NEWS2 number under 16']=ev("isNaN(+news2(latestVitals(P()),false,P()).score)")
        # nor for pregnancy and the weeks after birth: maternal early warning criteria take its place
        if start('s=>s.rooms.some(r=>r[1]&&s.patients[r[1]].maternity)'):
            ev("()=>{const q=Object.values(S.pts).find(x=>x.maternity);q.isolation=null;openChart(q.id,'flow');ACT.pullMonitor();$('#vSbp').value=166;$('#vDbp').value=104;ACT.saveVitals()}")
            res['a maternal warning sign is flagged, with no NEWS2']='166/104' in pg.inner_text('#modalRoot') and 'NEWS2' not in pg.inner_text('#modalRoot'); ev("closeModal()")
        # millilitres given IV, and how often a PRN can be given
        res['millilitres are read from the dose']=ev("['1,000 mL','340 mL (20 mL/kg)','15 g (0.5 g/kg) = 75 mL','8 mg/h (20 mL/h)','20 mL/kg'].map(mlIn).join()")=='1000,340,75,,'
        res['PRN intervals are read']=ev("['q4h PRN','q3–4h PRN','q5 min × 3 PRN'].map(x=>Math.round(freqHours(x)*60)).join()")=='240,180,5'
        # Skip ahead: 15 minutes after the last event, and never past a recheck that is owed
        start(); ev("()=>{S.clock.running=false;setClock(Math.max(...EVENTS.map(e=>e.at),now())+1,false);tick();P().vsFreq=240;S.pendingReplies=[];S.pendingResults=[]}"); t0=ev("now()"); ev("ACT.skipAhead()"); res['the clock can move after the last event']=ev("now()")==t0+15
        ev("()=>{P().orders.push(med('zz',{name:'Test spray',dose:'1',route:'SL',freq:'q5 min × 3 PRN',prn:true,times:[],stock:'x',code:'ZZ'}));P().prn.push({id:'zz1',orderId:'zz',given:true,student:true,t:now(),amount:'1'})}"); ev("ACT.skipAhead()"); res['and stops for a recheck']=ev("now()")==t0+20
        # CNS adds up to 11.5
        start(); tab('assess'); n=pg.locator('select[data-live=cns]').count()
        for i in range(n): pg.select_option('#cn%d'%i,index=1)
        res['CNS of a well patient is 11.5']=pg.inner_text('#cnsTot').replace(',','.')=='11.5'
        # a finding nobody chose is not charted: neurovascular check, line check
        res['an untouched neurovascular check is not saved, a full one is']=ev('''()=>{openChart(P().id,'assess');const n=P().assess.length;ACT.saveNV();const a=P().assess.length===n;for(const s of document.querySelectorAll('#panel select[id^=nv]'))s.selectedIndex=1;ACT.saveNV();return a&&P().assess.length===n+1}''')
        if start('s=>s.rooms.some(r=>r[1]&&(s.patients[r[1]].lda||[]).some(l=>/IV/.test(l.type)))'):
            res['an untouched line check is not saved, a full one is']=ev('''()=>{const q=Object.values(S.pts).find(x=>x.lda.some(l=>/IV/.test(l.type)));openChart(q.id,'lda');const l=q.lda.find(l=>/IV/.test(l.type)),n=(l.checks||[]).length;ACT.checkLDA({dataset:{id:l.id}});ACT.lcGo();const a=(l.checks||[]).length===n;for(const i of ['lcSite','lcPat','lcPhl','lcDr'])document.getElementById(i).selectedIndex=1;ACT.lcGo();const b=(l.checks||[]).length===n+1;closeModal();return a&&b}''')
        start(); tab('assess')
        # handoff without a pain score
        ev("()=>{const v={...latestVitals(P()),t:now()+1,pain:null};P().vitals.push(v)}"); res['handoff never says null']='null' not in ev("handoffText(P())")
        # notes in the future
        tab('notes'); n0=ev("P().notes.length"); pg.fill('#noteTime',ev("hmClock(now()+90)")); pg.locator('#panel textarea').first.fill('x'); act('saveNote'); res['no note for care not yet given']=ev("P().notes.length")==n0
        # an infusion needs a rate; a comma is a decimal; stopped is 0
        if start('s=>s.rooms.some(r=>r[1]&&s.patients[r[1]].orders.some(o=>o.med&&o.med.infusion&&o.status!=="new"))'):
            ev("()=>{const q=Object.values(S.pts).find(x=>x.orders.some(o=>o.med&&o.med.infusion&&o.status!=='new'));openChart(q.id,'mar')}")
            def inf(rate,i=1):
                pg.locator('#panel [data-act=docInf]').first.click(); pg.select_option('#ifAct',index=i); pg.fill('#ifRate',rate); act('infGo'); pg.wait_for_timeout(20)
                while pg.locator('#modalRoot .modal').count(): ev("closeModal()")
                return ev("(P().infusionLog.slice(-1)[0]||{}).rate||''")
            res['infusion needs a rate']=inf('')==''; res['21,6 mL/h is 21.6']=inf('21,6')=='21.6 mL/h'; res['a stopped pump is at 0']=inf('50',4)=='0 mL/h'; res['an infusion needs an action']=ev("()=>{const n=P().infusionLog.length;document.querySelector('#panel [data-act=docInf]').click();document.getElementById('ifRate').value='50';ACT.infGo();const r=P().infusionLog.length===n;closeModal();return r}")
        # dose window: a warning that was put right is not an override
        FIND="""()=>{for(const q of Object.values(S.pts)) for(const o of medOrders(q)) if(o.status==='active'&&o.med.highAlert&&!o.med.infusion&&!allergyHit(q,o.med.name)) return [q.id,o.id,o.med.prn?'prn':o.med.times[0],!!o.med.needsBG]; return null}"""
        sid=start('s=>s.rooms.some(r=>r[1]&&s.patients[r[1]].orders.some(o=>o.status==="active"&&o.med&&o.med.highAlert&&!o.med.infusion&&!o.med.prn&&o.med.needsBG))')
        if sid:
            f=ev(FIND.replace("o.med.highAlert&&","o.med.highAlert&&o.med.needsBG&&!o.med.prn&&")); ev("f=>{openChart(f[0],'mar');setClock(f[2]);P().scan.band=true;P().scan.meds=[P().orders.find(o=>o.id===f[1]).med.code];P().glucose=[];docMed(f[1],f[2])}",f)
            fill=lambda i,v: pg.locator('#'+i).count() and pg.fill('#'+i,v)
            fill('mdAmt','4 units'); pg.locator('#mdSite').count() and pg.select_option('#mdSite',index=1); fill('mdBG','62,0'); pg.click('#modalRoot [data-act=mdSave]')
            res['a glucose of 62 is refused']=ev("P().glucose.length")==0
            fill('mdBG',''); pg.click('#modalRoot [data-act=mdSave]'); pg.wait_for_timeout(60); res['missing double check is a warning']=pg.locator('.warnbox li').count()>=2
            fill('mdBG','9,4'); fill('mdDC','B. Nurse'); hr=ev("f=>!!P().orders.find(o=>o.id===f[1]).med.holdRule",f)
            res['the warning goes when it is put right']=not pg.locator('.warnbox').is_visible(); pg.click('#modalRoot [data-act=mdSave]'); pg.wait_for_timeout(60)
            d=ev("f=>P().mar[f[1]+'@'+f[2]]",f); res['and the dose is not an override']=bool(d) and not d.get('override'); res['9,4 is 9.4']=bool(d) and d['bg']=='9.4' and ev("P().glucose[0].v")==9.4
            ev("f=>docMed(f[1],f[2]+1440)",f); n=ev("P().glucose.length"); ev("ui.modal&&closeModal()")
        # telephone orders: the boxes follow the type, times stay on today, and any label of that drug can be scanned
        start(); tab('orders'); pg.click('#panel [data-act=phoneOrder]'); res['order boxes follow the type']=pg.locator('#poText').is_visible() and not pg.locator('#poName').is_visible()
        pg.select_option('#poType','med'); res['order boxes follow the type (medication)']=pg.locator('#poName').is_visible() and not pg.locator('#poText').is_visible()
        name=ev("Object.values(medRoom())[0].name"); pg.fill('#poName',name); pg.fill('#poDose','1 tab'); pg.fill('#poRoute','PO'); pg.fill('#poTimes','25:00'); pg.check('#poRB'); act('phoneGo'); res['a time such as 25:00 is refused']=pg.locator('#poTimes').count()==1
        pg.fill('#poTimes','20:00, 22:00'); act('phoneGo'); pg.wait_for_timeout(20); res['order times are today']=ev("P().orders.slice(-1)[0].med.times.join()")=='1200,1320'
        res['a telephone order can be scanned']=ev("()=>{const o=P().orders.slice(-1)[0];P().allergies=[];P().scan.band=true;docMed(o.id,1200);mdScan(Object.values(medRoom())[0].code);const k=P().scan.meds.includes(o.med.code);closeModal();return k}")
        # the shift report holds all of it
        ev("""()=>{const p=P();ui.tab='lda';p.lda.push({id:'zz',type:'Drain',site:'ZZSITE',size:'',inserted:now(),last:{t:now(),by:S.student,text:'x'},checks:[]});
          p.careplan.push({id:'zc',dx:'ZZDX',goal:'ZZGOAL',interventions:['ZZINT'],status:'',t:now(),by:S.student});p.handoff='ZZHAND';p.handoffs.push({t:now(),to:'ZZTO',text:'x'});L(p.id,'handoff','x');
          p.actions.push({key:'x',label:'ZZACT',t:now(),detail:'',result:'ZZRESULT'});p.glucose.push({t:1439,v:5,by:S.student,student:true},{t:1445,v:6,by:S.student,student:true});}""")
        rep=ev("reportHTML()"); res['report is complete']=all(x in rep for x in ('ZZSITE','ZZGOAL','ZZINT','ZZTO','ZZRESULT')); res['report PDF is made']=ev("buildReportPDF().pages")>0
        # the label search stays through a redraw
        ev("ACT.openLabels({dataset:{}})"); pg.fill('#labelFilter','zzzz'); res['label search: nothing found']=pg.locator('#labelNone').is_visible(); pg.fill('#labelFilter','insulin'); n=pg.locator('.medlabel:visible').count(); ev("render()"); res['label search stays']=pg.input_value('#labelFilter')=='insulin' and n>0 and pg.locator('.medlabel:visible').count()==n
        # the camera window holds the focus and gives it back
        ev("openChart(S.assigned[0],'mar')"); pg.click('#panel [data-camscan]'); pg.wait_for_timeout(60); res['camera window has the focus']=ev("document.activeElement.className.includes('cam-close')&&document.getElementById('app').inert"); pg.keyboard.press('Escape'); res['and gives it back']=ev("!!document.activeElement.dataset.camscan&&!document.getElementById('app').inert")
        # after the shift
        start(); ev("ACT.endGo()"); before=ev("debriefAll().map(r=>r.r)"); ev("openChart(S.assigned[0],'actions')"); pg.wait_for_timeout(20)
        res['chart is read only after the shift']=pg.locator('#panel [data-act=doAction]:not([disabled])').count()==0 and pg.locator('#panel .alertbox').count()>=1
        ev("()=>{const p=P();NURSING_ACTIONS&&Object.keys(NURSING_ACTIONS).forEach(k=>p.actions.push({key:k,label:k,t:now(),detail:'x'}));S.pts[p.id].vitals.push({...latestVitals(p),t:now(),student:true})}"); res['the debrief stays as it was']=ev("debriefAll().map(r=>r.r)")==before
        for t in ev("chartTabs(P()).map(t=>t[0])"):
            tab(t); left=ev("[...document.querySelectorAll('#panel input:not([disabled]),#panel select:not([disabled]),#panel textarea:not([disabled])')].length")
            if left: res['read only: '+t]=False
        res['no page errors']=not er
        wrong=[k for k,v in res.items() if v is not True]; bad+=len(wrong)
        print('%s: %d of %d pass%s'%(F,len(res)-len(wrong),len(res),'' if not wrong else '; FAULT: '+'; '.join(wrong)+(' '+er[0][:200] if er else ''))); pg.close()
    b.close()
sys.exit(1 if bad else 0)
