"""What the back of the book holds, worked out from the built chapters: the skills from A to Z, the glossary, the
abbreviations, the usual values, the competency crosswalk and the index. The online reference page (make_contents.py),
the PDF (_tools/skills_pdf) and the checklists all use this file, so they cannot drift apart from the chapters."""
import collections, glob, html, json, os, re, unicodedata
import common

HERE = os.path.dirname(os.path.abspath(__file__))
# tables that the "Usual values" appendix repeats from the chapters: (chapter, words that start the caption after its number)
VALUES = [(5, "Usual resting values"), (5, "Comparing temperature routes"), (20, "Systolic blood pressure by age")]
# extra index entries: {"entry": "words to look for (a pattern)"}; the glossary terms and abbreviations are added to these
EXTRA = json.load(open(os.path.join(HERE, "index_terms.json"), encoding="utf-8")) if os.path.exists(os.path.join(HERE, "index_terms.json")) else {}

def plain(h): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()
def az(t): return re.sub(r"^[^a-z0-9]+", "", unicodedata.normalize("NFKD", plain(t)).encode("ascii", "ignore").decode().lower())

def chapters():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "..", "CNS*.html"))):
        t = open(f, encoding="utf-8").read()
        d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', t, re.S).group(1).replace("<\\/", "</"))
        d["file"], d["n"] = os.path.basename(f), int(d["meta"]["chapter"]); out.append(d)
    return out

def skills(chs):
    """(number, name, chapter, page id), in alphabetical order."""
    rows = []
    for d in chs:
        for p in d["pages"]:
            m = re.match(r"(\d+\.\d+) (.+)", p["title"])
            if m: rows.append((m.group(1), m.group(2), d, p["id"]))
    return sorted(rows, key=lambda r: az(r[1]))

STOP = set("a an and are as at be by for from in into is it its of on or that the their this to used when which with not than then through who".split())

def glossary(chs):
    """(term, [(definition, [chapter numbers]), ...]). Chapters that say the same thing share one entry, with the fullest
    wording; a term with a second meaning (aspiration of food, aspiration with a syringe) keeps both."""
    got = {}
    for d in chs:
        for t in d["terms"]:
            k = az(re.sub(r"\s*\(.*?\)", "", t["t"])); g = got.setdefault(k, [t["t"], []])
            if len(plain(t["t"])) > len(plain(g[0])): g[0] = t["t"]
            new = set(re.findall(r"[a-z]{3,}", plain(t["d"]).lower())) - STOP
            for m in g[1]:
                old = set(re.findall(r"[a-z]{3,}", plain(m[0]).lower())) - STOP
                if len(new & old) / max(1, min(len(new), len(old))) >= .3:
                    if len(plain(t["d"])) > len(plain(m[0])): m[0] = t["d"]
                    if d["n"] not in m[1]: m[1].append(d["n"])
                    break
            else: g[1].append([t["d"], [d["n"]]])
    def up(t): return t if re.match(r"[a-z][A-Z]", t) else t[:1].upper() + t[1:]                      # not pH or eMAR
    def whole(t): return up(t.strip()) + ("" if plain(t).endswith((".", "!", "?")) else ".")
    return [(up(got[k][0]), [(whole(d), c) for d, c in got[k][1]]) for k in sorted(got)]

def abbreviations(chs):
    text = " ".join(plain(p.get("html", "") + " " + p.get("case", "")) for d in chs for p in d["pages"] if p["id"] != "references")
    A = json.load(open(os.path.join(HERE, "abbreviations.json"), encoding="utf-8"))
    return [(a, w) for a, w in sorted(A.items(), key=lambda x: az(x[0])) if re.search(r"(?<!\w)" + re.escape(a) + r"s?(?!\w)", text)]

def values(chs):
    """The tables of usual values, as they stand in the chapters: (chapter, page id, table html, note html)."""
    out = []
    for n, words in VALUES:
        d = next(x for x in chs if x["n"] == n)
        for p in d["pages"]:
            for m in re.finditer(r'<div class="tbl"><table[^>]*>\s*<caption>(Table \d+\.\d+) (.*?)</caption>.*?</table></div>(?:\s*<p class="small">.*?</p>)?', p.get("html", ""), re.S):
                if plain(m.group(2)).startswith(words): out.append((n, p["id"], m.group(0)))
    assert len(out) == len(VALUES), "a table of usual values was not found: check VALUES in backmatter.py"
    return out

GATHERED = json.load(open(os.path.join(HERE, "usual_values.json"), encoding="utf-8"))

def section_text(chs):
    """{"20.5": the words of the section, with its figure descriptions}"""
    out = {}
    for n, _, d, pid in skills(chs):
        h = next(p["html"] for p in d["pages"] if p["id"] == pid)
        out[n] = plain(re.sub(r'<img[^>]*?alt="([^"]*)"[^>]*>', r" \1 ", h))
    return out

def gathered(chs, where):
    """The tables that gather values from several sections. where("20.5") writes the link to a section."""
    out = []
    for t in GATHERED["tables"]:
        head = t["head"] + (["Section"] if t["head"][-1] != "Section" else [])
        body = "".join("<tr>" + "".join(("<th scope='row'>%s</th>" if i == 0 else "<td>%s</td>") % c for i, c in enumerate(r["c"])) + "<td>%s</td></tr>" % "<br>".join(where(s) for s in r["s"]) for r in t["rows"])
        out.append('<div class="tbl"><table class="gathered"><caption>%s</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div><p class="small">%s</p>'
                   % (t["caption"], "".join('<th scope="col">%s</th>' % h for h in head), body, t["note"]) + ('<p class="small">%s</p>' % GATHERED["reference"] if t.get("lab") else ""))
    return out

def gathered_gaps(chs):
    """Rows of Appendix E that their sections no longer say."""
    text, bad = section_text(chs), []
    for t in GATHERED["tables"]:
        for r in t["rows"]:
            for f in r["find"]:
                hits = [bool(re.search(f, text.get(s, ""))) for s in r["s"]]
                if not (all(hits) if r.get("each") else any(hits)): bad.append("Appendix E, %s, '%s': Section %s does not say '%s'" % (t["caption"], plain(r["c"][0]), ", ".join(s for s, h in zip(r["s"], hits) if not h), f))
    return bad

def crosswalk():
    """{"rn": [(competency, ["1.2", ...])], "rpn": [...]}: outcome 2 of chapter 1 is written 1.2"""
    rn, rpn = collections.defaultdict(list), collections.defaultdict(list)
    for ch, rows in common.COMPETENCIES["chapters"].items():
        for i, r in enumerate(rows, 1):
            for part in r["rn"].split(";"):
                m = re.match(r"\s*([A-Za-z ]+?)\s+([\d., ]+)$", part)
                for c in re.findall(r"\d+\.\d+", part): rn[(m.group(1) if m else "", c)].append((int(ch), i))
            for c in re.findall(r"\d+", r["rpn"]): rpn[int(c)].append((int(ch), i))
    return {"rn": sorted(rn.items(), key=lambda x: [int(v) for v in x[0][1].split(".")]), "rpn": sorted(rpn.items())}

ROLES = dict(zip("123456789", "Clinician Professional Communicator Collaborator Coordinator Leader Advocate Educator Scholar".split()))
NOT_HERE = ("No learning outcome in this book meets the competencies below, so a program has to teach and assess them in full somewhere else. Some of them, such as giving care without judgment, "
            "run through every chapter without an outcome of their own. The book teaches parts of others: delegation in Section 1.4, social media in Section 1.5, going home in Section 1.6, and medical assistance in dying in Section 20.8.")
# Andrew approves this wording (punch list 3.3). Source: CNO, Academic Reference Group newsletter, October 2026.
REVISION = ("The national entry-level competencies for RNs and RPNs were revised in 2026. The College of Nurses of Ontario says that the revised versions take effect in Ontario in September 2027. "
            "The outcomes in this edition are mapped to the versions in effect now: the 2019 list for RNs and the 2023 list for RPNs. In the revised RPN list the competencies are grouped by role, as they are for RNs, so the RPN numbers will change.")
def not_addressed():
    """The competencies that no outcome meets, in short paraphrase: {"rn": [("Clinician 1.15", "..."), ...], "rpn": [("6", "..."), ...]}"""
    n = common.COMPETENCIES["not_addressed"]
    return {"rn": [(ROLES[k[0]] + " " + k, v) for k, v in n["rn"].items()], "rpn": list(n["rpn"].items())}

NAMES = re.compile(r"^(?:Braden|Bromage|Morse|Glasgow|Korotkoff|Sims|Fowler|Trendelenburg|Foley|Jackson|Hemovac|Penrose|Yankauer|Allen|Homans|Huber|Bristol|Heimlich|Canadian|Ontario|Indigenous|Two-Spirit|Confusion Assessment|International Dysphagia|College|Wong|Cheyne|Kussmaul|Biot|Apgar|Haldane|French|Levine|Rh |Venturi|Anti-HBs)")

def index_terms(chs):
    """{entry: pattern}. Glossary terms and extra topics. Entries start with a small letter unless they are names."""
    out = {}
    for t, _ in glossary(chs):
        name = re.sub(r"\s*\(.*?\)", "", plain(t)); entry = name
        if not NAMES.match(name) and not re.match(r"\S*[A-Z0-9].*[A-Z0-9]", name.split()[0]): entry = name[0].lower() + name[1:]
        if not any(entry.rstrip("s") == k.rstrip("s") for k in EXTRA): out[entry] = r"\b" + re.escape(name) + r"(?:s|es)?\b"
    for k, v in EXTRA.items(): out[k] = v or r"\b" + re.escape(k) + r"(?:s|es)?\b"
    for names in INDEX_SKILLS["skills"].values():
        for k in names: out.setdefault(k, None)       # an entry that points only to the section that teaches the skill
    return out

INDEX_SKILLS = json.load(open(os.path.join(HERE, "index_skills.json"), encoding="utf-8"))
def index_skills(chs):
    """[(entry, chapter, page id)]: the section that teaches each skill, for the bold numbers in the index."""
    return [(k, d["n"], pid) for num, _, d, pid in skills(chs) for k in INDEX_SKILLS["skills"].get(num, [])]

def index_see(): return INDEX_SKILLS["see"]

def index_gaps(chs):
    """What the index leaves out, or points to wrongly."""
    terms, bad = index_terms(chs), []
    bad += ["skill %s has no index entry" % n for n, *_ in skills(chs) if not INDEX_SKILLS["skills"].get(n)]
    bad += ["index: '%s' says see '%s', which is not an entry" % (k, v) for k, L in index_see().items() for v in L if v not in terms]
    bad += ["index: '%s' is both an entry and a 'see' line" % k for k in index_see() if k in terms]
    text = " ".join(plain(p.get("html", "") + " " + p.get("case", "")) for d in chs for p in d["pages"] if p["id"] not in ("references", "outcomes", "summary"))
    for k, p in terms.items():                        # a key term may be defined in the glossary and not used again, so only the added entries count
        if k in EXTRA and p and not re.search(p, text, 0 if re.search("[A-Z]{2}", k) else re.I): bad.append("index: nothing in the book matches '%s'" % k)
    return bad
