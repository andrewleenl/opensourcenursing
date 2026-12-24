"""Two tabs on one shift, a browser that refuses to save, and a saved shift this version cannot open."""
import json
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids, AXE
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve()
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        print('==',F)
        c=b.new_context(viewport={'width':1180,'height':820}); A=c.new_page(); er=[]; A.on('pageerror',lambda e:er.append('A '+str(e)))
        A.goto(B+F); A.wait_for_selector('#app *'); sid=A.evaluate("Object.keys(SCN)[0]")
        START="([id])=>{const u=(SCN[id].units||[]).find(k=>UNITS[k]);ACT.openUnit({dataset:{u}});ui.name='Test Student';ACT.startScenario({dataset:{id}})}"
        print(' no warning at the start:',A.locator('#sysNote').count()==0)
        A.evaluate(START,[sid])
        # 1. two tabs
        Bp=c.new_page(); Bp.on('pageerror',lambda e:er.append('B '+str(e))); Bp.goto(B+F); Bp.wait_for_selector('table.census')
        print(' tab B opens the same shift:',Bp.evaluate("S.shiftId")==A.evaluate("S.shiftId"))
        pid=A.evaluate("S.assigned[0]")
        A.evaluate("p=>{openChart(p,'notes')}",pid); A.fill('#panel textarea >> nth=0','Note written in tab A'); A.locator('#panel [data-act="saveNote"]').first.click(); A.wait_for_timeout(300)
        nA=A.evaluate("S.log.length"); print(' tab B took up the note from tab A:',Bp.evaluate("S.log.length")==nA, '| notes in B:',Bp.evaluate("p=>S.pts[p].notes.filter(n=>/tab A/.test(JSON.stringify(n))).length",pid))
        # B goes to the background (pauses its own copy and saves), then A reloads: nothing is lost and the clock still runs in A
        Bp.evaluate("()=>{Object.defineProperty(document,'hidden',{get:()=>true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"); A.wait_for_timeout(300)
        print(' after B is hidden, clock in A running:',A.evaluate("S.clock.running"),'| saved copy has the note:',A.evaluate("JSON.parse(localStorage.getItem(KEY)).log.length")>=nA)
        A.reload(); A.wait_for_selector('#app *'); print(' after reloading A: log',A.evaluate("S.log.length"),'of',nA,'| running',A.evaluate("S.clock.running"))
        # a stale tab that saves an older copy is corrected
        Bp.evaluate("()=>{S.log.pop();S.log.pop();save()}"); A.wait_for_timeout(300); print(' stale save from B corrected: saved log',A.evaluate("JSON.parse(localStorage.getItem(KEY)).log.length"),'B now',Bp.evaluate("S.log.length"))
        # erase in A: B goes back to the floor directory
        A.evaluate("()=>{localStorage.removeItem(KEY);S=null;ui.view='start';render()}"); Bp.wait_for_timeout(300); print(' erased in A, B is on:',Bp.evaluate("ui.view"),'S',Bp.evaluate("S"))
        # A starts another simulation: B follows
        A.evaluate(START,[A.evaluate("Object.keys(SCN)[1]")]); Bp.wait_for_timeout(300); print(' new shift in A, B shows:',Bp.evaluate("ui.view"),Bp.evaluate("S&&S.scenario"))
        Bp.close()
        # 2. storage refuses to save
        A.evaluate("()=>{Storage.prototype._set=Storage.prototype.setItem;Storage.prototype.setItem=function(){throw new DOMException('full','QuotaExceededError')};L(null,'shift','test entry')}")
        print(' save refused: warning shown:',A.locator('#sysNote .alertbox').count(),'|',A.inner_text('#sysNote')[:110] if A.locator('#sysNote').count() else '')
        A.evaluate("()=>{L(null,'shift','again')}"); print('   still one warning:',A.locator('#sysNote .alertbox').count())
        A.evaluate("()=>{Storage.prototype.setItem=Storage.prototype._set;L(null,'shift','ok now')}"); print('   saving works again: warning gone:',A.evaluate("document.getElementById('sysNote').hidden"))
        # 3. a saved shift this version cannot open
        A.evaluate("()=>{for(const p of Object.values(S.pts)){ delete p.orders; delete p.vitals } save()}")
        er.clear(); A.reload(); A.wait_for_selector('#app *'); print(' broken shift: view',A.evaluate("ui.view"),'| message:',A.inner_text('#sysNote')[:80] if A.locator('#sysNote').count() else 'NONE','| set aside:',A.evaluate("!!localStorage.getItem(KEY+'-unopened')"),'| removed:',A.evaluate("localStorage.getItem(KEY)===null"),'| errors',er)
        A.evaluate(START,[sid]); print(' can start again:',A.evaluate("ui.view"))
        c.close()
    b.close()
