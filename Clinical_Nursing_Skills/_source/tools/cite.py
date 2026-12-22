"""cite.py "title or doi" ... : print the Crossref record as an APA 7 reference (verify before use)"""
import time, concurrent.futures as cf, html, json, re, sys, urllib.parse, urllib.request, urllib.error
def g(u):
    for w in (2,5,10):
        try: return g1(u)
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(w)
    return g1(u)
def g1(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"reference-lookup/1.0"}),timeout=20).read())["message"]
def apa(m):
    A=m.get("author",[]); 
    def n(a): 
        if "family" not in a: return a.get("name","")
        return a["family"]+", "+" ".join("-".join(q[0]+"." for q in p.split("-") if q) for p in re.split(r"[ .]+",a.get("given","")) if p)
    N=[n(a) for a in A]; s=", ".join(N[:-1])+(", &amp; " if len(N)>1 else "")+N[-1] if N else "?"
    if len(N)>20: s=", ".join(N[:19])+", . . . "+N[-1]
    y=(m.get("published-print") or m.get("published") or m.get("issued"))["date-parts"][0][0]
    t=html.unescape((m.get("title") or ["?"])[0]); j=html.unescape((m.get("container-title") or ["?"])[0]); v=m.get("volume",""); i=m.get("issue"); p=m.get("page") or ("Article "+m["article-number"] if m.get("article-number") else "")
    d="https://doi.org/"+m["DOI"]
    return f"{s} ({y}). {t}. <em>{j}, {v}</em>{'('+i+')' if i else ''}, {p.replace('-','–')}. {d}  [{m.get('type')}]{' RETRACTED/UPDATED '+str(m.get('update-to')) if m.get('update-to') else ''}"
def one(q):
    try:
        if re.match(r"10\.\d+/",q): return "= "+apa(g("https://api.crossref.org/works/"+urllib.parse.quote(q)))
        r=g("https://api.crossref.org/works?rows=2&query.bibliographic="+urllib.parse.quote(q))["items"]; return f"? {q}\n   "+"\n   ".join(apa(m) for m in r)
    except Exception as e: return f"FAIL {q}: {e}"
with cf.ThreadPoolExecutor(2) as ex:
    for r in ex.map(one,sys.argv[1:]): print(r)
