"""A handheld scanner types its code fast and ends with Enter. This plays those keys with the focus in different places and checks that the
code is read as a scan, that the Enter never presses a button, and that typing at a person's speed is left alone."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve(); bad=0
AF="(e=>e?(e.id?'#'+e.id:e.tagName.toLowerCase()+(e.dataset&&e.dataset.act?'[act='+e.dataset.act+']':'')):'none')(document.activeElement)"
def check(name,ok,detail=''):
    global bad
    if not ok: bad+=1
    print('   %s %s %s'%('ok  ' if ok else 'FAULT',name,detail if not ok else ''))
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        for touch in (True,False):
            c=b.new_context(viewport={'width':1180,'height':820},has_touch=touch,is_mobile=touch); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
            pg.goto(B+F); pg.wait_for_selector('#app *')
            info=pg.evaluate("()=>{const id=Object.keys(SCN)[0],u=(SCN[id].units||[]).find(k=>UNITS[k]);ACT.openUnit({dataset:{u}});ui.name='Test Student';ACT.startScenario({dataset:{id}});const p=S.pts[S.assigned[0]];openChart(p.id,'mar');const b=document.querySelector('#panel [data-act=docMed]');const o=p.orders.find(x=>x.id===b.dataset.id);return {mrn:p.mrn,code:o.med.code}}")
            band='PT'+info['mrn']; med=info['code']
            def scan(code,delay=8): pg.keyboard.type(code,delay=delay); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
            st=lambda: pg.evaluate("({band:P().scan.band,meds:P().scan.meds.length,modal:!!ui.modal,given:S.log.filter(x=>!/scan|Scann|balay/i.test(JSON.stringify(x))).length,toast:document.getElementById('toast').hidden?'':document.getElementById('toast').textContent,tab:ui.tab})")
            print('==',F,'touch screen' if touch else 'mouse and keyboard')
            given0=st()['given']
            scan(band); s=st(); check('MAR open, nothing selected: the wristband is read',s['band'] and not s['modal'],s)
            pg.evaluate("P().scan.band=false;render()")
            pg.locator('#panel [data-act="docMed"]').first.focus(); scan(band); s=st(); check('focus on a due time: the wristband is read and the dose window does not open',s['band'] and not s['modal'],s)
            pg.evaluate("P().scan.band=false;render()")
            pg.locator('#panel [data-act="docMed"]').first.click(); pg.wait_for_selector('#mdScanIn'); pg.wait_for_timeout(120)
            scan(band); scan(med); s=st(); check('dose window, focus in the scan box: both are read',s['band'] and s['meds']==1 and s['modal'],s)
            pg.evaluate("P().scan.band=false;P().scan.meds=[];closeModal()"); pg.locator('#panel [data-act="docMed"]').first.click(); pg.wait_for_selector('#mdScanIn'); pg.wait_for_timeout(120)
            pg.evaluate("document.getElementById('toast').hidden=true"); given0=st()['given']; pg.locator('.modal footer button').last.focus(); scan(band); s=st(); check('dose window, focus on Document: the wristband is read and nothing is filed',s['band'] and s['modal'] and s['given']==given0 and not s['toast'],s)
            pg.locator('.modal footer button').last.focus(); scan(med); s=st(); check('dose window, focus on Document: the medication is read and nothing is filed',s['meds']==1 and s['modal'] and s['given']==given0 and not s['toast'],s)
            pg.locator('.modal footer button').first.focus(); scan(med.lower()); s=st(); check('focus on Cancel: the window stays open',s['modal'],s)
            # a person: slow keys with the focus on a button, then Enter, presses the button as before
            pg.locator('.modal footer button').first.focus(); pg.keyboard.type('RXABC',delay=140); pg.keyboard.press('Enter'); pg.wait_for_timeout(200); s=st(); check('slow typing then Enter on Cancel still presses Cancel',not s['modal'],s)
            # Enter and Space on a button still work
            pg.locator('#panel [data-act="docMed"]').first.focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(200); s=st(); check('Enter on a due time still opens the dose window',s['modal'],s)
            pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
            # typing in a text box is untouched, however fast
            pg.evaluate("openChart(S.assigned[0],'notes')"); ta=pg.locator('#panel textarea').first; ta.focus(); pg.keyboard.type('PT123456 fast note',delay=5); pg.keyboard.press('Enter'); pg.keyboard.type('line two',delay=5)
            v=ta.input_value(); check('fast typing in a note box stays in the note','PT123456 fast note\nline two'==v,repr(v))
            # a drop-down list with the focus takes letters as a choice: after a scan it says what it said before
            pg.evaluate("openChart(S.assigned[0],'flow')"); pg.wait_for_timeout(100)
            lists=pg.evaluate("[...document.querySelectorAll('#panel select')].map((e,i)=>({i,v:e.value,opts:[...e.options].map(o=>o.text.trim()[0]||'').join('')}))")
            hit=[l for l in lists if any(ch in l['opts'].upper() for ch in 'PR')]
            for l in hit[:3]:
                loc=pg.locator('#panel select').nth(l['i']); loc.focus(); before=loc.input_value(); scan(med); scan(band)
                check('scan with the focus on a drop-down list leaves its choice alone',pg.locator('#panel select').nth(l['i']).input_value()==before,(before,pg.locator('#panel select').nth(l['i']).input_value()))
            if not hit: print('   (no drop-down list here starts with P or R)')
            # away from the MAR a scan gives a message and presses nothing
            pg.evaluate("document.activeElement.blur()"); pg.locator('#panel button').first.focus(); before=pg.evaluate("ui.tab+'|'+!!ui.modal"); scan(band); s=st(); check('scan on another tab: a message, and no button pressed',bool(s['toast']) and before==s['tab']+'|'+str(s['modal']).lower(),s)
            # a code that is not known
            pg.evaluate("openChart(S.assigned[0],'mar')"); pg.wait_for_timeout(100); scan('RXNOTREAL9'); s=st(); check('an unknown code opens the "not recognized" window',s['modal'],s)
            scan(band); s2=st(); check('a scan while that window is open does not press its button',s2['modal'] and bool(s2['toast']),s2)
            check('no page errors',not er,er[:2]); c.close()
    b.close()
print('scanner: %d faults'%bad)
