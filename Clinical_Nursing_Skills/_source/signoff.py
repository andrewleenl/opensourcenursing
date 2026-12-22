"""Reviewer sign-off: reads REVIEWER_SIGNOFF.md, the only place that says who has reviewed a chapter.

    python signoff.py            list the chapters that are signed off, and what is missing in a sheet that is half filled in
    python signoff.py refresh    after a build of the whole PDF: update page numbers, step counts and the summary table

Only Andrew or the reviewer fills in the sheets. The book prints a name only when the sheet is complete: reviewer, date
(2027-01-15), build, the part reviewed and one outcome ticked, and every row ticked or with a change written in it. A sheet that somebody has started is
never changed by "refresh", because its page numbers belong to the build that they read.
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FILE = os.path.join(HERE, "REVIEWER_SIGNOFF.md")
PARTS = ("Whole chapter", "Critical steps only")
OUT = ("Signed off with the changes listed", "Not signed off", "Signed off")

def sheets(text=None):
    """{chapter: {name, date, build, outcome, rows, started, missing}}"""
    text = open(FILE, encoding="utf-8").read() if text is None else text; R = {}
    for part in re.split(r"\n(?=## Chapter \d+)", text)[1:]:
        n = int(re.match(r"## Chapter (\d+)", part).group(1))
        field = lambda k: (re.search(r"^- \*\*" + k + r":\*\*[ \t]*(.*)$", part, re.M) or ["", ""])[1].strip()
        ticked = [o.strip() for o in re.findall(r"\[[xX]\]\s*([^\[]+)", field("Outcome"))]
        scope = [o.strip() for o in re.findall(r"\[[xX]\]\s*([^\[]+)", field("Part reviewed"))]
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in part.splitlines() if re.match(r"\| \d+\.\d+ ", l)]
        boxes = re.findall(r"^- \[([ xX])\] (.+)$", part, re.M)
        r = {"name": field("Reviewer name and credentials"), "date": field("Date reviewed"), "build": field("Build reviewed"), "scope": scope[0] if len(scope) == 1 else "", "q_name": field("Questions reviewed by"), "q_date": field("Date questions reviewed"), "outcome": ticked[0] if len(ticked) == 1 else "", "rows": rows}
        miss = [k for k, v in (("reviewer", r["name"]), ("date", re.fullmatch(r"20\d\d-\d\d-\d\d", r["date"])), ("build", r["build"]), ("the part reviewed", r["scope"] in PARTS), ("one outcome", r["outcome"] in OUT)) if not v]
        left = [x[1] for x in rows if not re.search(r"\[[xX]\]", x[5]) and not (len(x) > 6 and x[6])]
        if left: miss.append(f"{len(left)} of {len(rows)} steps tables")
        if r["scope"] != PARTS[1] and any(b == " " for b, _ in boxes): miss.append(f"{sum(b == ' ' for b, _ in boxes)} of the whole-chapter checks")
        r["started"] = bool(r["name"] or r["date"] or r["build"] or r["q_name"] or r["q_date"] or scope or ticked or len(left) < len(rows) or any(b != " " for b, _ in boxes)); r["missing"] = miss; R[n] = r
    return R

def signed():
    """{chapter: sheet} for complete sheets that say the chapter is signed off."""
    return {n: r for n, r in sheets().items() if not r["missing"] and r["outcome"].startswith("Signed off")}

def signed_questions():
    """{chapter: {name, date}} where somebody has signed off on the questions and rationales alone."""
    return {n: {"name": r["q_name"], "date": r["q_date"]} for n, r in sheets().items() if r["q_name"] and re.fullmatch(r"20\d\d-\d\d-\d\d", r["q_date"])}

def problems():
    S = sheets(); bad = [f"REVIEWER_SIGNOFF.md has no sheet for chapter {n}" for n in range(1, 21) if n not in S]
    bad += [f"REVIEWER_SIGNOFF.md, chapter {n}: the questions need a reviewer and a date (2027-01-15)" for n, r in S.items() if bool(r["q_name"]) != bool(re.fullmatch(r"20\d\d-\d\d-\d\d", r["q_date"]))]
    return bad + [f"REVIEWER_SIGNOFF.md, chapter {n}: started, but still missing " + ", ".join(r["missing"]) for n, r in S.items() if r["outcome"] and r["missing"]]

def refresh():
    import backmatter, common
    sys.path.insert(0, os.path.join(HERE, "..", "..", "_tools", "skills_pdf")); import check_pdf
    pages, _, toc = check_pdf.read(check_pdf.WEB); text = open(FILE, encoding="utf-8").read(); S = sheets(text); total = [0, 0, 0]; summary = {}
    flat = {k: re.sub(r"\s+", " ", v) for k, v in pages.items()}
    last = toc["Appendix A · Answers and Rationales"]
    parts = re.split(r"\n(?=## Chapter \d+)", text)
    for d in backmatter.chapters():
        n = d["n"]; rows = []
        for p in d["pages"]:
            for t in re.findall(r"<table[^>]*\bsteps\b.*?</table>", p.get("html", ""), re.S):
                cap = re.sub(r"\s*\(★.*", "", backmatter.plain(re.search(r"<caption.*?</caption>", t, re.S).group(0))).strip()
                steps = re.findall(r"<tr[^>]*>(?=\s*<th scope=\"row\")", t)
                at = next((k for k in range(1, last) if cap in flat[k]), None)
                rows.append((p["title"], cap, at, len(steps), sum("crit" in s for s in steps)))
        total = [total[0] + len(rows), total[1] + sum(r[4] for r in rows), total[2] + len(d["questions"])]
        i = next(k for k, p in enumerate(parts) if p.startswith(f"## Chapter {n}:")); old = S[n]
        summary[n] = (len(rows), sum(r[4] for r in rows), len(d["questions"]))
        if not old["started"]:
            first = next(v for k, v in toc.items() if k.startswith(f"Chapter {n} ")); end = min(v for k, v in toc.items() if v > first and re.match(r"Chapter \d+ |Part |Appendix A", k)) - 1
            while len(flat[end]) < 40: end -= 1
            parts[i] = re.sub(r"^- \*\*Pages:\*\* .*$", f"- **Pages:** {first}–{end}", parts[i], count=1, flags=re.M)
        if not old["started"]: parts[i] = re.sub(r"The \d+ questions \(Q\d+-01 to Q\d+-\d+\)", f"The {len(d['questions'])} questions (Q{n}-01 to Q{n}-{len(d['questions']):02d})", parts[i])
        have = [(re.sub(r"\s+", " ", x[0]), x[1], int(x[2]), int(x[3]), int(x[4])) for x in old["rows"]]
        if old["started"] or None in [r[2] for r in rows]: continue
        if have != rows:
            new = "\n".join("| %s | %s | %d | %d | %d | [ ] | |" % r for r in rows)
            parts[i] = re.sub(r"(?:^\| \d+\.\d+ .*\n?)+", lambda m: new + "\n", parts[i], count=1, flags=re.M)
    text = "\n".join(parts); S = sheets(text)
    def line(m):
        n = int(m.group(2)); r = S[n]; a = summary[n]; pg = re.search(rf"## Chapter {n}:.*?- \*\*Pages:\*\* (\S+)", text, re.S).group(1); ok = not r["missing"]
        return "| %s | %s. %s | %s | %d | %d | %d | %s|" % (m.group(1), n, m.group(3), pg, *a, "| ".join(x and x + " " for x in (r["name"] * ok, r["date"] * ok, r["outcome"] * ok)))
    text = re.sub(r"^\| (\d+) \| (\d+)\. ([^|]+?) \|.*$", line, text, flags=re.M)
    text = re.sub(r"Totals: .*", "Totals: %d steps tables, %d starred steps, %d questions." % tuple(total), text)
    text = re.sub(r"Built from the [\d,]+-page build of [^;]+;", f"Built from the {max(pages):,}-page build of {common.long_date(common.REVIEWERS['build'])};", text)
    return text, pages

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "refresh" in sys.argv:
        text, _ = refresh(); open(FILE, "w", encoding="utf-8", newline="\n").write(text); print("updated", FILE)
    S = signed(); print(f"{len(S)} of 20 chapters signed off"); [print(f"  {n}: {r['name']}, {r['date']}, {r['outcome']}") for n, r in sorted(S.items())]
    P = problems(); [print("PROBLEM:", p) for p in P]; sys.exit(1 if P else 0)
