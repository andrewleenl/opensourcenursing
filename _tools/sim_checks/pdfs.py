"""The shift report and the wristband labels still come out as real PDFs that open, with the right text and page count."""
import io
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from simlib import serve, launch, files_and_ids, AXE
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
FILES,ONLY=files_and_ids(); B=serve()
with sync_playwright() as p:
    b=launch(p)
    for F in FILES:
        c=b.new_context(viewport={'width':1180,'height':820},accept_downloads=True); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
        pg.goto(B+F); pg.wait_for_selector('#app *'); sid=pg.evaluate("Object.keys(SCN)[4]")
        pg.evaluate("([id])=>{const u=(SCN[id].units||[]).find(k=>UNITS[k]);ACT.openUnit({dataset:{u}});ui.name='Élodie Test-Student';ACT.startScenario({dataset:{id}});for(let i=0;i<8;i++){setClock(now()+10);tick();}}",[sid])
        pg.evaluate("()=>{openChart(S.assigned[0],'notes')}"); pg.fill('#panel textarea >> nth=0','Assessed the patient. Notified the prescriber by SBAR — “awaiting orders”. Température 37,2 °C.'); pg.locator('#panel [data-act="saveNote"]').first.click()
        pg.evaluate("ACT.openReport()")
        with pg.expect_download(timeout=20000) as d: pg.locator('[data-act="reportPdf"]').first.click()
        data=open(d.value.path(),'rb').read(); r=PdfReader(io.BytesIO(data)); txt=' '.join((pg_.extract_text() or '') for pg_ in r.pages)
        print(F,'report:',d.value.suggested_filename,len(data),'bytes,',len(r.pages),'pages | name in it:','Test-Student' in txt,'| note in it:','awaiting orders' in txt,'| verification line:','ORN1' in txt or 'Verif' in txt or 'érif' in txt)
        pg.evaluate("ui.view='census';render();ACT.openLabels({dataset:{}})"); pg.wait_for_timeout(100)
        with pg.expect_download(timeout=20000) as d: pg.locator('[data-act="saveLabelsPdf"]').first.click()
        data=open(d.value.path(),'rb').read(); r=PdfReader(io.BytesIO(data)); txt=' '.join((pg_.extract_text() or '') for pg_ in r.pages)
        mrn=pg.evaluate("S.pts[S.assigned[0]].mrn"); print('   labels:',d.value.suggested_filename,len(data),'bytes,',len(r.pages),'pages | MRN in it:',mrn in txt,'| errors',er)
        c.close()
    b.close()
