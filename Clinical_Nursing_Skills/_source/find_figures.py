"""Search Wikimedia Commons for open figures and lay the results out on numbered contact sheets to look at.

    python find_figures.py OUTDIR "hand washing nurse" "cat:Hand washing" "N95 respirator" ...

A search term, cat:NAME for a category, or title:FILE NAME.jpg for one file. Add --list to write list.txt only, without
downloading thumbnails (fast; then make sheets of just the promising titles with title:...). Keeps only public domain, CC0, CC BY and CC BY-SA images of at least
800 x 500 px (or SVG). Writes OUTDIR/sheet_N.jpg (24 per sheet) and OUTDIR/list.txt. Needs Pillow.
"""
import concurrent.futures as cf, io, json, os, re, sys, textwrap, time, urllib.parse
from PIL import Image, ImageDraw
from download_figures import API, get
from resolve_figures import OK, clean

def query(term, limit=24):
    q = {"action": "query", "format": "json", "formatversion": "2", "prop": "imageinfo", "iiurlwidth": "330",
         "iiprop": "url|size|mime|extmetadata", "iiextmetadatafilter": "LicenseShortName|Artist|ImageDescription"}
    if term.startswith("cat:"):
        q.update(generator="categorymembers", gcmtitle="Category:" + term[4:], gcmtype="file", gcmlimit="200")
    elif term.startswith("title:"):
        q["titles"] = "File:" + term[6:]
    else:
        q.update(generator="search", gsrsearch=term + " filetype:bitmap|drawing", gsrnamespace="6", gsrlimit=str(limit))
    pages, cont = {}, {}
    while True:          # details come 50 files at a time: follow "continue" until every file has them
        for wait in (2, 4, 8, 15, 0):
            d = json.loads(get(API + "?" + urllib.parse.urlencode({**q, **cont})))
            if "error" not in d: break
            if not wait: raise RuntimeError(f"{term}: {d['error'].get('code')}")   # never report an API error as "no results"
            time.sleep(wait)
        for p in d.get("query", {}).get("pages", []):
            pages.setdefault(p["title"], {}).update(p)
        cont = d.get("continue", {})
        if not cont or "gsroffset" in cont or len(pages) > 1200: break
    return sorted(pages.values(), key=lambda p: p.get("index", 0))

def main(out, terms, listonly=False):
    os.makedirs(out, exist_ok=True)
    seen, keep = set(), []
    with cf.ThreadPoolExecutor(4) as ex:
        for term in terms:      # one search at a time: Commons refuses parallel searches
            try: pages = query(term)
            except RuntimeError as e: print("ERROR", e); continue
            n = 0
            for p in pages:
                ii = p.get("imageinfo", [None])[0]
                if not ii or p["title"] in seen: continue
                seen.add(p["title"])
                lic = clean(ii["extmetadata"].get("LicenseShortName", {}).get("value"))
                svg = ii["mime"] == "image/svg+xml"
                if ii["mime"] not in ("image/svg+xml", "image/png", "image/jpeg") or not OK.match(lic) or re.search(r"\bND\b", lic): continue
                if not svg and (max(ii["width"], ii["height"]) < 800 or min(ii["width"], ii["height"]) < 500): continue
                keep.append((p["title"][5:], ii, lic)); n += 1
            print(f"{n:3} kept of {len(pages):3}  {term}")
        def thumb(k):
            try: return Image.open(io.BytesIO(get(k[1].get("thumburl") or k[1]["url"]))).convert("RGBA")
            except Exception: return None
        ims = [] if listonly else list(ex.map(thumb, keep))
    W, H, C = 300, 275, 6
    with open(os.path.join(out, "list.txt"), "w", encoding="utf-8") as f:
        for i, (t, ii, lic) in enumerate(keep):
            f.write(f"{i}\t{t}\t{ii['width']}x{ii['height']}\t{lic}\t{clean(ii['extmetadata'].get('ImageDescription', {}).get('value'))[:160]}\n")
    if listonly: print(len(keep), "candidates listed in", out); return
    for s in range(0, len(keep), 24):
        part = list(enumerate(keep))[s:s + 24]
        sheet = Image.new("RGB", (W * C, H * ((len(part) + C - 1) // C)), "white"); dr = ImageDraw.Draw(sheet)
        for j, (i, (t, ii, lic)) in enumerate(part):
            x, y = (j % C) * W, (j // C) * H
            if ims[i]:
                im = ims[i].copy(); im.thumbnail((W - 8, H - 42)); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); sheet.paste(bg, (x + 4, y + 4))
            dr.text((x + 4, y + H - 36), f"[{i}] " + "\n".join(textwrap.wrap(t, 46)[:2]), fill="black")
        sheet.save(os.path.join(out, f"sheet_{s // 24}.jpg"), quality=80)
    print(len(keep), "candidates,", (len(keep) + 23) // 24, "sheets in", out)

if __name__ == "__main__":
    main(sys.argv[1], [a for a in sys.argv[2:] if a != "--list"], "--list" in sys.argv)
