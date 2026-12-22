"""Download the open-licensed figures for one chapter of Clinical Nursing Skills.

Run from the website folder (the one that holds index.html), giving the chapter number:
    python Clinical_Nursing_Skills\\_source\\download_figures.py 13

It reads figures_chNN.json (next to this script), asks Wikimedia Commons for each file
at the size the chapter uses (longest side 1600 px at most; SVGs as they are), saves them in
assets\\img\\cnsNN\\, checks each one, and prints a report. Python 3.8+, standard library only.
Files that are already there and the right size are skipped; add --force to download again.
"""
import json, os, struct, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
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

def crop(path, it):
    """Cut the picture to it["crop"]: left, top, right and bottom, as parts of the whole (0 to 1)."""
    from PIL import Image
    im = Image.open(path); im.load()
    l, t, r, b = it["crop"]
    im = im.crop((round(l * im.width), round(t * im.height), round(r * im.width), round(b * im.height)))
    if path.lower().endswith((".jpg", ".jpeg")):
        im.convert("RGB").save(path, quality=90, optimize=True, progressive=True)
    else:
        im.save(path)
    return im.size

def shrink(data, it, dest):
    """Resize to the chapter's size if Pillow is installed; otherwise keep the larger file."""
    try:
        from PIL import Image
        import io
    except ImportError:
        open(dest, "wb").write(data); return "kept larger size (pip install pillow to resize)"
    im = Image.open(io.BytesIO(data))
    if im.format == "PNG" and dest.lower().endswith(".jpg"):      # a PNG that the book keeps as a much smaller JPEG
        im.convert("RGB").resize((it["width"], it["height"]), Image.LANCZOS).save(dest, quality=90, subsampling=0, optimize=True, progressive=True)
        return "changed to JPEG"
    if im.width <= it["width"] + 2:
        open(dest, "wb").write(data); return ""
    im = im.resize((it["width"], it["height"]), Image.LANCZOS)
    if dest.lower().endswith((".jpg", ".jpeg")):
        im.convert("RGB").save(dest, quality=85, optimize=True, progressive=True)
    else:
        im.save(dest)
    return "resized to %dx%d" % (it["width"], it["height"])

def fetch(it, out, force):
    """Download and check one figure. Returns (worked, message)."""
    dest = os.path.join(out, it["file"])
    svg = it["file"].endswith(".svg")
    if os.path.exists(dest) and not force:
        s = size_of(open(dest, "rb").read())
        if s and (svg or same_shape(s, it)):
            return True, "already there"
    whole = it
    if it.get("crop"):                           # the JSON holds the size after the crop: ask for the size before it
        l, t, r, b = it["crop"]
        it = dict(it, width=round(it["width"] / (r - l)), height=round(it["height"] / (b - t)))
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
            return False, "FAILED: licence is now " + lic
        data = get(ii["url"] if svg else ii.get("thumburl", ii["url"]))
        s = size_of(data)
        if not s:
            return False, "FAILED: not a PNG, JPEG or SVG file"
        if svg:
            open(dest, "wb").write(data)
            return True, "saved (%s)" % lic
        if not same_shape(s, it):
            return False, "FAILED: got %sx%s, expected %sx%s" % (s[0], s[1], it["width"], it["height"])
        done = shrink(data, it, dest)
        if whole.get("crop"):
            done += " cropped to %dx%d" % crop(dest, whole)
        return True, "saved %sx%s (%s) %s" % (s[0], s[1], lic, done)
    except Exception as e:
        return False, "FAILED: %s" % e

def main():
    force = "--force" in sys.argv
    nums = [a for a in sys.argv[1:] if a.isdigit()]
    if not nums:
        sys.exit("Give the chapter number, for example: python Clinical_Nursing_Skills\\_source\\download_figures.py 13")
    ch = "%02d" % int(nums[0])
    OUT = os.path.join("assets", "img", "cns" + ch)
    items = json.load(open(os.path.join(HERE, "figures_ch%s.json" % ch), encoding="utf-8"))
    items = [i for i in items if i.get("commons_title") and "/" not in i["file"]]   # original drawings are already on disk
    os.makedirs(OUT, exist_ok=True)
    ok, bad = 0, []
    with ThreadPoolExecutor(3) as pool:          # three at a time: quick, and polite to Commons
        for it, (good, msg) in zip(items, pool.map(lambda it: fetch(it, OUT, force), items)):
            print("  %s %s" % (it["file"], msg))
            if good:
                ok += 1
            else:
                bad.append((it["file"], msg))
    print("\n%d of %d figures ready in %s" % (ok, len(items), OUT))
    for f, e in bad:
        print("  problem:", f, "-", e)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
