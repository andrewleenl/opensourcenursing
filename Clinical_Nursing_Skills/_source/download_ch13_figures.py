"""Download the open-licensed figures for Clinical Nursing Skills, Chapter 13 (Injections).

Run from the website folder (the one that holds index.html):
    python Clinical_Nursing_Skills\\_source\\download_ch13_figures.py

It reads figures_ch13.json (next to this script), asks Wikimedia Commons for each file
at the size the chapter uses (longest side 1600 px at most; SVGs as they are), saves them in
assets\\img\\cns13\\, checks each one, and prints a report. Python 3.8+, standard library only.
Files that are already there and the right size are skipped; add --force to download again.
"""
import json, os, struct, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join("assets", "img", "cns13")
UA = "OpenSourceNursing-figure-fetch/1.0 (https://opensourcenursing.ca; andrew@opensourcenursing.ca)"
API = "https://commons.wikimedia.org/w/api.php"

def get(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))

def size_of(data):
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    if data[:2] == b"\xff\xd8":
        i = 2
        while i < len(data):
            if data[i] != 0xFF:
                i += 1; continue
            m = data[i + 1]
            if m in (0xC0, 0xC1, 0xC2, 0xC3):
                h, w = struct.unpack(">HH", data[i + 5:i + 9]); return w, h
            seg = struct.unpack(">H", data[i + 2:i + 4])[0]; i += 2 + seg
    if b"<svg" in data[:4000]:
        return ("svg", "svg")
    return None

def same_shape(s, it):
    """Commons now serves thumbnails in fixed widths (for example 1280 or 1920 px), or the original if it is
    smaller, so accept any size with the expected proportions, no smaller than the target."""
    w, h = s
    return w >= it["width"] - 2 and abs(w / h - it["width"] / it["height"]) < 0.01

def shrink(data, it, dest):
    """Resize to the chapter's size if Pillow is installed; otherwise keep the larger file."""
    try:
        from PIL import Image
        import io
    except ImportError:
        open(dest, "wb").write(data); return "kept larger size (pip install pillow to resize)"
    im = Image.open(io.BytesIO(data))
    if im.width <= it["width"] + 2:
        open(dest, "wb").write(data); return ""
    im = im.resize((it["width"], it["height"]), Image.LANCZOS)
    if dest.lower().endswith((".jpg", ".jpeg")):
        im.convert("RGB").save(dest, quality=85, optimize=True, progressive=True)
    else:
        im.save(dest)
    return "resized to %dx%d" % (it["width"], it["height"])

def cut(dest, box):
    """Keep part of the picture, as in figures.CROP: left, top, right and bottom, as parts of the whole (0 to 1)."""
    from PIL import Image
    im = Image.open(dest); l, t, r, b = box
    im = im.crop((round(l * im.width), round(t * im.height), round(r * im.width), round(b * im.height)))
    (im.convert("RGB").save(dest, quality=85, optimize=True, progressive=True) if dest.lower().endswith((".jpg", ".jpeg")) else im.save(dest))
    return " cropped to %dx%d" % im.size

def cropped(it, box):
    l, t, r, b = box
    return dict(it, width=round(it["width"] * (r - l)), height=round(it["height"] * (b - t)))

def main():
    sys.path.insert(0, HERE)
    from figures import CROP
    force = "--force" in sys.argv
    items = json.load(open(os.path.join(HERE, "figures_ch13.json"), encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    ok, bad = 0, []
    for it in items:
        dest = os.path.join(OUT, it["file"])
        svg = it["file"].endswith(".svg")
        if os.path.exists(dest) and not force:
            s = size_of(open(dest, "rb").read())
            box = CROP.get(it.get("slug"))
            if s and (svg or same_shape(s, cropped(it, box) if box else it)):
                print("  skip  ", it["file"]); ok += 1; continue
        q = {"action": "query", "format": "json", "formatversion": "2", "prop": "imageinfo",
             "iiprop": "url|size|extmetadata", "iiextmetadatafilter": "LicenseShortName",
             "titles": "File:" + it["commons_title"]}
        if not svg:
            q["iiurlwidth"] = str(it["width"])
        try:
            info = json.loads(get(API + "?" + urllib.parse.urlencode(q)))
            ii = info["query"]["pages"][0]["imageinfo"][0]
            lic = ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
            if "ND" in lic:
                raise RuntimeError("licence is now " + lic)
            url = ii["url"] if svg else ii.get("thumburl", ii["url"])
            data = get(url)
            s = size_of(data)
            if not s:
                raise RuntimeError("not a PNG, JPEG or SVG file")
            note = ""
            if svg:
                open(dest, "wb").write(data)
            else:
                if not same_shape(s, it):
                    raise RuntimeError("got %sx%s, expected %sx%s" % (s[0], s[1], it["width"], it["height"]))
                note = shrink(data, it, dest)
                if CROP.get(it.get("slug")):
                    note += cut(dest, CROP[it["slug"]])
            print("  saved ", it["file"], "%sx%s" % s, "(" + lic + ")", note); ok += 1
            time.sleep(0.5)
        except Exception as e:
            bad.append((it["file"], str(e))); print("  FAILED", it["file"], "-", e)
    print("\n%d of %d figures ready in %s" % (ok, len(items), OUT))
    for f, e in bad:
        print("  problem:", f, "-", e)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
