"""Small helpers for the book's original drawings: site colours, Atkinson Hyperlegible, text at least 15 px at 960 px wide."""
import os, sys, textwrap
NAVY, RED, GREEN, GREY, PALE, TINT = "#1E3A5F", "#B3261E", "#2F6B4F", "#444444", "#EEF3F8", "#FBEDEC"
F = 'font-family="Atkinson Hyperlegible Next, Atkinson Hyperlegible, Arial, sans-serif"'
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "img")

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def text(x, y, s, size=17, fill=NAVY, anchor="middle", bold=False, wrap=None, lead=1.28):
    """s may be a list of lines or a string wrapped at `wrap` characters; y is the first baseline."""
    lines = s if isinstance(s, list) else textwrap.wrap(s, wrap) if wrap else [s]
    b = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {F} font-size="{size}" fill="{fill}"{b}>' + "".join(
        f'<tspan x="{x}" dy="{0 if i == 0 else round(size * lead, 1)}">{esc(l)}</tspan>' for i, l in enumerate(lines)) + "</text>"

def rect(x, y, w, h, fill=PALE, stroke=NAVY, r=10, sw=2): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def boxed(x, y, w, h, s, size=17, fill=PALE, stroke=NAVY, color=NAVY, bold=False, wrap=None):
    lines = s if isinstance(s, list) else textwrap.wrap(s, wrap or int(w / (size * 0.52)))
    return rect(x, y, w, h, fill, stroke) + text(x + w / 2, y + h / 2 - (len(lines) - 1) * size * 1.28 / 2 + size * 0.35, lines, size, color, bold=bold)

def arrow(x1, y1, x2, y2, color=NAVY, sw=3): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" marker-end="url(#a{color[1:]})"/>'

def kit_drawings():
    """Files that technique.py draws from the parts kit. The older scripts still hold their first versions, and may not write over them."""
    import re
    return {n for n in re.findall(r"cns\d+/[a-z0-9_]+\.svg", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "technique.py"), encoding="utf-8").read())} | {"cns03/cns03_tilt30.svg", "cns04/cns04_tilt30.svg"}

def save(path, w, h, title, desc, parts):
    if path in kit_drawings() and os.path.basename(sys.argv[0]) != "technique.py": print("kept", path, "(drawn by technique.py)"); return
    marks = "".join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in (NAVY, RED, GREEN, GREY))
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">\n<title id="t">{esc(title)}</title>\n<desc id="d">{esc(desc)}</desc>\n'
         f'<defs>{marks}</defs><rect width="{w}" height="{h}" fill="#ffffff"/>\n' + "\n".join(parts) + "\n</svg>\n")
    p = os.path.join(IMG, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(s); print("wrote", path)
