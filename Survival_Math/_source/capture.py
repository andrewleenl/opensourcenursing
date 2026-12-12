"""Collect every chapter's pages, questions and terms without building any web page."""
import importlib
from lib import Shell

class Capture(Shell):
    def chapter(self, n, desc, intro, pages, bank, terms, tool=None, search_hint="", extra_data=None, how=None, flat=False):
        return {"n": n, "desc": desc, "intro": intro, "pages": pages, "bank": bank, "terms": terms, "tool": tool, "extra": extra_data or {}}

def collect(ref):
    shell = Capture(ref)
    out = []
    for name in [f"ch{n:02d}" for n in range(1, 16)] + ["appA"]:
        mod = importlib.import_module(name)
        _, doc, _ = mod.build(shell)
        out.append(doc)
    return out
