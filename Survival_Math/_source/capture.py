"""Collect every chapter's pages, questions and terms without building any web page."""
import importlib
from lib import Shell

class Capture(Shell):
    def chapter(self, n, desc, intro, pages, bank, terms, tool=None, search_hint="", extra_data=None, how=None, flat=False, outcomes=None, extra_refs=""):
        import sets
        pages = sets.extend(n, pages, bank)
        return {"n": n, "desc": desc, "intro": intro, "pages": pages, "bank": bank, "terms": terms, "tool": tool, "extra": extra_data or {}, "outcomes": outcomes or "", "extra_refs": extra_refs}

def collect(ref):
    shell = Capture(ref)
    out = []
    for name in [f"ch{n:02d}" for n in range(1, 16)] + ["appA", "appB"]:
        mod = importlib.import_module(name)
        _, doc, _ = mod.build(shell)
        out.append(doc)
    return out
