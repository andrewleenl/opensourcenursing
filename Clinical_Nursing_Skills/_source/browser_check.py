"""Open a built chapter in Edge (Playwright) and go through every page.

    python browser_check.py ..\\CNS13_Injections.html [SCREENSHOT_FOLDER]

Checks, at desktop width in light theme and phone width in dark theme: console errors, figures that fail to load,
sideways scrolling, and (once) that a right answer is marked correct in every question. With a folder, saves one
screenshot per page. Needs: pip install playwright (uses the installed Microsoft Edge).
"""
import concurrent.futures as cf, json, os, pathlib, re, sys
from playwright.sync_api import sync_playwright

def run(path, mode, shots):
    phone = mode == "phone"
    probs = []
    D = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(path, encoding="utf-8").read(), re.S).group(1).replace("<\\/", "</"))
    url = pathlib.Path(path).resolve().as_uri()
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        pg = b.new_page(viewport={"width": 390 if phone else 1200, "height": 844 if phone else 900}, color_scheme="dark" if phone else "light")
        pg.on("console", lambda m: probs.append(f"{mode}: console {m.type}: {m.text[:200]}") if m.type == "error" and "ERR_" not in m.text else None)
        pg.on("pageerror", lambda e: probs.append(f"{mode}: page error: {str(e)[:200]}"))
        pg.goto(url)
        for pd in D["pages"]:
            pg.evaluate("id=>{location.hash=id}", pd["id"])
            pg.wait_for_function("t=>document.title.includes(t)||t==='Start here'", arg=pd["title"][:30], timeout=8000)
            bad = pg.evaluate("""async()=>{const r=[];for(const i of document.querySelectorAll('main img')){i.loading='eager';
                try{await i.decode()}catch(e){r.push(i.getAttribute('src'))}} return r}""")
            probs += [f"{mode}: {pd['id']}: image did not load: {x}" for x in bad]
            over = pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
            if over > 2: probs.append(f"{mode}: {pd['id']}: page scrolls sideways by {over}px")
            if pd.get("qids") and not phone:
                for q in [x for x in D["questions"] if x["id"] in pd["qids"]]:
                    c = pg.locator(f"#card-{q['id']}")
                    t = q["type"]
                    if t == "calc": c.locator(".num").fill(q["key"][0])
                    elif t == "cloze":
                        for i, a in enumerate(q["key"]): c.locator("select").nth(i).select_option(index=int(a) + 1)
                    elif t == "order":
                        for i, a in enumerate(q["key"]): c.locator("select").nth("abcdefghij".index(a)).select_option(index=i + 1)
                    elif t == "matrix":
                        for i, a in enumerate(q["key"]): c.locator(f"input[name='m-{q['id']}-{i}'][value='{a}']").check()
                    else:
                        for a in q["key"]: c.locator(f"input[value='{a}']").check()
                    c.get_by_role("button", name="Check answer").click()
                    if "Correct" not in c.locator(".verdict").inner_text(): probs.append(f"{q['id']}: key not marked correct")
            if shots:
                pg.screenshot(path=os.path.join(shots, f"{mode}_{pd['id']}.png"), full_page=True)
        b.close()
    return probs

if __name__ == "__main__":
    shots = sys.argv[2] if len(sys.argv) > 2 else None
    if shots: os.makedirs(shots, exist_ok=True)
    with cf.ThreadPoolExecutor(2) as ex:
        probs = [x for r in ex.map(lambda m: run(sys.argv[1], m, shots), ("desktop", "phone")) for x in r]
    for x in probs: print("PROBLEM:", x)
    print(len(probs), "browser problems"); sys.exit(1 if probs else 0)
