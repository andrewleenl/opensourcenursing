"""The change log: one dated entry for every build of the book that differs from the one before.

    python book_log.py          check that the newest entry in changelog.json matches the chapters as they are built now
    python book_log.py stamp    after writing the entry: tie it to the chapters as built, and copy the log to ..\\..\\errata.html

Write the entry first (newest on top) in changelog.json: {"date": "2026-12-20", "rows": [["Clinical Skills, Ch. 5", "Section 5.6, step 4", "What changed"]]}.
Add "clinical" as a fourth value when the correction changes what a nurse does, gives, measures or reports.
If a question is new, or its options or key changed, the newest entry must also say why, one line for each question:
"questions": {"Q5-02": "why, and that the rationale was read again"}. "stamp" refuses to run without it. question_options.json holds the
options as they were at the last stamp.
"""
import hashlib, html, json, os, re, sys
import backmatter, qtypes
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "changelog.json"); OPTS = os.path.join(HERE, "question_options.json"); PAGE = os.path.join(HERE, "..", "..", "errata.html")
START, END = "<!-- clinical skills log: made by book_log.py -->", "<!-- end of the clinical skills log -->"

def fingerprint(chs):
    """Changes when a word of any chapter changes. The About page is left out: a new reviewer is not a change to the content."""
    h = hashlib.sha256()
    for d in chs: h.update(json.dumps([[p for p in d["pages"] if not p["id"].startswith("about")], d["questions"], d.get("terms")], ensure_ascii=False, sort_keys=True).encode("utf-8"))
    return h.hexdigest()[:16]

def options(chs):
    """{question: its options and key}, for every question in the book."""
    return {qtypes.label(d["n"], q): [q.get(k) for k in ("opts", "groups", "rows", "cols", "drops", "text", "ans")] for d in chs for q in d["questions"]}

def unexplained(chs, entry):
    """Questions that are new, gone or have other options than at the last stamp, and that the entry does not give a reason for."""
    old = json.load(open(OPTS, encoding="utf-8")) if os.path.exists(OPTS) else {}; new = json.loads(json.dumps(options(chs))); why = entry.get("questions", {})
    return [f"{k}: the options or the key changed, and the newest entry in changelog.json gives no reason" for k in sorted(set(old) | set(new)) if old.get(k) != new.get(k) and len(why.get(k, "")) < 15]

def problems(chs):
    log = json.load(open(LOG, encoding="utf-8"))["entries"]
    left = unexplained(chs, log[0]) if log else []
    if left: return left
    if not log or log[0].get("build") != fingerprint(chs): return ["the chapters have changed since the newest entry in changelog.json: add an entry, then run python book_log.py stamp"]
    page = open(PAGE, encoding="utf-8").read()
    return [] if START in page and rows(log) in page else ["errata.html does not show the newest change log: run python book_log.py stamp"]

def rows(log):
    """A fourth value, "clinical", puts the label "Clinical change" beside the chapter (errata.html can show only those rows)."""
    tag = lambda r: ' <span class="log-tag">Clinical change</span>' if r[3:] == ["clinical"] else ""
    return "\n".join(f'    <tr><td>{e["date"]}</td><td>{r[0]}{tag(r)}</td>' + "".join(f"<td>{c}</td>" for c in r[1:3]) + "</tr>" for e in log for r in e["rows"])

def stamp():
    d = json.load(open(LOG, encoding="utf-8")); chs = backmatter.chapters(); left = unexplained(chs, d["entries"][0])
    if left: print("\n".join("PROBLEM: " + x for x in left)); sys.exit(1)
    d["entries"][0]["build"] = fingerprint(chs); json.dump(options(chs), open(OPTS, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)
    json.dump(d, open(LOG, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    s = open(PAGE, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n"); block = f"    {START}\n{rows(d['entries'])}\n    {END}\n"
    if START in s: s = re.sub(r"    " + re.escape(START) + r".*?" + re.escape(END) + r"\n", lambda m: block, s, flags=re.S)
    else: a = s.index("    -->\n") + len("    -->\n"); s = s[:a] + block + s[a:]
    open(PAGE, "w", encoding="utf-8", newline="").write(s.replace("\n", nl)); print("stamped", d["entries"][0]["date"], d["entries"][0]["build"])

if __name__ == "__main__":
    if "stamp" in sys.argv: stamp()
    else:
        p = problems(backmatter.chapters()); print("\n".join("PROBLEM: " + x for x in p) or "the change log is up to date"); sys.exit(1 if p else 0)
