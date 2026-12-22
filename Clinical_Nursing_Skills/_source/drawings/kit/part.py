"""Pictures made with the kit are kept in parts/, so that the drawing scripts run without the 3D tools.
part(name, make) reads parts/name.json, or calls make() when the file is missing or --rebuild is given.
make() returns (svg, {anchor name: (x, y)})."""
import json, os, sys
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts")
def part(name, make, fresh=None):
    p = os.path.join(DIR, name + ".json")
    if os.path.exists(p) and not (fresh if fresh is not None else "--rebuild" in sys.argv):
        d = json.load(open(p, encoding="utf-8")); return d["svg"], {k: tuple(v) for k, v in d["at"].items()}
    svg, at = make(); at = {k: [float(x) for x in v] for k, v in at.items()}; os.makedirs(DIR, exist_ok=True)
    json.dump({"svg": svg, "at": at}, open(p, "w", encoding="utf-8")); return svg, {k: tuple(v) for k, v in at.items()}
