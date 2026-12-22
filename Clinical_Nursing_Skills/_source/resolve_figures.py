"""Look up every figure of a chapter on Wikimedia Commons and write figures_chNN.json.

    python Clinical_Nursing_Skills\\_source\\resolve_figures.py 02

figures_chNN.py holds FIGS = {slug: dict(title="Commons file name.jpg", alt="...", cap="...")}.
Original drawings have own="cnsNN_slug.svg" instead of title. Optional: author="..." when Commons has no clean
author name; change="Cropped." when the image was altered; crop=(left, top, right, bottom), each from 0 to 1, to
use only part of it (the credit line then says "Cropped.").
A photo from an open textbook, or a figure made by photo_figures.py, has photo="cnsNN_slug_photo.jpg" and source=dict(title=,
author=, url=, place=, licence=, licence_url=) instead of title. Nothing is looked up: check the licence on the source page first.
Stops on any licence other than public domain, CC0, CC BY or CC BY-SA, and on images under 800 x 500 px
(either way round). Standard library only.
"""
import html, importlib, json, os, re, sys, urllib.parse
from download_figures import API, HERE, get
sys.stdout.reconfigure(encoding="utf-8")

OK = re.compile(r"^(public domain|pd\b|cc0|cc[- ]by(-nc)?(-sa)?[- ]\d)", re.I)

def clean(s):
    s = html.unescape(re.sub(r"<style.*?</style>|<[^>]+>", " ", s or "", flags=re.S))
    return re.sub(r"\s+", " ", s).strip()

def lookup(titles):
    out = {}
    for i in range(0, len(titles), 40):
        q = {"action": "query", "format": "json", "formatversion": "2", "prop": "imageinfo", "redirects": "1",
             "iiprop": "size|mime|extmetadata", "iiextmetadatafilter": "LicenseShortName|LicenseUrl|Artist|Credit",
             "titles": "|".join("File:" + t for t in titles[i:i + 40])}
        d = json.loads(get(API + "?" + urllib.parse.urlencode(q)))["query"]
        back = {x["to"]: x["from"] for x in d.get("normalized", []) + d.get("redirects", [])}
        for p in d["pages"]:
            if "imageinfo" in p:
                for name in (p["title"], back.get(p["title"], "")):
                    out[name[5:]] = p["imageinfo"][0]
    return out

def main(ch):
    sys.path.insert(0, HERE)
    F = importlib.import_module(f"figures_ch{ch}").FIGS
    info = lookup([f["title"] for f in F.values() if f.get("title")])
    items, bad = [], []
    for slug, f in F.items():
        if f.get("own"):
            s = open(os.path.join(HERE, "..", "..", "assets", "img", f"cns{ch}", f["own"]), encoding="utf-8").read(1500)
            w, h = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups()
            items.append(dict(slug=slug, commons_title=None, file=f["own"], width=round(float(w)), height=round(float(h)),
                              licence="CC BY-NC-SA 4.0", author="Andrew Lee")); continue
        if f.get("photo"):
            from PIL import Image
            s = f["source"]; w, h = Image.open(os.path.join(HERE, "..", "..", "assets", "img", f"cns{ch}", f["photo"])).size
            for x in (s if isinstance(s, list) else [s]):
                if not OK.match(x["licence"]) or re.search(r"\bND\b", x["licence"]): bad.append(f"{slug}: licence not allowed: {x['licence']!r}")
            if max(w, h) < 800 or min(w, h) < 500: bad.append(f"{slug}: too small: {w}x{h}")
            items.append(dict(slug=slug, commons_title=None, file=f["photo"], width=w, height=h, licence="; ".join(x["licence"] for x in (s if isinstance(s, list) else [s])), author="; ".join(x["author"] for x in (s if isinstance(s, list) else [s])),
                              source=s, **({"change": f["change"]} if f.get("change") else {}))); continue
        ii = info.get(f["title"])
        if not ii:
            bad.append(f"{slug}: not found on Commons: {f['title']}"); continue
        x = ii["extmetadata"]; lic = clean(x.get("LicenseShortName", {}).get("value")); w, h = ii["width"], ii["height"]
        if not OK.match(lic) or re.search(r"\bND\b", lic):
            bad.append(f"{slug}: licence not allowed: {lic!r}")
        svg = ii["mime"] == "image/svg+xml"
        if not svg and (max(w, h) < 800 or min(w, h) < 500):
            bad.append(f"{slug}: too small: {w}x{h}")
        if ii["mime"] not in ("image/svg+xml", "image/png", "image/jpeg"):
            bad.append(f"{slug}: file type {ii['mime']}")
        k = min(1.0, (960 if svg else 1600) / max(w, h)) if not svg else 960 / max(w, h)
        if f.get("crop"):                                        # the part that is kept may be up to 1600 px
            l, t, r, b = f["crop"]
            k = min(1.0, 1600 / max(w * (r - l), h * (b - t)))
        ext = {"image/svg+xml": "svg", "image/png": "png"}.get(ii["mime"], "jpg")
        if f.get("crop"):                                        # the file holds the part that is kept
            l, t, r, b = f["crop"]
            w, h = w * (r - l), h * (b - t)
            f.setdefault("change", "Cropped.")
        author = f.get("author") or clean(x.get("Artist", {}).get("value"))
        if not author or len(author) > 90:
            bad.append(f"{slug}: give author= by hand; Commons says {author[:200]!r}")
        items.append(dict(slug=slug, commons_title=f["title"], file=f.get("file", f"cns{ch}_{slug}.{ext}"), width=round(w * k), height=round(h * k),
                          licence="Public domain" if re.match(r"public|pd", lic, re.I) else lic,
                          licence_url=x.get("LicenseUrl", {}).get("value") or None, author=author,
                          **({"change": f["change"]} if f.get("change") else {}), **({"crop": list(f["crop"])} if f.get("crop") else {}), alt=f["alt"], caption=f["cap"]))
    json.dump(items, open(os.path.join(HERE, f"figures_ch{ch}.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    for i in items:
        print(f"  {i['slug']:24} {i['width']}x{i['height']}  {i['licence']:14} {i['author'][:60]}")
    for b in bad:
        print("PROBLEM:", b)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main(f"{int(sys.argv[1]):02d}")
