"""pm.py PMID|"search words" ... : PubMed abstracts through the NCBI E-utilities API"""
import json,re,sys,time,urllib.parse,urllib.request, urllib.error
B="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
sys.stdout.reconfigure(encoding="utf-8")
def g(u):
    for k in range(4):
        time.sleep(.4+2*k)
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"reference-lookup/1.0"}),timeout=20).read().decode("utf8","replace")
        except urllib.error.HTTPError as e:
            if e.code!=429 or k==3: raise
for a in sys.argv[1:]:
    ids=[a] if a.isdigit() else json.loads(g(B+"esearch.fcgi?db=pubmed&retmode=json&retmax=3&sort=relevance&term="+urllib.parse.quote(a)))["esearchresult"]["idlist"]
    print("#####",a,ids)
    if ids: 
        for rec in re.split(r"\n\n\n+",g(B+"efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id="+",".join(ids))):
            parts=[re.sub(r"\s+"," ",x) for x in rec.split("\n\n")]
            print("\n".join(x[:2200] for x in parts if not re.match(r"\s*(Author information|Collaborators|©|Copyright|Conflict|Comment)",x)))
