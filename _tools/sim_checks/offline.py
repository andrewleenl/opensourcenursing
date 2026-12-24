"""Offline: a simulator opened once with internet must open again without it (the service worker, sw.js, keeps a copy)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, files_and_ids
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve(); bad=0
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',headless=True)   # service workers need the real browser, not WebKit's test build
    for F in FILES:
        c=b.new_context(viewport={'width':1180,'height':820}); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
        pg.goto(B+F); pg.wait_for_selector('#app *')
        pg.wait_for_function("navigator.serviceWorker.controller!==null",timeout=20000)
        pg.wait_for_timeout(1500)
        kept=pg.evaluate("async()=>{const out=[];for(const n of await caches.keys()){const c=await caches.open(n);for(const r of await c.keys())out.push(new URL(r.url).pathname)}return out}")
        pg.evaluate("()=>{const id=Object.keys(SCN)[0],u=(SCN[id].units||[]).find(k=>UNITS[k]);ACT.openUnit({dataset:{u}});ui.name='Offline Student';ACT.startScenario({dataset:{id}});openChart(S.assigned[0],'notes')}")
        shift=pg.evaluate("S.shiftId")
        c.set_offline(True)
        try:
            pg.reload(); pg.wait_for_selector('#app *',timeout=8000); title=pg.title(); ok=pg.evaluate("typeof SCN==='object'&&Object.keys(SCN).length>0")
            same=pg.evaluate("!!S&&S.shiftId")==shift and pg.evaluate("S.student")=='Offline Student'
        except Exception as e: title=pg.title(); ok=same=False
        if not (ok and same): bad+=1
        print(F,'| opens offline after one visit:',ok,'| the shift is still there:',same,'| title:',title[:50],'| kept:',[k for k in kept if k.strip('/') in ('ehrsim','loyalist','ehrsim-fr')],er[:1])
        c.close()
    b.close()
print('offline: %d faults'%bad)
