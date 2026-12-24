"""The verification line on the shift report: a genuine line must verify however it was copied (broken over lines, doubled or no-break spaces,
a name typed with two spaces), a changed line must not, and junk must not cause an error."""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids
from playwright.sync_api import sync_playwright
FILES,ONLY=files_and_ids(); B=serve(); random.seed(4); bad=0
NAMES=['Sam Lee','Élodie Marguerite O’Brien-Tremblay','Jean-François  de la Tour','  Wei\u00a0Zhang ','A|B\tC']
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        for name in NAMES:
            c=b.new_context(viewport={'width':390,'height':844}); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
            pg.goto(B+F); pg.wait_for_selector('#app *')
            pg.evaluate("n=>{const id=Object.keys(SCN)[0],u=(SCN[id].units||[]).find(k=>UNITS[k]);ACT.openUnit({dataset:{u}});document.getElementById('stuName').value=n;ACT.openBrief({dataset:{id}});ACT.startScenario({dataset:{id}});for(let i=0;i<10;i++){setClock(now()+5);tick();}ui.modal&&closeModal();ACT.endGo();ACT.openReport()}",name)
            pg.wait_for_timeout(200)
            shown=max([l.strip() for l in pg.evaluate("document.querySelector('.rp-ver').innerText").split('\n') if '|' in l],key=len)   # what a reader can copy from the page
            ok=lambda v: pg.evaluate("v=>{const f=parseVerification(v);return f?f.ok:null}",v)
            res={'as shown':ok(shown)}
            one=[ok(shown[:i]+nl+shown[i:]) for i in range(1,len(shown)) for nl in ('\n',' \r\n')]
            at_space=[ok(shown[:i]+nl+shown[i+1:]) for i,ch in enumerate(shown) if ch==' ' for nl in ('\n','\r\n  ','\u00a0','  ')]
            multi=[]
            for _ in range(200):
                cuts=sorted(random.sample(range(1,len(shown)),random.choice((2,3)))); s=shown
                for i in reversed(cuts): s=(s[:i]+'\n'+s[i+1:]) if s[i]==' ' and random.random()<.7 else (s[:i]+'\r\n'+s[i:])
                multi.append(ok(s))
            res['broken once']=all(x is True for x in one); res['space damaged']=all(x is True for x in at_space); res['broken 2 or 3 times']=all(x is True for x in multi)
            parts=shown.split('|'); t=parts[:]; t[1]='Pat Smith'; res['name changed is caught']=ok('|'.join(t)) is False
            t=parts[:]; t[5]=str(int(t[5])+3); res['entries changed is caught']=ok('|'.join(t)[:40]+'\n'+'|'.join(t)[40:]) is False
            res['junk is refused']=all(ok(x) is None for x in ('','\n\n','ORN1|a\n|b','x'*3000+'\n'*40,'<img src=x onerror=alert(1)>'))
            pg.evaluate("ACT.showVerify()"); pg.wait_for_selector('#verIn'); pg.locator('#verIn').fill(shown[:30]+'\n'+shown[30:]); pg.evaluate("ACT.verifyGo()"); pg.wait_for_timeout(100)
            res['the page says it matches']=pg.evaluate("(document.querySelector('#app .alertbox')||{innerText:''}).innerText.includes('✓')")
            res['no page errors']=not er
            wrong=[k for k,v in res.items() if v is not True]; bad+=len(wrong)
            print(F,repr(name),'ok' if not wrong else 'FAULT: %s'%wrong,'|',shown.split('|')[1])
            c.close()
    b.close()
print('verify: %d faults'%bad)
