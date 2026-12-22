"""Reads a finished PDF of the skills book and checks every page pointer in it. Takes under a minute.

    python check_pdf.py                 the website copy
    python check_pdf.py print           the copy for a print shop
    python check_pdf.py OTHER.pdf       any other copy of the whole book

Every link that prints a page number (contents, answers, Appendix B, index) must go to the page that it prints. The target
must also be right: the question number is on the answer page, and the section heading is on the page that Appendices B and
E give. Each index entry lists a page once. Exits with 1 if anything is wrong.
"""
import concurrent.futures as cf, os, re, sys
import pymupdf
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
WEB = os.path.join(ROOT, "Clinical_Nursing_Skills", "Clinical_Nursing_Skills.pdf")
PRINT = os.path.join(HERE, "print", "Clinical_Nursing_Skills_print.pdf")

def part(job):
    """The words of some pages, and their internal links as (page, text of the link, page that it goes to)."""
    path, start, stop = job; d = pymupdf.open(path); pages, links = {}, []
    for n in range(start, stop):
        p = d[n]; words = p.get_text("words"); pages[n + 1] = p.get_text()
        for l in p.get_links():
            if l.get("page", -1) < 0: continue
            r = l["from"]; t = " ".join(w[4] for w in words if r.x0 - 1 <= (w[0] + w[2]) / 2 <= r.x1 + 1 and r.y0 - 1 <= (w[1] + w[3]) / 2 <= r.y1 + 1)
            if n < 6 and r.x1 < p.rect.width * 0.8: continue      # the chapter number and title in the contents list
            links.append((n + 1, t, l["page"] + 1))
    return pages, links

def soft(path):
    """Pictures in the print copy that print at under 200 pixels an inch: (figure numbers on the page, page, pixels an inch, width and height in pixels)."""
    out = []
    with pymupdf.open(path) as d:
        for p in d:
            for m in p.get_image_info():
                wide = (m["bbox"][2] - m["bbox"][0]) / 72
                if wide > 1 and m["width"] > 200 and m["width"] / wide < 200: out.append((", ".join(re.findall(r"Figure (\d+\.\d+) ", p.get_text())), p.number + 1, round(m["width"] / wide), m["width"], m["height"]))
    return out

def read(path, jobs=8):
    with pymupdf.open(path) as d: total, toc = len(d), d.get_toc()
    step = -(-total // (jobs * 2)); pages, links = {}, []
    with cf.ProcessPoolExecutor(jobs) as ex:
        for a, b in ex.map(part, [(path, i, min(total, i + step)) for i in range(0, total, step)]): pages.update(a); links += b
    return pages, links, {t: p for _, t, p in toc}

def check(pages, links, toc):
    bad, n = [], {"opening pages": 0, "links": 0, "answers": 0, "sections": 0, "index entries": 0}
    flat = {k: re.sub(r"\s+", " ", v) for k, v in pages.items()}
    for t, p in toc.items():
        if re.match(r"Chapter \d+ ", t):
            n["opening pages"] += 1
            if "References" not in flat[p]: bad.append(f"page {p}: the list of contents of {t} runs on to the next page")
    for at, text, to in links:
        if flat[at].strip().startswith("Part ") or re.fullmatch(r"\d+\.\d+", text): continue      # chapter and section numbers, not pages
        m = re.search(r"(?<![\d.])(\d{1,4}),?$", text)
        if not m or not re.search(r"page \d+$|^\d{1,4},?$", text) and at > 5 and not toc["Appendix B · Skills From A to Z"] <= at < toc["Appendix C · Glossary"]: continue
        n["links"] += 1
        if int(m.group(1)) != to: bad.append(f"page {at}: “{text[-60:]}” goes to page {to}")
    def section(num, page, where):
        n["sections"] += 1
        if not re.search(r"(?:^|\n)\s*" + re.escape(num) + r"\s", pages.get(page, "")): bad.append(f"page {where}: Section {num} does not start on page {page}")
    for at in range(toc["Appendix B · Skills From A to Z"], toc["Appendix C · Glossary"]):
        for num, pg in re.findall(r"(?<![\d.])(\d{1,2}\.\d{1,2}) (\d{1,4})(?!\S)", flat[at]): section(num, int(pg), at)
    for at in range(toc["Appendix E · Usual Values"], toc["Appendix F · Competency Crosswalk"]):
        for num, pg in re.findall(r"(\d{1,2}\.\d{1,2}), page (\d{1,4})", flat[at]): section(num, int(pg), at)
    for at, t in flat.items():
        for q, pg in re.findall(r"(Q\d{1,2}-\d\d)\b(?:(?!Q\d{1,2}-\d\d).)*?Answer and rationale, page (\d+)", t):
            n["answers"] += 1
            if q not in flat.get(int(pg), ""): bad.append(f"page {at}: the answer to {q} is not on page {pg}")
    for at in range(toc["Index"], max(pages) + 1):
        for e in re.split(r"\n(?=[^\d\s])", pages[at]):
            e = re.sub(r"\s+", " ", e); nums = re.findall(r"(?<=, )\d{1,4}(?!\S*[A-Za-z])", e); n["index entries"] += bool(nums)
            if len(nums) != len(set(nums)): bad.append(f"page {at}: an index entry lists a page twice: {e[:70]}")
            bad += [f"page {at}: the index gives page {x}, which is not in the book: {e[:70]}" for x in nums if not 1 <= int(x) < toc["Appendix A · Answers and Rationales"]]
    return bad, n

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); a = sys.argv[1:]
    bad, n = check(*read(PRINT if a == ["print"] else a[0] if a else WEB))
    for x in bad: print("PROBLEM:", x)
    if a == ["print"]: [print(f"Under 200 pixels an inch: figure {f}, page {p}: {k} ({w} x {h} pixels)") for f, p, k, w, h in soft(PRINT)]
    print(", ".join(f"{v} {k}" for k, v in n.items()) + f"; {len(bad)} problems"); sys.exit(1 if bad else 0)
