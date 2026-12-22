"""Checks that need the whole book: run it after the chapters are built.

    python check_book.py            prints PROBLEM lines and exits with 1 if there are any
    python check_book.py --table    also writes reports\\coverage.md (a question for every skill) and reports\\critical_steps.md

Answer-key cues, select-all patterns, question numbers, dates of examples, the CNO standards that are about to change,
and the last link report (made by tools\\linkcheck.py). Also, from the second review (December 2026): reason clauses, "call"
options, the first step of ordering questions, the arithmetic of calculation questions (calc_checks.json), cross-references,
competencies and RN Focus boxes, the index, Appendix E, the change log, and check_chapter.py for every chapter. From the third
review: the evidence for starred steps, and reviewer names (REVIEWER_SIGNOFF.md). From the fourth: no question changes without a
reason in the change log (book_log.py). The count of words such as "now" and "wait" in options was withdrawn by the same review:
it was met by changing words and not questions. Do not bring it back. When a check fails, fix the content that it points to.
The page pointers of the finished PDF are checked by _tools\\skills_pdf\\check_pdf.py.
"""
import ast, collections, concurrent.futures, datetime, glob, importlib, json, os, re, subprocess, sys
import backmatter, book_log, common, evidence, qtypes, signoff
HERE = os.path.dirname(os.path.abspath(__file__))

def pct(a, b): return 100 * a / max(1, b)

REASON = re.compile(r", as\b|, to\b|so that|, so\b|because", re.I)      # an option that gives its own reason
WEAK = re.compile(r"(?:Doyle|Ernstmeyer|Lapum)\b.*\(20\d\d[a-z]?\)|(?:timing is |times are |limits are )?(?:agency policy|standard nursing practice)\b", re.I)      # textbooks and custom

def weak_stars(chs):
    """A starred step needs at least one source that is not a textbook, "Agency policy" or "Standard nursing practice"."""
    bad = []
    for d in chs:
        for p in d["pages"]:
            for r in re.findall(r'<tr class="crit".*?</tr>', evidence.untagged(p.get("html", "")), re.S):
                c = [backmatter.plain(x).strip() for x in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
                if len(c) >= 4 and all(WEAK.match(x.strip()) for x in c[-1].split(";")): bad.append(f"{p['title'].split()[0]}, starred step {c[0].replace('★', '').strip()}: the only evidence is {c[-1]}")
    return bad

def about_pages(chs):
    """The About page of each chapter says what REVIEWER_SIGNOFF.md says, and no more."""
    flat = lambda s: re.sub(r"\s+", " ", backmatter.plain(s)); bad = signoff.problems()
    for d in chs:
        t = flat(" ".join(p.get("html", "") for p in d["pages"] if p["id"].startswith("about")))
        if flat(common.reviewed(d["n"])) not in t or flat(common.made()) not in t: bad.append(f"chapter {d['n']}: the About page does not match REVIEWER_SIGNOFF.md: run build.py {d['n']}")
    return bad

def calculations(chs):
    """Work out each calculation question from the numbers in its stem, and compare with the keyed answer."""
    C, bad, seen = json.load(open(os.path.join(HERE, "calc_checks.json"), encoding="utf-8")), [], set()
    for d in chs:
        for q in d["questions"]:
            if qtypes.kind(q) != "calc": continue
            i = qtypes.label(d["n"], q); seen.add(i); c = C.get(i)
            if not c: bad.append(f"{i}: no working in calc_checks.json"); continue
            text = re.sub(r"(?<=\d),(?=\d{3})", "", backmatter.plain(q.get("data", "") + " " + q["stem"] + (" ".join(p.get("html", "") + p.get("case", "") for p in d["pages"] if p["id"].startswith("case")) if c.get("case") else ""))); there = {float(x) for x in re.findall(r"\d+(?:\.\d+)?", text)} | {float(x) for x in c.get("known", [])}
            tree = ast.parse(c["work"], mode="eval")
            if not all(isinstance(n, (ast.Expression, ast.BinOp, ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Constant, ast.Call, ast.Name, ast.Load)) and getattr(n, "id", "min") == "min" for n in ast.walk(tree)):
                bad.append(f"{i}: calc_checks.json may hold only a sum"); continue
            for n in ast.walk(tree):
                if isinstance(n, ast.Constant) and float(n.value) not in there: bad.append(f"{i}: the working uses {n.value}, which is not in the question")
            got = eval(compile(tree, i, "eval"), {"__builtins__": {}, "min": min}); want = q["ans"][0]; places = len(want.split(".")[1]) if "." in want else 0
            if abs(got - float(want)) > max(0.5 * 10 ** -places, float(q.get("tol") or 0)) + 1e-9: bad.append(f"{i}: the numbers in the question give {got:g}, and the key says {want}")
    return bad + [f"calc_checks.json: {k} is not a calculation question" for k in C if k != "about" and k not in seen]

def cross_references(chs):
    """Every Section, Table and Figure number in the book must exist."""
    have = {"Section": set(), "Table": set(), "Figure": set()}; bad = []
    for d in chs:
        for p in d["pages"]:
            m = re.match(r"(\d+\.\d+) ", p["title"])
            if m: have["Section"].add(m.group(1))
            for k, n in re.findall(r"<(?:caption|figcaption)[^>]*>(?:\s|<[^>]+>)*(Table|Figure) (\d+\.\d+)", p.get("html", "") + p.get("case", "")): have[k].add(n)
    credit = re.compile(r'<span class="credit">.*?</span>', re.S)   # a credit may name the source book's own figure number
    for d in chs:
        for where, t in [(p["id"], credit.sub("", p.get("html", "")) + " " + p.get("case", "")) for p in d["pages"] if p["id"] != "references"] + [(qtypes.label(d["n"], q), json.dumps(q, ensure_ascii=False)) for q in d["questions"]]:
            for k, L in re.findall(r"\b(Section|Table|Figure)s?\s((?:\d{1,2}\.\d{1,2}(?:, and | and |, | to | or )?)+)", backmatter.plain(t)):
                bad += [f"chapter {d['n']}, {where}: {k} {n} does not exist" for n in re.findall(r"\d+\.\d+", L) if n not in have[k]]
    return sorted(set(bad))

def competencies(chs):
    """Each competency is met by an outcome or listed as not addressed, and each RN Focus box belongs to an outcome."""
    x, no, bad = backmatter.crosswalk(), common.COMPETENCIES["not_addressed"], []
    last = {1: 27, 2: 14, 3: 8, 4: 5, 5: 9, 6: 11, 7: 14, 8: 5, 9: 8}
    for name, every, met, left in (("RN", {f"{r}.{i}" for r, n in last.items() for i in range(1, n + 1)}, {c for (_, c), _ in x["rn"]}, set(no["rn"])),
                                   ("RPN", {str(i) for i in range(1, 80)}, {str(c) for c, _ in x["rpn"]}, set(no["rpn"]))):
        bad += [f"{name} competency {c} is neither met by an outcome nor listed as not addressed" for c in sorted(every - met - left)]
        bad += [f"{name} competency {c} is both met by an outcome and listed as not addressed" for c in sorted(met & left)]
        bad += [f"{name} competency {c} does not exist" for c in sorted((met | left) - every)]
    for d in chs:
        box = {p["title"].split()[0] for p in d["pages"] if re.match(r"\d+\.\d+ ", p["title"]) and "box-rn-focus" in p.get("html", "")}
        said = {s for r in common.COMPETENCIES["chapters"][str(d["n"])] for s in r.get("rn_focus", [])}
        bad += [f"the RN Focus box in {s} has no RN outcome" for s in sorted(box - said)] + [f"an RN outcome names an RN Focus box in {s}, and there is none" for s in sorted(said - box)]
    return bad

def grade(text):
    """Flesch-Kincaid grade of plain text, with a simple count of syllables."""
    S = [s for s in re.split(r"(?<=[.?!:;])\s+", text) if len(s.split()) > 2]; W = [w for s in S for w in re.findall(r"[A-Za-z][A-Za-z'’]*", s)]
    syl = sum(max(1, len(re.findall(r"[aeiouy]+", re.sub(r"(?:[^laeiouy]es|[^laeiouy]e|(?<![td])ed)$", "", w.lower())))) for w in W)
    return .39 * len(W) / max(1, len(S)) + 11.8 * syl / max(1, len(W)) - 15.59

def standing(chs):
    """What the December 2026 review found right, and asked to keep: licences of joined pictures, reading level, letters of the keys."""
    bad = []; key = collections.Counter(q["ans"][0] for d in chs for q in d["questions"] if qtypes.kind(q) == "mc"); levels = {}
    for d in chs:
        body = " ".join(p.get("html", "") for p in d["pages"] if p["id"] != "references" and p["kind"] == "text")
        for f in re.findall(r"<figure.*?</figure>", body, re.S):
            c = backmatter.plain(" ".join(re.findall(r'<span class="credit">(.*?)</span>\s*</figcaption>', f, re.S)) or f); n = re.search(r"Figure \d+\.\d+", backmatter.plain(f)).group(0)
            if re.search(r"\bBY(?:-NC)?-ND\b", c): bad.append(f"{n}: a licence that allows no derivatives")
            if re.search(r"BY-SA", c) and re.search(r"BY-NC\b", c): bad.append(f"{n}: joins a share-alike picture (CC BY-SA) and a non-commercial one")
        levels[d["n"]] = grade(backmatter.plain(re.sub(r"<(figure|table|h\d).*?</\1>", " ", re.sub(r"</(?:p|li|dd|dt)>", ". ", body), flags=re.S)))
    n = sum(key.values()); bad += [f"multiple choice: {k.upper()} is the key in {pct(v, n):.0f}% of the questions (want 20 to 30%)" for k, v in sorted(key.items()) if not 20 <= pct(v, n) <= 30]
    bad += [f"chapter {k}: reading level is grade {v:.1f} (want 9 or less)" for k, v in levels.items() if v > 9]
    print("reading level, by chapter:", " ".join(f"{k}:{v:.1f}" for k, v in levels.items()), "| keys", dict(sorted(key.items())))
    return bad

def each_chapter():
    """check_chapter.py for all 20: template, evidence cells, citations, figures, questions."""
    def one(f):
        r = subprocess.run([sys.executable, os.path.join(HERE, "check_chapter.py"), f], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"), cwd=HERE)
        L = [x[9:] for x in r.stdout.splitlines() if x.startswith("PROBLEM: ")]
        return [f"{os.path.basename(f)[:5]}: {x}" for x in L or (["check_chapter.py stopped: " + r.stderr.strip()[-200:]] if r.returncode else [])]
    with concurrent.futures.ThreadPoolExecutor(6) as ex: return [x for L in ex.map(one, sorted(glob.glob(os.path.join(HERE, "..", "CNS*.html")))) for x in L]

def main():
    probs, seen, short, long_, n = [], collections.Counter(), 0, 0, 0
    cue = {"because": [0, 0], "so that": [0, 0]}; allopts = [0, 0]; letters = collections.Counter(); sizes = collections.Counter(); sata = 0
    shape = {k: {x: [0, 0] for x in ("all", "reason")} for k in ("mc", "sata")}; first = collections.Counter()
    types = collections.Counter(); stars = []; cover = []; dates = collections.Counter(); mixes = collections.Counter()
    for f in sorted(glob.glob(os.path.join(HERE, "..", "CNS*.html"))):
        D = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(f, encoding="utf-8").read(), re.S).group(1).replace("<\\/", "</"))
        ch = int(D["meta"]["chapter"]); mix = collections.Counter()
        for q in D["questions"]:
            seen[qtypes.label(ch, q)] += 1; k = qtypes.kind(q); types[k] += 1; mix[k] += 1
            if not q["answer"]: probs.append(f"{qtypes.label(ch, q)}: no answer")
            if k == "mc" and len(q["ans"]) != 1: probs.append(f"{qtypes.label(ch, q)}: a multiple-choice question needs one answer")
            if k == "order": first[q["ans"][0]] += 1
            if k in ("mc", "sata"):
                for i, o in enumerate(q["opts"]):
                    ok = "abcdef"[i] in q["ans"]
                    for name, hit in (("all", True), ("reason", REASON.search(qtypes.bare(o)))):
                        if hit: shape[k][name][0] += 1; shape[k][name][1] += ok
                    allopts[0] += 1; allopts[1] += ok
                    for c in cue:
                        if c in o.lower(): cue[c][0] += 1; cue[c][1] += ok
            if k == "mc":
                L = [len(qtypes.bare(o)) for o in q["opts"]]; i = "abcd".index(q["ans"][0]); n += 1
                short += L[i] == min(L); long_ += L[i] == max(L)
            if k == "sata": sata += 1; letters.update(q["ans"]); sizes[len(q["ans"])] += 1
        mixes[tuple(sorted(mix.items()))] += 1
        m = importlib.import_module(f"ch{ch:02d}_meta")
        for t, h in m.SKILLS:
            num = t.split()[0]; cover.append((num, t, [qtypes.label(ch, q) for q in D["questions"] if num in q.get("skill", [])]))
        html = "".join(h for _, h in m.SKILLS); c = html.count('class="crit"'); stars.append((ch, c, c + html.count('<tr role="row"><th scope="row"')))
        dates.update(re.findall(r'class="docnote">(20\d\d-\d\d-\d\d)', html))
    for k, v in seen.items():
        if v > 1: probs.append(f"question number used twice: {k}")
    if not 20 <= pct(short, n) <= 30: probs.append(f"the key is the shortest option in {pct(short, n):.0f}% of multiple-choice items (want 20 to 30%)")
    if not 20 <= pct(long_, n) <= 30: probs.append(f"the key is the longest option in {pct(long_, n):.0f}% of multiple-choice items (want 20 to 30%)")
    base = pct(allopts[1], allopts[0])
    for c, (a, b) in cue.items():
        if a >= 10 and abs(pct(b, a) - base) > 10: probs.append(f'options with "{c}" are right {pct(b, a):.0f}% of the time; all options, {base:.0f}%')
    for k, s in shape.items():
        a, b = s["reason"]; every = pct(s["all"][1], s["all"][0])
        if a >= 10 and abs(pct(b, a) - every) > 10: probs.append(f"{qtypes.NAMES[k]}: options that give a reason are right {pct(b, a):.0f}% of the time ({b} of {a}); all options, {every:.0f}%")
    if not 15 <= pct(first["a"], types["order"]) <= 30: probs.append(f"ordering questions: option A comes first in {pct(first['a'], types['order']):.0f}% (want 15 to 30%)")
    for L, v in letters.items():
        if pct(v, sata) > 65: probs.append(f"select-all: option {L.upper()} is right in {pct(v, sata):.0f}% of items (want 65% or less)")
    if sizes and pct(max(sizes.values()), sata) > 50: probs.append(f"select-all: one number of right answers covers more than half of the items {dict(sizes)}")
    if len(types) < 4: probs.append("fewer than four question formats")
    if max(mixes.values()) > 5: probs.append("too many chapters have the same mix of question formats")
    for num, t, qs in cover:
        if not qs: probs.append(f"no question for skill {t}")
    if dates and max(dates.values()) > 3: probs.append(f"one date is used in {max(dates.values())} documentation examples")
    for c in common.CNO_CHANGES:
        if not c["done"] and datetime.date.today() >= datetime.date.fromisoformat(c["date"]): probs.append("new CNO standards are in effect: update common.CNO, REFLIB and the text for " + ", ".join(c["docs"]))
    rep = os.path.join(HERE, "reports", "links.json")
    if os.path.exists(rep):
        bad = [r for r in json.load(open(rep, encoding="utf-8")) if r["state"] in ("dead", "login", "late", "mismatch")]
        for r in bad: probs.append(f"reference, chapter {r['ch']}: {r['state']}: {r['link']} ({r['note']})")
    else: probs.append("no link report: run tools\\linkcheck.py")
    chs = backmatter.chapters()
    probs += calculations(chs) + cross_references(chs) + competencies(chs) + backmatter.index_gaps(chs) + backmatter.gathered_gaps(chs) + book_log.problems(chs) + weak_stars(chs) + about_pages(chs) + standing(chs) + each_chapter()
    probs += [f"{d['file']}: section {p['title'].split()[0]} has the address #{p['id']}, so links to it would break" for d in chs for p in d["pages"] if re.match(r"\d+\.\d+ ", p["title"]) and p["id"] != "s%02d-%s" % (d["n"], p["title"].split()[0].split(".")[1])]
    if "--table" in sys.argv:
        os.makedirs(os.path.join(HERE, "reports"), exist_ok=True)
        with open(os.path.join(HERE, "reports", "coverage.md"), "w", encoding="utf-8") as f:
            f.write("# Questions for each skill\n\n| Skill | Questions |\n|---|---|\n" + "".join(f"| {t} | {', '.join(q) or '**none**'} |\n" for _, t, q in cover))
        with open(os.path.join(HERE, "reports", "critical_steps.md"), "w", encoding="utf-8") as f:
            f.write("# Critical steps by chapter\n\n| Chapter | Critical | Steps | Share |\n|---|---|---|---|\n" + "".join(f"| {a} | {b} | {c} | {pct(b, c):.0f}% |\n" for a, b, c in stars))
    for p in probs: print("PROBLEM:", p)
    print(f"{sum(seen.values())} questions {dict(types)}; key shortest {pct(short, n):.0f}%, longest {pct(long_, n):.0f}%; options with a reason right {pct(*shape['mc']['reason'][::-1]):.0f}% (mc), {pct(*shape['sata']['reason'][::-1]):.0f}% (select all); A first in {first['a']} of {types['order']}; critical steps {pct(sum(s[1] for s in stars), sum(s[2] for s in stars)):.0f}%; {len(probs)} problems")
    return 1 if probs else 0

if __name__ == "__main__": sys.exit(main())
