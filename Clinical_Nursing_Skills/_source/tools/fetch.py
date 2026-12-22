"""fetch.py FOLDER name=url ... : download pages/PDFs in parallel to FOLDER/name.{bin,txt}"""
import concurrent.futures as cf, html, io, pathlib, re, sys, urllib.request
OUT=pathlib.Path(sys.argv.pop(1)); OUT.mkdir(parents=True,exist_ok=True)   # first argument: the folder to save in
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
def ex_(p):
    try: return p.extract_text() or ""
    except Exception: return "[unreadable page]"
def one(a):
    n,u=a.split("=",1)
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA,"Accept":"*/*","Accept-Language":"en-CA,en"}),timeout=20); d=r.read()
    except Exception as e: return f"FAIL {n}: {e}"
    if d[:5]==b"%PDF-":
        import pymupdf as fitz
        R=fitz.open(stream=d,filetype="pdf"); t="\n".join(f"[p{i+1}]\n"+p.get_text() for i,p in enumerate(R))
    else:
        t=d.decode("utf-8","replace"); t=re.sub(r"<(script|style|nav|svg).*?</\1>"," ",t,flags=re.S|re.I)
        t=re.sub(r"</(p|li|h\d|tr|div|td)>|<br[^>]*>","\n",t); t=html.unescape(re.sub(r"<[^>]+>"," ",t)); t=re.sub(r"[ \t]+"," ",t); t=re.sub(r"\n\s*\n+","\n",t)
    (OUT/f"{n}.txt").write_text(t,encoding="utf-8"); return f"ok {n}: {len(t)} chars"
with cf.ThreadPoolExecutor(8) as ex:
    for r in ex.map(one,sys.argv[1:]): print(r)
