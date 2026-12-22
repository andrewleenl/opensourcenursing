"""Figures for chapters other than 13: reads figures_chNN.py + figures_chNN.json and writes the credit lines."""
import importlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OWN = "https://creativecommons.org/licenses/by-nc-sa/4.0/"

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

def photo_credit(it):
    """A photo from an open textbook, or a figure made by photo_figures.py: the source is given by hand in figures_chNN.py."""
    note = f' {esc(it["change"])}' if it.get("change") else ""
    def one(s): return (f'"{esc(s["title"])}" by {esc(s["author"])}, {s.get("prep", "in")} <a href="{esc(s["url"])}">{esc(s["place"])}</a>, '
                        f'<a href="{esc(s["licence_url"])}">{esc(s["licence"])}</a>')
    s = it["source"]
    if isinstance(s, list):  # a figure made from pictures by different people: one credit for each, in order
        return f'{s[0].get("kind", "Photos")}: ' + "; ".join(one(x) for x in s) + f'.{note}'
    return f'{s.get("kind", "Photo")}: {one(s)}.{note}'

def credit(it):
    if it.get("source"): return photo_credit(it)
    if not it.get("commons_title"):
        raise SystemExit(f"{it['slug']}: no source. Every figure in this book is an open image made by someone else; never draw one.")
    t = it["commons_title"]
    page = "https://commons.wikimedia.org/wiki/File:" + t.replace(" ", "_").replace("&", "%26").replace("?", "%3F")
    lic = esc(it["licence"]) if not it.get("licence_url") else f'<a href="{esc(it["licence_url"])}">{esc(it["licence"])}</a>'
    note = f' {esc(it["change"])}' if it.get("change") else ""
    return f'Image: "{esc(t.rsplit(".", 1)[0])}" by {esc(it["author"])}, via <a href="{esc(page)}">Wikimedia Commons</a>, {lic}.{note}'

def load(ch):
    src = importlib.import_module(f"figures_ch{ch}").FIGS
    meta = {i["slug"]: i for i in json.load(open(os.path.join(HERE, f"figures_ch{ch}.json"), encoding="utf-8"))}
    missing = set(src) - set(meta)
    assert not missing, f"run resolve_figures.py {ch}: no details for {missing}"
    return {s: dict(file=meta[s]["file"], alt=f["alt"], cap=f["cap"], w=meta[s]["width"], h=meta[s]["height"], credit=credit(meta[s]))
            for s, f in src.items()}
