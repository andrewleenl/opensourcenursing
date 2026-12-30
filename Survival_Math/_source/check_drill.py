"""Compare Endless Practice with this folder's own math.

    python check_drill.py ../SM15_The_Survival_Test.html

It opens the page in Playwright's Chrome, asks it for every question it can make, and stops with an error if an answer
is not the one worked out in drill.py. Needs: pip install playwright, then python -m playwright install chromium.
"""
import re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import drill

P = drill.problems()
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto(Path(sys.argv[1]).resolve().as_uri())
    got = pg.evaluate("a => a.map(x => SurvivalDrill.item(x[0], x[1], x[2]))", [list(x[:3]) for x in P])
    said = pg.evaluate("""a => a.map(q => q.slips.filter(s => Math.abs(s[0] - q.ans) > 1e-9).map(s => { const k = s[0] < 10 ? 100 : 10, v = Math.round(s[0] * k + 1e-9) / k; return v && Math.abs(v - s[0]) < .1 * s[0] ? SurvivalDrill.slip(q, v) : "skip"; }))""", got)
    b.close()
bad, twins = 0, set()
for (k, i, j, ans, unit), q in zip(P, got):
    if k in ("tab", "liq", "inj", "wt"):                    # the estimate must agree with the answer
        Q = drill.WT[i][5] if k == "wt" else {"tab": drill.TAB, "liq": drill.LIQ, "inj": drill.INJ}[k][i][6]
        exact = q.get("raw", q["ans"])
        assert q["est"]["side"] == (0 if abs(exact - Q) < 1e-9 else 1 if exact > Q else -1), (k, i, j, q["est"], exact)
    else:
        assert "est" not in q
    for v, why in q["slips"]:                              # a slip must never look like the right answer
        assert v > 0 and why.endswith("."), (k, i, j, v)
    for v, why in q["slips"]:                              # one number, two mistakes: the page would name only the first
        twin = [w for x, w in q["slips"] if abs(x - v) < 1e-9 and w != why]
        if twin and abs(v - q["ans"]) > 1e-9 and v < 1e5:
            twins.add((k, i, j, round(v, 4)))
    text = q["stem"] + q["rat"]
    wrong = abs(q["ans"] - ans) > 1e-9 or q["unit"].replace("(s)", "") != unit
    wrong = wrong or re.search(r"undefined|NaN|null|\{D\}|(?<![\d.])\.\d|\d\.\d*0(?!\d)(?!…)", re.sub("<[^>]+>", " ", text))
    if wrong:
        bad += 1
        print(k, i, j, "page:", q["ans"], q["unit"], "book:", ans, unit, "|", re.sub("<[^>]+>", " ", text)[:300])
print(f"{len(P)} Endless Practice questions checked, {bad} that do not match")
assert all(x for row in said for x in row), "a slip that the page does not explain"
assert not twins, ("one wrong number, two possible mistakes", sorted(twins)[:9])
same = sum(1 for q in got for v, _ in q["slips"] if abs(v - q["ans"]) < 1e-9)
print(f"{sum(len(q['slips']) for q in got)} common slips known, {same} give the right answer by luck and are never shown")
sys.exit(1 if bad else 0)
