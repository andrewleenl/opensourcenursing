"""Check that every practice question has its own numbers.

    python check_fresh.py Ch19_Hypertension.html

It compares the numbers in each question with the numbers given in every worked example of the same chapter
(the order, the label and the Find step), and with every other question in the book. It lists any that match
and stops with an error. It also stops when the right answer to a multiple-choice question is clearly the longest one,
because a student can then guess it. Pairs that share one label or one child on purpose are in ON_PURPOSE.
"""
import html, re, sys
from capture import collect

ON_PURPOSE = {(3, 2), (3, 3), (3, 4), (3, 5), (9, 1), (9, 2), (9, 5), (9, 6)}   # (chapter, question): two questions about one label or one child


def nums(t):
    t = re.sub(r"<[^>]+>", " ", t).replace("\u00a0", "")
    t = re.sub(r"(?<=\d) (?=\d{3}\b)", "", t)
    t = re.sub(r"[Cc]hapter \d+|(?:Table|Figure|Example) [\dA.]+", "", t)
    t = re.sub(r"every \d+ (?:to \d+ )?hours|24 hours|\d+ mL (?:vial|ampoule)|\b1 (?:hour|mL)\b", "", t)
    return tuple(sorted(re.findall(r"\d+(?:\.\d+)?", t), key=float))


bad, seen, total = [], {}, 0
for c in collect(sys.argv[1]):
    examples = []
    for pg in c["pages"]:
        for m in re.finditer(r'<section class="sm-ex".*?</section>', pg[3], re.S):
            s = m.group(0)
            title = re.sub("<[^>]+>", "", re.search(r"<h3[^>]*>(.*?)</h3>", s, re.S).group(1))
            given = " ".join(re.findall(r'<div class="sm-card">.*?</div>', s, re.S)) + " ".join(re.findall(r"<b>Find</b>.*?</div>", s, re.S))
            examples.append((title, set(nums(given))))
    for q in c["bank"].q:
        total += 1
        k, n = (c["n"], q["n"]), nums(q.get("fresh") or q["stem"])
        if q.get("opts"):
            size = [len(html.unescape(re.sub("<[^>]+>", "", o))) for o in q["opts"]]
            right = size.pop("abcd".index(q["ans"][0]))
            if right > 1.25 * max(size) and right > max(size) + 8:
                bad.append(f"Chapter {k[0]} Q{k[1]}: the right answer is clearly the longest one ({right} letters, the next is {max(size)})")
        if not n:
            continue
        plain = re.sub(r"<[^>]+>", "", q.get("fresh") or q["stem"])
        for title, given in examples:
            if len(set(n)) > 1 and set(n) <= given:
                bad.append(f"Chapter {k[0]} Q{k[1]} has the numbers of {title}: {plain[:110]}")
        if len(n) > 1:
            if n in seen and not (k in ON_PURPOSE and seen[n] in ON_PURPOSE):
                bad.append(f"Chapter {k[0]} Q{k[1]} has the numbers of Chapter {seen[n][0]} Q{seen[n][1]}: {plain[:110]}")
            seen.setdefault(n, k)
print("\n".join(bad))
print(f"{total} questions checked, {len(bad)} with reused numbers or an answer that stands out")
sys.exit(bool(bad))
