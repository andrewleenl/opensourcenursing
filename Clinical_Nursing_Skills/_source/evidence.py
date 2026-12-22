"""The kind of evidence behind each step. lib.steps() prints it under the source, from evidence_types.json.

evidence_types.json holds one type for every source cited in a step table, chapter by chapter ("PIDAC (2025b)": "Guideline").
Set it from what the document is, not from how well it fits the step. A source with no type is a problem in check_chapter.py.
"""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "evidence_types.json"), encoding="utf-8"))
ORDER = list(DATA["types"])                       # strongest claim on practice first
YEAR = re.compile(r"(?:19|20)\d\d[a-z]?\b|n\.d\.(?:-[a-z])?|\{y:\w+\}")
SELF = re.compile(r"(?:see )?(?:Sections?|Tables?|Chapters?)\b")

def plain(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()

def sources(cell):
    """The sources in an evidence cell: ["PIDAC (2025b)", "O. Reg. 246/22", ...]; None stands for another part of this book."""
    out = []
    for p in re.split(r";\s*", plain(cell)):
        if not p: continue
        if SELF.match(p): out.append(None); continue
        low = p.lower()
        if re.search(r"standard (?:nursing )?practice$|^standard nursing practice", low): out.append("standard nursing practice"); continue
        if re.search(r"agency policy|^agency tool|^the order|physiotherapy plan", low): out.append("agency policy"); continue
        if re.search(r"^(?:the )?(?:maker|manufacturer|device|product label)", low): out.append("maker's instructions"); continue
        law = re.match(r"O\. Reg\. \d+/\d+|Reg\. \d+|PHIPA|[A-Z][A-Za-z\- ]+ Act\b", p)
        if law: out.append(law.group(0)); continue
        name = re.sub(r"\s*\[[^\]]*\]", "", re.split(r"\s*[,(]?\s*\(?(?:(?:19|20)\d\d[a-z]?\b|n\.d\.|\{y:)", p)[0]).strip(" (,")
        out += [f"{name} ({y})" for y in YEAR.findall(p)] or [name]
    return out

def untagged(s):
    """A table without the tags, for checks that read the sources."""
    return re.sub(r'<span class="vh">\. Type: </span><span class="evt">[^<]*</span>', "", s)

def types(chapter, cell):
    """(the kinds of evidence in a cell, strongest first; the sources that have no type yet)"""
    known, S = DATA["sources"].get(str(chapter), {}), sources(cell)
    t = [DATA["always"].get(s) or known.get(s) for s in S if s]
    return [x for x in ORDER if x in t], [s for s, k in zip([s for s in S if s], t) if k not in ORDER]

def legend():
    """The meaning of each type, for the reference page and "How to Use This Book": [(type, meaning)]"""
    return list(DATA["types"].items())

LEAD = ("In a steps table, the type of evidence is in bold under the sources. The type says what kind of document the source is. It does not grade the source. "
        "When a step has several sources, the types are in the order of this list. A step whose evidence is another section of this book has no type.")

def lists(rows):
    """reviews/EVIDENCE_LISTS.md: the rows that rest on each of the weaker types."""
    import collections, common
    out = ["# Steps by type of evidence", "", f"Made by `python evidence.py lists` from the chapters, {common.long_date(common.REVIEWERS['build'])}. Step numbers are the current ones; ★ is a critical step.",
           "“Alone” means that the step has no other type of evidence. “With others” means that something else supports it too.", ""]
    for t, why in (("Convention", "Punch list 2.3. Steps that cite standard nursing practice. No published source was found."),
                   ("Monograph", "Punch list 2.5. Look for general technique that rests on the monograph of one drug. A monograph is the right source for how that drug or device is used."),
                   ("Patient handout", "Punch list 2.6. A handout is a fair source for what to teach a client, and a weak one for how a nurse does the skill."),
                   ("Textbook", "Punch list 2.7. The book says that a textbook supports a step only when nothing else does."),
                   ("Agency policy", "Policies of Ontario agencies, and steps that say “agency policy”.")):
        T = collections.OrderedDict()
        for ch, cap, n, r in rows:
            k = types(ch, r[3])[0]
            if t in k:
                names = [s for s in sources(r[3]) if s and (DATA["always"].get(s) or DATA["sources"][ch].get(s)) == t]
                a = T.setdefault(re.search(r"\d+\.\d+", cap).group(0), [re.sub(r"^Table [\d.]+ |\s*\(★.*", "", plain(cap)), [], [], {}]); a[1 if len(k) == 1 else 2].append(("★" if r[0] else "") + str(n)); a[3].update(dict.fromkeys(names))
        one, two = sum(len(a[1]) for a in T.values()), sum(len(a[2]) for a in T.values())
        out += [f"## {t}: {one} steps alone, {two} with others", "", why, "", "| Table | About | Alone: steps | With others: steps | Sources |", "|---|---|---|---|---|"]
        out += [f"| {k} | {a[0]} | {', '.join(a[1])} | {', '.join(a[2])} | {'; '.join(a[3])} |" for k, a in T.items()] + [""]
    f = os.path.join(HERE, "reviews", "EVIDENCE_LISTS.md"); open(f, "w", encoding="utf-8", newline="\n").write(common.years("\n".join(out), []).replace(" (None)", "")); print("wrote", f)

if __name__ == "__main__":
    # python evidence.py : how many steps rest on each type, chapter by chapter. python evidence.py lists : also write reviews/EVIDENCE_LISTS.md
    import collections, importlib, sys
    sys.stdout.reconfigure(encoding="utf-8"); import lib
    rows, whole, plain_steps = [], [], lib.steps
    lib.steps = lambda c, r: (whole.extend((re.search(r"\d+", c).group(0), c, i, x) for i, x in enumerate(r, 1)), rows.extend((re.search(r"\d+", c).group(0), x) for x in r), plain_steps(c, r))[2]
    for n in range(1, 21): importlib.import_module(f"ch{n:02d}_meta")
    count = {c: collections.Counter((types(c, x[3])[0] or ["Another section"])[0] for d, x in rows if d == c) for c in map(str, range(1, 21))}
    for t in ORDER + ["Another section"]: print(f"{t:32}", "".join(f"{count[c][t]:5}" for c in count), f"{sum(count[c][t] for c in count):6}")
    if "lists" in sys.argv: lists(whole)
