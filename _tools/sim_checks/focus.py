"""Where the keyboard focus goes after each action, and that a window keeps the focus inside it. One file per run."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids, AXE
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); F=FILES[0]; B=serve()
A="(()=>{const e=document.activeElement;return e?e.tagName+(e.id?'#'+e.id:'')+(e.dataset&&e.dataset.act?'['+e.dataset.act+(e.dataset.tab?' '+e.dataset.tab:'')+']':'')+' '+(e.innerText||'').slice(0,25).replace(/\\s+/g,' '):'none'})()"
with sync_playwright() as p:
    b=launch(p); pg=b.new_page(viewport={'width':1180,'height':820}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
    pg.goto(B+F); pg.wait_for_selector('#app *')
    pg.focus('[data-act="openUnit"]'); pg.keyboard.press('Enter'); print('after opening a unit:',pg.evaluate(A),'| scrollY',pg.evaluate('scrollY'))
    pg.fill('#stuName','Test Student'); pg.focus('[data-act="openBrief"] >> nth=1'); pg.keyboard.press('Enter'); print('after opening directions:',pg.evaluate(A))
    pg.focus('[data-act="startScenario"]'); pg.keyboard.press('Enter'); pg.wait_for_timeout(200); print('after start:',pg.evaluate(A), pg.evaluate("ui.view"), 'modal',pg.evaluate("!!ui.modal"))
    if pg.evaluate("!!ui.modal"): print('  modal:',pg.inner_text('#modalRoot')[:200].replace('\n',' / ')); pg.keyboard.press('Escape'); pg.wait_for_timeout(100); print('  after Escape:',pg.evaluate(A))
    row=pg.locator('button[data-act="openChart"]').first; row.focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(100); print('after opening chart:',pg.evaluate(A),pg.evaluate("ui.view"),'scrollY',pg.evaluate('scrollY'))
    pg.focus('[data-act="tab"][data-tab="mar"]'); pg.keyboard.press('Enter'); pg.wait_for_timeout(100); print('after MAR tab:',pg.evaluate(A))
    acts=pg.evaluate("[...new Set([...document.querySelectorAll('#panel [data-act]')].map(e=>e.dataset.act))]"); print('MAR acts:',acts)
    btn=pg.locator('#panel [data-act="doc"], #panel [data-act="docMed"], #panel [data-act="mdOpen"]').first
    if btn.count():
        btn.focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(150); print('window open, focus:',pg.evaluate(A),'| page behind inert:',pg.evaluate("document.getElementById('app').inert"))
        out=set()
        for i in range(40):
            pg.keyboard.press('Tab'); out.add(pg.evaluate("document.getElementById('modalRoot').contains(document.activeElement)||document.activeElement===document.body"))
        print('  focus stays in the window while tabbing:',out)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(100); print('  after Escape focus:',pg.evaluate(A),'| inert',pg.evaluate("document.getElementById('app').inert"))
    # a redraw by the clock while the focus is in an empty box keeps the focus there
    pg.focus('[data-act="tab"][data-tab="flow"]'); pg.keyboard.press('Enter'); pg.wait_for_timeout(100); print('after Vitals tab:',pg.evaluate(A))
    box=pg.locator('#panel input.input').first; box.focus(); pg.evaluate("render()"); print('after a redraw with the focus in a box:',pg.evaluate(A))
    # touch browsers (Safari) do not focus a button when it is tapped: the tapped button is still found
    pg.evaluate("document.activeElement.blur()"); pg.evaluate("document.querySelector('[data-act=\"tab\"][data-tab=\"orders\"]').dispatchEvent(new MouseEvent('click',{bubbles:true}))"); print('after a tap that gave no focus:',pg.evaluate(A))
    pg.evaluate("document.activeElement.blur()"); pg.evaluate("document.querySelector('[data-act=\"census\"].back, .banner [data-act=\"census\"]').dispatchEvent(new MouseEvent('click',{bubbles:true}))"); print('back to the unit:',pg.evaluate(A),pg.evaluate("ui.view"))
    pg.evaluate("document.activeElement.blur()"); pg.evaluate("tick()"); pg.evaluate("render()"); print('redraw with no focus anywhere leaves it alone:',pg.evaluate(A))
    print(er); b.close()
