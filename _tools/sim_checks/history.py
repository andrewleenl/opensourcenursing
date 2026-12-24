"""The browser's Back and Forward buttons: a random walk through a shift with Back and Forward pressed along the way.
Looks for page errors, an empty screen, a window left open behind the page, and Back leaving the simulator before the floor directory."""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve(); bad=0
STATE="({view:ui.view,pid:ui.pid,tab:ui.tab,modal:!!ui.modal,modalShown:!!document.querySelector('#modalRoot .modal'),inert:document.getElementById('app').inert,empty:document.getElementById('app').children.length===0,shift:!!S,url:location.pathname+location.hash,h:history.length})"
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        faults=[]; steps=0
        for seed in range(6):
            rnd=random.Random(seed); c=b.new_context(viewport={'width':1180,'height':820}); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
            pg.goto('about:blank'); pg.goto(B+F); pg.wait_for_selector('#app *')
            ids=pg.evaluate("Object.keys(SCN)"); sid=(ONLY or ids)[seed%len(ONLY or ids)]
            pg.evaluate("id=>{const u=(SCN[id].units||[]).find(k=>UNITS[k]);ACT.openUnit({dataset:{u}})}",sid); pg.wait_for_timeout(30)
            pg.locator('#stuName').fill('Back Button'); pg.locator('[data-act="openBrief"][data-id="%s"]'%sid).first.click(); pg.wait_for_timeout(30)
            pg.locator('[data-act="startScenario"]').first.click(); pg.wait_for_timeout(50)
            trail=[]
            for step in range(45):
                steps+=1; r=rnd.random(); st=pg.evaluate(STATE)
                try:
                    if r<.22 and st['h']>2: act='back'; pg.go_back(wait_until='commit',timeout=3000)
                    elif r<.30: act='forward'; pg.go_forward(wait_until='commit',timeout=3000)
                    else:
                        btns=pg.locator('#modalRoot .modal button:visible, #modalRoot .modal [data-act]:visible') if st['modalShown'] else pg.locator('#app [data-act]:visible, .appbar [data-act]:visible, #noticeBar [data-act]:visible')
                        n=btns.count()
                        if not n: act='(nothing to press)'
                        else:
                            el=btns.nth(rnd.randrange(n)); act='press '+(el.get_attribute('data-act') or el.inner_text()[:20] or '?')
                            if (el.get_attribute('data-act') or '') in ('printReport','printLabels','reportPdf','saveLabelsPdf','resetAsk','resetYes','homeLink'): act+=' (skipped)'
                            elif el.evaluate("e=>e.tagName==='A'&&!e.dataset.act"): act+=' (link, skipped)'
                            else: el.click(timeout=2000)
                except Exception as e: act+=' !'+str(e).split('\n')[0][:60]
                pg.wait_for_timeout(40)
                if 'about:blank' in pg.url: trail.append(act); faults.append('seed %d %s: Back left the simulator after %s'%(seed,sid,trail[-4:])); break
                now=pg.evaluate(STATE); trail.append(act)
                why=[]
                if now['empty']: why.append('empty screen')
                if now['modal']!=now['modalShown']: why.append('window state and screen disagree (ui.modal %s, shown %s)'%(now['modal'],now['modalShown']))
                if now['inert'] and not now['modalShown']: why.append('page left unreachable with no window open')
                if now['view'] in ('chart','census','debrief','report') and not now['shift']: why.append('a shift screen with no shift')
                if er: why.append('page error '+er[-1][:90]); er.clear()
                if why: faults.append('seed %d %s after %s: %s'%(seed,sid,trail[-3:],'; '.join(why)))
            c.close()
        bad+=len(faults); print('%s: %d steps, %d faults'%(F,steps,len(faults)))
        for f in faults[:8]: print('   ',f)
    b.close()
print('history: %d faults'%bad)
