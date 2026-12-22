"""Test every reference in the built chapters: each DOI against its registry, each web link, and each year.

    python tools\\linkcheck.py            all chapters, about 5 minutes; writes reports\\links.json and reports\\links.md
    python tools\\linkcheck.py 4 13       only these chapters (the rest of the report is kept)

A DOI must exist, and its registered title and year must match the reference. A link is "dead" when the server says the
page is gone or the host does not exist, "refused" when the site turns away automated visits (open those by hand), and
"login" when it sits on a staff-only host. Standard library only.
"""
import collections, concurrent.futures as cf, difflib, glob, html, json, os, re, socket, sys, threading, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "reports"); EDITION_YEAR = 2026
UA = {"User-Agent": "Mozilla/5.0 (compatible; reference-checker/1.0)", "Accept": "text/html,application/pdf,*/*;q=0.8", "Accept-Language": "en-CA,en;q=0.9"}
PRIVATE = re.compile(r"//(extranet|intranet|staffnet|sharepoint)[.\w-]*|/login|signin", re.I)
gates = collections.defaultdict(lambda: threading.Semaphore(3))

def get(url, tries=2, head=0):
    host = urllib.parse.urlsplit(url).netloc
    with gates[host]:
        for k in range(tries):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
                    return r.status, r.geturl(), r.read(head or 4_000_000)
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 502, 503, 504) and k + 1 < tries: time.sleep(3); continue
                return e.code, url, b""
            except Exception as e:
                if k + 1 < tries: time.sleep(1.5); continue
                return type(getattr(e, "reason", e)).__name__ + ": " + str(getattr(e, "reason", e))[:80], url, b""

def refs(only):
    for f in sorted(glob.glob(os.path.join(HERE, "..", "..", "CNS*.html"))):
        n = int(re.search(r"CNS(\d+)_", f).group(1))
        if only and n not in only: continue
        D = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(f, encoding="utf-8").read(), re.S).group(1).replace("<\\/", "</"))
        page = next(p for p in D["pages"] if p["id"] == "references")["html"].split('id="figure-credits"')[0]
        for r in re.findall(r"<p>(.*?)</p>", page, re.S):
            yield n, html.unescape(re.sub(r"<[^>]+>", "", r)), [html.unescape(u) for u in re.findall(r'href="([^"]+)"', r)]

def norm(t): return re.sub(r"[^a-z0-9 ]", "", html.unescape(re.sub(r"<[^>]+>", "", t)).lower()).strip()

def doi(d, text):
    st, _, b = get("https://api.crossref.org/works/" + urllib.parse.quote(d, safe="/().;:-_"))
    if st == 200:
        m = json.loads(b)["message"]; title = " ".join(m.get("title") or []) + " " + " ".join(m.get("subtitle") or [])
        years = {x["date-parts"][0][0] for k in ("published-print", "published-online", "issued", "published") if (x := m.get(k)) and x["date-parts"][0][0]}
        a, t = norm(title), norm(text); words = [w for w in a.split() if len(w) > 3]
        share = sum(w in t.split() for w in words) / max(1, len(words))
        mine = re.search(r"\((\d{4})", text); notes = []
        if share < .75: notes.append("registered title: " + title.strip()[:140])
        if mine and years and int(mine.group(1)) not in years: notes.append(f"registered year {sorted(years)}, reference says {mine.group(1)}")
        return ("mismatch" if notes else "ok"), "; ".join(notes)
    st2, _, b = get("https://doi.org/api/handles/" + urllib.parse.quote(d, safe="/().;:-_"))
    if st2 == 200: return "ok", "registered outside Crossref"
    return ("dead" if st2 == 404 else "unknown"), f"Crossref {st}, doi.org {st2}"

def url(u):
    st, end, b = get(u, head=60000)
    if PRIVATE.search(u): return "login", "staff host" + (", opens without a login today" if st == 200 else f", {st}")
    if st == 200:
        low = b[:60000].decode("utf-8", "replace").lower(); ti = re.search(r"<title[^>]*>(.*?)</title>", low, re.S)
        if ti and re.search(r"page not found|not found|404|sign in|log in", ti.group(1)): return "dead", "page title: " + ti.group(1).strip()[:80]
        a, z = urllib.parse.urlsplit(u), urllib.parse.urlsplit(end)
        if z.path.strip("/") == "" and a.path.strip("/"): return "dead", "now goes to the home page"
        return ("redirect", end) if (a.netloc.replace("www.", ""), a.path.rstrip("/").lower()) != (z.netloc.replace("www.", ""), z.path.rstrip("/").lower()) else ("ok", "")
    if st in (404, 410): return "dead", f"HTTP {st}"
    if isinstance(st, int): return "refused", f"HTTP {st}"
    return ("dead" if "getaddrinfo" in st else "refused"), st

def main():
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]; R = list(refs(only))
    if not only:                                                     # chapter 0: the source of the laboratory values in Appendix E
        g = json.load(open(os.path.join(HERE, "..", "usual_values.json"), encoding="utf-8"))["reference"]; R.append((0, re.sub(r"<[^>]+>", "", g), re.findall(r'href="([^"]+)"', g)))
    os.makedirs(OUT, exist_ok=True)
    jobs = {}
    for n, t, us in R:
        for u in us:
            m = re.match(r"https?://(?:dx\.)?doi\.org/(.+)", u)
            jobs.setdefault(("doi", m.group(1), t) if m else ("url", u, ""), set()).add(n)
    with cf.ThreadPoolExecutor(24) as ex:
        res = dict(zip(jobs, ex.map(lambda j: doi(j[1], j[2]) if j[0] == "doi" else url(j[1]), jobs)))
    hand = os.path.join(HERE, "links_checked_by_hand.json")          # {"link or DOI": "why it is right"}: opened and confirmed by a person or in a browser
    hand = json.load(open(hand, encoding="utf-8")) if os.path.exists(hand) else {}
    for k in res:
        if k[1] in hand and res[k][0] != "ok": res[k] = ("ok", "checked by hand: " + hand[k[1]])
    rows = [{"ch": n, "kind": k[0], "link": k[1], "state": res[k][0], "note": res[k][1]} for k in jobs for n in sorted(jobs[k])]
    for n, t, us in R:
        y = re.search(r"\(((?:19|20)\d\d)", t)
        if y and int(y.group(1)) > EDITION_YEAR: rows.append({"ch": n, "kind": "year", "link": t[:110], "state": "late", "note": "dated after the edition"})
        if "(n.d." in t: rows.append({"ch": n, "kind": "year", "link": t[:140], "state": "undated", "note": us[0] if us else ""})
    p = os.path.join(OUT, "links.json")
    if only and os.path.exists(p): rows = [r for r in json.load(open(p, encoding="utf-8")) if r["ch"] not in only] + rows
    rows.sort(key=lambda r: (r["ch"], r["state"], r["link"])); json.dump(rows, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    c = collections.Counter(r["state"] for r in rows)
    with open(os.path.join(OUT, "links.md"), "w", encoding="utf-8") as f:
        f.write(f"# Reference and link report\n\nTested {time.strftime('%Y-%m-%d')}. " + ", ".join(f"{v} {k}" for k, v in c.most_common()) + ".\n")
        for s, h in (("dead", "Dead"), ("login", "Staff only"), ("late", "Dated after the edition"), ("mismatch", "DOI does not match the reference"), ("unknown", "Could not be tested"), ("refused", "Site refuses automated visits: open by hand"), ("redirect", "Moved"), ("undated", "No date")):
            part = [r for r in rows if r["state"] == s]
            if part: f.write(f"\n## {h} ({len(part)})\n\n" + "".join(f"- Ch {r['ch']}: {r['link']} ({r['note']})\n" for r in part))
    print(dict(c)); return sum(c[s] for s in ("dead", "login", "late", "mismatch"))

if __name__ == "__main__": sys.exit(1 if main() else 0)
