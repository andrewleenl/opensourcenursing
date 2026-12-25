"""Checks what the chapters say, after an edit. It reads the files and changes nothing.

    python _tools/check_content.py            all three books (a few seconds)
    python _tools/check_content.py Ch05 SM06  only these chapters

Every question: the explanation names the same answer as the answer key; no two options are the same; a calculation's
answer appears in its worked solution.
Every page and solution: written sums (80 ÷ 40 × 1 = 2) are right; links lead to a page or file that exists; pictures exist and have a description; no word is typed twice.
A line that starts with "?" is worth a look and may be fine. The others are mistakes. Ends with exit code 1 if it finds any.
"""
import glob
import html
import json
import os
import re
import sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.stdout.reconfigure(encoding="utf-8")
BOOKS = ("Medical-Surgical_Nursing/Ch[0-9][0-9]_*.html", "Clinical_Nursing_Skills/CNS*_*.html", "Survival_Math/SM*_*.html")
FINE = {"had had", "that that", "on on"}      # doubled words that are good English
LETTERS = r"((?:\b[A-J]\b(?:,\s*(?:and\s+)?|\s+and\s+)?)+)"
NUMBER = r"(?:\d{1,3}(?:[, \u202f]\d{3})+|\d+)(?:\.\d+)?"
UNIT = r"(?: ?(?!x\b)[a-zA-Zµ%]{1,12}(?:/[a-zA-Z]{1,8}){0,2})?"
SUM = re.compile(r"(?<![\d×÷/−+(-] )(?<![\d.,(×÷/−+-])(%s%s(?: ?[×÷] ?%s%s)+) ?= ?(%s)" % (NUMBER, UNIT, NUMBER, UNIT, NUMBER))


def plain(h, gap=" "):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", gap, h or ""))).strip()


def number(x):
    try:
        return float(re.sub(r"[, \u202f]", "", str(x[0] if isinstance(x, list) else x)))
    except (ValueError, IndexError):
        return None


def data(path):
    with open(path, encoding="utf-8") as fh:
        return json.loads(re.search(r'<script[^>]*\bid="data"[^>]*>(.*?)</script>', fh.read(), re.S)[1])


def check_question(q, say):
    why, key = plain(q.get("rat")), q.get("ans")
    if isinstance(key, list) and key and q.get("opts") and all(re.fullmatch("[a-j]", str(k)) for k in key) \
            and q.get("type") in (None, "mc", "sata"):
        right = {k.upper() for k in key}
        if any(ord(k) - 65 >= len(q["opts"]) for k in right):
            say("the key %s is beyond the last option" % sorted(right))
        named = set()
        for m in re.finditer(LETTERS + r"\s*(?:is|are) (?:the )?(?:correct|right|best)\b", why):
            named |= set(re.findall(r"\b[A-J]\b", m[1]))
        # "Which statement shows a need for further teaching?": the true statements are called correct, and are not the key
        if named - right and not re.search(r"further teaching|more teaching|misunderst|not (?:correct|true|safe)|incorrect", plain(q["stem"])):
            say("the explanation calls %s correct, but the key is %s" % (sorted(named - right), sorted(right)))
        for m in re.finditer(LETTERS + r"\s*(?:is|are) (?:incorrect|wrong)\b", why):
            both = set(re.findall(r"\b[A-J]\b", m[1])) & right
            if both:
                say("the explanation calls %s incorrect, but it is in the key" % sorted(both))
        options = [plain(o).lower() for o in q["opts"]]
        if len(set(options)) < len(options):
            say("two options are the same")
    if q.get("type") in ("calc", "num"):
        value = number(q.get("key") if q["type"] == "calc" else key)
        if value is None:
            say("the answer is not a number")
        elif value not in {number(n) for n in re.findall(NUMBER, why)}:
            say("the answer %g is not in the worked solution" % value)
    check_sums(why, say)


def check_sums(why, say):
    for m in SUM.finditer(why):      # worked from left to right, as on a calculator
        z, c, places = None, number(m[2]), len(m[2].partition(".")[2])
        for op, n in re.findall(r"([×÷]?) ?(%s)" % NUMBER, m[1]):
            z = number(n) if z is None else z * number(n) if op == "×" else z / (number(n) or 1)
        after = why[m.end():m.end() + 2].strip()
        if after[:1] == "%":
            z *= 100
        if after[:1] in ("…", ".") and abs(z - c) < 10 ** -places:      # 77.7272…: cut off, not rounded
            continue
        if abs(z - c) > .5000001 * 10 ** -places:
            say("this sum does not work out: %s (it makes %.6g)" % (m[0], z), maybe=abs(z - c) <= .02 * abs(z))


def main():
    only = [a.lower() for a in sys.argv[1:]]
    pages, found, looked = {}, [0, 0], [0, 0, 0, 0, 0]

    def ids(path):
        if path not in pages:
            d = data(path)
            text = json.dumps(d, ensure_ascii=False).replace('\\"', '"')
            pages[path] = {p["id"] for p in d["pages"]} | set(re.findall(r'\bid="([^"]+)"', text)) | {"main", "content", ""}
        return pages[path]
    for pattern in BOOKS:
        for path in sorted(glob.glob(pattern)):
            path = path.replace("\\", "/")
            name = os.path.basename(path).split("_")[0]
            if only and name.lower() not in only:
                continue
            d = data(path)
            looked[0] += 1
            parts = [(p["id"], p.get("html") or p.get("body") or p.get("content") or "") for p in d["pages"]]
            pages_only = {where for where, h in parts}
            for q in d["questions"]:
                looked[1] += 1
                looked[4] += len(SUM.findall(plain(q.get("rat"))))

                def say(what, maybe=False, where=q["id"]):
                    found[maybe] += 1
                    print("%s%s %s: %s" % ("? " if maybe else "", name, where, what))
                check_question(q, say)
                parts.append((q["id"], " ".join([q.get("stem") or "", q.get("rat") or ""] + [o for o in q.get("opts") or [] if isinstance(o, str)])))
            for where, h in parts:
                def say(what, maybe=False, where=where):
                    found[maybe] += 1
                    print("%s%s %s: %s" % ("? " if maybe else "", name, where, what))
                for u in re.findall(r'<a\b[^>]*?\bhref="([^"]+)"', h):
                    if re.match(r"[a-z]+:|//", u):
                        continue
                    looked[2] += 1
                    file, _, anchor = html.unescape(u).partition("#")
                    file = file.split("?")[0]
                    target = os.path.normpath((file.lstrip("/") if file.startswith("/") else os.path.join(os.path.dirname(path), file)) if file else path).replace("\\", "/")
                    real = next((t for t in (target, target + ".html", target + "/index.html") if os.path.isfile(t)), None)
                    if not real:
                        say("the link %s leads nowhere" % u)
                    elif file.endswith(".html"):
                        say("the link %s is redirected: run optimize_site.py" % u)
                    elif anchor and re.search(r"/(Ch|CNS|SM)\w\w_", real) and anchor not in ids(real):
                        say("the link %s opens a chapter that has no such page" % u)
                for tag in re.findall(r"<img\b[^>]*>", h):
                    looked[3] += 1
                    src = re.search(r'\bsrc="([^"]+)"', tag)
                    if src and not re.match(r"[a-z]+:", src[1]) and not os.path.isfile(os.path.join(os.path.dirname(path), html.unescape(src[1]).split("?")[0])):
                        say("the picture %s is missing" % src[1])
                    if not re.search(r"\balt=", tag):
                        say("a picture has no description: %s" % (src[1] if src else tag[:60]))
                if where not in ("references", "about"):
                    if where in pages_only:
                        looked[4] += len(SUM.findall(plain(h, " ¶ ")))
                        check_sums(plain(h, " ¶ "), say)
                    for m in re.finditer(r"\b([A-Za-z]{2,}) \1\b(?!-)", plain(h, " ¶ ")):
                        if m[0].lower() not in FINE:
                            say('"%s" is typed twice' % m[1], maybe=True)
    print("%d chapters, %d questions, %d links, %d pictures, %d sums: %d mistakes, %d to look at." % (*looked, found[0], found[1]))
    return 1 if found[0] else 0


if __name__ == "__main__":
    sys.exit(main())
