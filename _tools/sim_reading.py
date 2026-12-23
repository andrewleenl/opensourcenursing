"""Writes the "Read more" list (sim_reading.json) into the three simulators, for the end of each simulation,
and the list of simulations in ehrsim.html into the Search page.
Run from anywhere: python _tools/sim_reading.py      (add --check to test without writing)
It stops if a section title is not found. The simulators show the list with readMore() in their own code."""
import glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = {"Ch": ("Medical-Surgical_Nursing", "Medical-Surgical Nursing"), "CN": ("Clinical_Nursing_Skills", "Clinical Nursing Skills"), "SM": ("Survival_Math", "Survival Math")}
seen = {}


def chapter(key):
    if key not in seen:
        folder, book = BOOK[key[:2]]
        path = glob.glob(os.path.join(ROOT, folder, key + "_*.html"))[0]
        text = open(path, encoding="utf-8").read()
        D = json.loads(re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>', text, re.S)[1])
        name = str(D["meta"].get("label") or "Chapter %s" % D["meta"].get("chapter")).split(":")[0]
        pages = [(p["id"], re.sub(r"^[\dA-Z]{1,2}\.\d+\s*", "", html.unescape(re.sub(r"<[^>]+>", "", p.get("title", ""))))) for p in D["pages"]]
        seen[key] = ("%s/%s" % (folder, os.path.basename(path)[:-5]), "%s, %s" % (book, name), pages)
    return seen[key]


def row(target):
    key, start = target.split(" ", 1)
    address, where, pages = chapter(key)
    hit = [p for p in pages if p[1].startswith(start)]
    if len(hit) != 1:
        sys.exit("sim_reading.json: %s has %d sections that start with %r" % (key, len(hit), start))
    return ["%s#%s" % (address, hit[0][0]), hit[0][1], where]


want = json.load(open(os.path.join(ROOT, "_tools", "sim_reading.json"), encoding="utf-8"))
for name, use in (("ehrsim.html", "ehrsim"), ("ehrsim-fr.html", "ehrsim"), ("loyalist.html", "loyalist")):
    path = os.path.join(ROOT, name)
    old = open(path, encoding="utf-8", newline="").read()
    data = json.dumps({k: [row(t) for t in v] for k, v in want[use].items()}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    new, n = re.subn(r'(<script id="sim-reading" type="application/json">).*?(</script>)', lambda m: m[1] + data + m[2], old, flags=re.S)
    if n != 1:
        sys.exit("%s: the place for the list was not found" % name)
    ids = set(re.findall(r"^\s*id: '([\w-]+)', n: \d+", old, re.M))
    lost = [k for k in want[use] if ids and k not in ids]
    print("%s: %d simulations with reading%s%s" % (name, len(want[use]), "" if new != old else " (no change)", "; not in the file: " + ", ".join(lost) if lost else ""))
    if new != old and "--check" not in sys.argv:
        open(path, "w", encoding="utf-8", newline="").write(new)

# the Search page: [id, opening title, full title, skills] for each simulation
sim = open(os.path.join(ROOT, "ehrsim.html"), encoding="utf-8").read()
STR = r"'((?:[^'\\]|\\.)*)'"
words = want["_search_words"]
found = re.findall(r"\n  id: '([\w-]+)', n: \d+, units: \[[^\]]*\], title: " + STR + r", minutes.*?\n  card: \[" + STR + r".*?\n  skills: " + STR, sim, re.S)
rows = [[i] + [x.replace("\\'", "'") for x in (card, title, skills + ", " + words.get(i, ""))] for i, title, card, skills in found]
count = len(re.findall(r"\n  id: '[\w-]+', n: \d+, units", sim))
if len(rows) != count:
    sys.exit("ehrsim.html: it has %d simulations, but %d were read" % (count, len(rows)))
path = os.path.join(ROOT, "search.html")
old = open(path, encoding="utf-8", newline="").read()
data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
new, n = re.subn(r'(<script id="sim-list" type="application/json">).*?(</script>)', lambda m: m[1] + data + m[2], old, flags=re.S)
if n != 1:
    sys.exit("search.html: the place for the list was not found")
print("search.html: %d simulations%s" % (len(rows), "" if new != old else " (no change)"))
if new != old and "--check" not in sys.argv:
    open(path, "w", encoding="utf-8", newline="").write(new)
