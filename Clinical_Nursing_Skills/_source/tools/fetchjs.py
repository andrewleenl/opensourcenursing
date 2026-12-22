"""fetchjs.py FOLDER name=url ... : read pages that need a browser (Edge), save visible text to FOLDER/name.txt"""
import pathlib, sys
from playwright.sync_api import sync_playwright
OUT=pathlib.Path(sys.argv.pop(1)); OUT.mkdir(parents=True,exist_ok=True)   # first argument: the folder to save in
with sync_playwright() as p:
    b=p.chromium.launch(channel="msedge"); ps=[]
    for a in sys.argv[1:]:
        n,u=a.split("=",1); pg=b.new_page()
        try: pg.goto(u,wait_until="commit",timeout=20000); ps.append((n,pg))
        except Exception as e: print("FAIL",n,str(e)[:100])
    for n,pg in ps:
        try: pg.wait_for_load_state("networkidle",timeout=9000)
        except Exception: pass
        t=pg.evaluate("document.body.innerText"); (OUT/f"{n}.txt").write_text(t,encoding="utf-8"); print("ok",n,len(t))
    b.close()
