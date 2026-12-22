import sys,pathlib
from playwright.sync_api import sync_playwright
out=sys.argv[1]; fs=sys.argv[2:]
h="<body style='margin:8px;display:grid;grid-template-columns:1fr 1fr;gap:10px;background:#ccc'>"+"".join(f"<img src='{pathlib.Path(f).resolve().as_uri()}' style='width:100%'>" for f in fs)
t=pathlib.Path(out).with_suffix(".html"); t.write_text(h,encoding="utf8")
with sync_playwright() as p:
    b=p.chromium.launch(channel="msedge"); g=b.new_page(viewport={"width":1900,"height":900}); g.goto(t.resolve().as_uri()); g.screenshot(path=out,full_page=True); b.close()
