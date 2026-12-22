"""Check a built Clinical Nursing Skills chapter before handing it over.

    python Clinical_Nursing_Skills\\_source\\check_chapter.py Clinical_Nursing_Skills\\CNS13_Injections.html

Checks: leftover placeholders, duplicate ids, broken in-page links, figures (alt text, file on disk,
credit line), in-text citations against the reference list (both ways), the parts of every skill page, the evidence
behind every critical step, house style, and the questions (numbering, one or more for every skill, answer-key cues).
check_book.py adds the checks that need the whole book.
Prints PROBLEM lines and exits with 1 if there are any. Standard library only.
"""
import collections, html, importlib, json, os, re, sys
import evidence, qtypes, step_rules

def txt_all(h): return html.unescape(re.sub(r"<[^>]+>", " ", h))

def _strings(v):
    """Every piece of text inside a question or a key term."""
    if isinstance(v, str): return [v]
    if isinstance(v, dict): v = list(v.values())
    return [x for y in v for x in _strings(y)] if isinstance(v, (list, tuple)) else []

def main(path):
    s = open(path, encoding="utf-8").read()
    D = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', s, re.S).group(1).replace("<\\/", "</"))
    probs = []
    pages = D["pages"]
    refs_page = next((p for p in pages if p["id"] == "references"), None)
    body = " ".join(p.get("html", "") + p.get("case", "") for p in pages if p["id"] != "references")
    body += " ".join(q["rat"] for q in D["questions"])
    everything = body + (refs_page["html"] if refs_page else "")

    # placeholders
    # (also code brackets that were not filled in, such as "CNO ({2023b})", in the text, the questions and the key terms)
    shown = txt_all(everything + " ".join(v for q in D["questions"] + D["terms"] for v in _strings(q)))
    for m in re.findall(r"\{+[\w:. -]{0,60}\}+|TODO|XXX", shown):
        probs.append("placeholder left in text: " + m)
    # ids and anchors
    ids = re.findall(r'id="([^"]+)"', everything)
    for k, v in collections.Counter(ids).items():
        if v > 1: probs.append("duplicate id: " + k)
    page_ids = {p["id"] for p in pages}
    for h in sorted(set(re.findall(r'href="#([^"]+)"', everything))):
        if h not in ids and h not in page_ids:
            probs.append("link to a missing anchor: #" + h)
    # figures
    base = os.path.dirname(os.path.abspath(path))
    figs = re.findall(r'<figure class="fig" id="([^"]+)"><img src="([^"]+)" alt="([^"]*)"', everything)
    for fid, src, alt in figs:
        if len(alt.strip()) < 20: probs.append(f"{fid}: alt text missing or too short")
        if not src.startswith("http") and not os.path.exists(os.path.join(base, src.replace("/", os.sep))):
            probs.append(f"{fid}: image file not found on disk: {src}")
    for block in re.findall(r"<figure.*?</figure>", everything, re.S):
        if 'class="credit"' not in block: probs.append("figure without a credit line")
    # every figure is named in the text, a table or a question, not only in its own caption
    said = re.sub(r"<figure.*?</figure>", " ", " ".join(p.get("html", "") + p.get("case", "") for p in pages if p["id"] != "references") + json.dumps(D["questions"], ensure_ascii=False), flags=re.S)
    said = {x for m_ in re.findall(r"\bFigures?\s((?:\d+\.\d+(?:, and | and |, | or )?)+)", re.sub(r"<[^>]+>", "", said)) for x in re.findall(r"\d+\.\d+", m_)} | {x for m_ in re.findall(r"\bFigures (\d+\.\d+) to (\d+\.\d+)", re.sub(r"<[^>]+>", "", said))
            for x in [f"{m_[0].split('.')[0]}.{k}" for k in range(int(m_[0].split(".")[1]), int(m_[1].split(".")[1]) + 1)]}
    for num in re.findall(r"<figcaption[^>]*>(?:\s|<[^>]+>)*Figure (\d+\.\d+)", everything):
        if num not in said: probs.append(f"Figure {num} is not mentioned in the text: write (<a href=\"#fig-slug\">{{{{ref:slug}}}}</a>) where the reader needs it")
    # steps
    for t in re.findall(r'<table class="steps".*?</table>', body, re.S): probs += step_rules.problems(t)
    # citations
    if refs_page:
        reftxt = html.unescape(re.sub(r"<[^>]+>", " ", refs_page["html"].split('id="figure-credits"')[0]))
        refs = [html.unescape(re.sub(r"<[^>]+>", "", r)) for r in re.findall(r"<p>(.*?)</p>", refs_page["html"].split('id="figure-credits"')[0])]
        txt = html.unescape(re.sub(r"<[^>]+>", " ", body))
        abbrev = {"CNO": "College of Nurses of Ontario", "PHAC": "Public Health Agency of Canada",
                  "ISMP Canada": "Institute for Safe Medication Practices Canada", "O. Reg.": "O. Reg."}
        # abbreviations the chapter defines itself: "Public Health Agency of Canada [PHAC], 2026" or "Public Health Ontario (PHO)"
        for full, ab in re.findall(r"((?:[A-Z][\w’'\-]+[ ,&]+(?:of |for |and |the |on )*)+[A-Z][\w’'\-]+)[ ,]*[\[(]([A-Z][A-Za-z]{1,9}(?: [A-Z][a-z]+)?)[\])]", txt):
            abbrev.setdefault(ab, re.sub(r"^The ", "", full))
        cites = set(re.findall(r"([A-Z][\w\u00C0-\u017F'\-]+(?: [A-Z][\w\u00C0-\u017F\-]+)*?)(?: et al\.)?(?:,? (?:&|and) [A-Z][\w\-]+)?(?:,| \() ?((?:19|20)\d\d[a-z]?|n\.d\.)", txt))
        skip = {"Table", "Figure", "Chapter", "Section", "December", "First", "Edition", "Stage", "Act"}
        for a, y in sorted(cites):
            first = a.split()[0]
            if first in skip or a.startswith("Regulated") or a.endswith("Act"): continue
            name = abbrev.get(a, abbrev.get(first, a))
            if not any(name.split()[0] in r and ("(" + y) in r for r in refs):
                probs.append(f"cited but not in the reference list: {a} ({y})")
        for r in refs:
            m = re.search(r"\(((?:19|20)\d\d[a-z]?|n\.d\.)", r)
            if not m and re.search(r"\bS\.[OC]\.", r):      # a statute: cited by its title
                if re.sub(r" Act,.*", " Act", r) not in txt: probs.append("reference never cited: " + r[:70])
                continue
            if not m: probs.append("reference without a year: " + r[:60]); continue
            y = m.group(1)
            reg = re.search(r"O\. Reg\. \d+/\d+", r)
            if reg:
                if reg.group(0) not in txt: probs.append("reference never cited: " + r[:70])
                continue
            key = r.split(",")[0].split(".")[0].strip()
            short = {v: k for k, v in abbrev.items()}.get(key, key)
            yy = y if y == "n.d." else y
            if not re.search(re.escape(short.split()[0]) + r"[^()]{0,150}?\(?" + re.escape(yy), txt) and \
               not re.search(re.escape(key.split()[0]) + r"[^()]{0,150}?\(?" + re.escape(yy), txt):
                probs.append("reference never cited: " + r[:70])
    # template: every part on every skill page
    m = importlib.import_module(os.path.basename(path)[3:5].join(["ch", "_meta"]))
    for title, h in m.SKILLS:
        for part, mark in (("Scope in Practice box", "box-scope-in-practice"), ("Equipment", "-equipment"), ("steps table", 'class="steps"'),
                           ("Lifespan box", "box-lifespan-considerations"), ("What to report", "What to report"), ("documentation example", "docnote")):
            if mark not in h: probs.append(f"{title}: no {part}")
    if "box-rn-focus" not in body: probs.append("no RN Focus box in the chapter")
    # evidence: a starred step needs more than a general textbook or "agency policy"
    weak = re.compile(r"^(?:(?:Doyle (?:&amp;|&|and) McCutcheon|Ernstmeyer (?:&amp;|&|and) Christman|Lapum et al\.|Olinde|Cooper (?:&amp;|&|and) Gosnell|Health ?Link ?BC)[ ,(]*(?:20\d\d[a-z]?|n\.d\.)\)?|(?:agency|employer|unit) policy|standard nursing practice)$", re.I)
    for pg in pages:
        for n, act, ev in re.findall(r'<tr class="crit".*?</span> (\d+)<.*?<td role="cell">(.*?)</td>.*?<td role="cell">([^<]*(?:<(?!/td)[^<]*)*)</td></tr>', evidence.untagged(pg.get("html", "")), re.S):
            parts = [x.strip() for x in re.split(r";", html.unescape(re.sub(r"<[^>]+>", "", ev))) if x.strip()]
            if parts and all(weak.match(x) for x in parts): probs.append(f"{pg['title'].split()[0]} step {n}: a critical step rests only on: {'; '.join(parts)}")
    # style
    for bad, why in ((r"RPN student\b", 'sign as "PN student" or "BScN student"'), (r"mm Hg", "write mmHg"), (r"\bSC\b", "write subcut or subcutaneous"), (r"\u2014 ?[A-Z]\. [A-Z]\w+, SN\b", "sign as PN student or BScN student")):
        if re.search(bad, txt_all(body)): probs.append("style: " + why)
    # questions
    Q = D["questions"]; types = collections.Counter(q["type"] for q in Q)
    if not 8 <= len(Q) <= 26: probs.append(f"{len(Q)} questions (want 8 to 26)")
    if [q["n"] for q in Q] != list(range(1, len(Q) + 1)): probs.append("questions are not numbered 1, 2, 3 ...")
    if sum(q["tag"] == "RN" for q in Q) < 2: probs.append("fewer than two RN questions")
    numbers = {t.split()[0] for t, _ in m.SKILLS}; covered = {k for q in Q for k in q.get("skill", [])}
    for k in sorted(covered - numbers): probs.append("question for a skill that does not exist: " + k)
    for k in sorted(numbers - covered, key=lambda x: int(x.split(".")[1])): probs.append(f"skill {k} has no question")
    keys = collections.Counter()
    for q in Q:
        probs += qtypes.problems(q)
        if q["type"] == "mc":
            keys[q["ans"][0]] += 1; L = [len(qtypes.bare(o)) for o in q["opts"]]
            if max(L) > 2.2 * min(L) and max(L) - min(L) > 25: probs.append(f"{q['id']}: options differ too much in length ({min(L)} to {max(L)} characters)")
            for cue in ("because", "so that", "since"):
                w = [cue in o.lower() for o in q["opts"]]
                if 0 < sum(w) < 4 and not w["abcd".index(q["ans"][0])] and sum(w) > 1: probs.append(f"{q['id']}: only wrong options say '{cue}'")
    if keys and max(keys.values()) > max(3, len(Q) // 2): probs.append("answer keys bunch on one letter: " + repr(dict(keys)))
    for p in probs: print("PROBLEM:", p)
    print(f"{len(pages)} pages, {len(figs)} figures, {len(Q)} questions {dict(types)}, {len(D.get('terms', []))} terms; {len(probs)} problems")
    sys.exit(1 if probs else 0)

if __name__ == "__main__":
    main(sys.argv[1])
