"""Helpers for writing a Clinical Nursing Skills chapter."""

import re
import evidence

def tagged(caption, ev):
    """The evidence cell, with the kind of evidence under the sources (evidence_types.json). A step that points to another section of the book has no tag."""
    kinds, new = evidence.types(re.search(r"\d+", caption).group(0), ev)
    if new: raise ValueError(f"{caption[:40]}: give {new} a type in evidence_types.json")
    return ev + ('<span class="vh">. Type: </span><span class="evt">' + ", ".join(k if i == 0 else k[0].lower() + k[1:] for i, k in enumerate(kinds)) + "</span>" if kinds else "")

def steps(caption, rows):
    """rows: (critical, action, reason, evidence). Critical steps carry a star and hidden text.
    The roles keep the table readable by screen readers when phones show each step as a stacked card (styles in build.py)."""
    h = ['<div class="tbl"><table class="steps" role="table">', f'<caption>{caption}</caption>',
         '<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">Step</th><th scope="col" role="columnheader">Action</th><th scope="col" role="columnheader">Reason</th><th scope="col" role="columnheader">Evidence</th></tr></thead><tbody role="rowgroup">']
    for i, (crit, act, why, ev) in enumerate(rows, 1):
        ev = tagged(caption, ev)
        if crit:
            num = f'<span class="star" aria-hidden="true">★</span> {i}<span class="vh"> (critical step)</span>'
            h.append(f'<tr class="crit" role="row"><th scope="row" role="rowheader">{num}</th><td role="cell">{act}</td><td role="cell">{why}</td><td role="cell">{ev}</td></tr>')
        else:
            h.append(f'<tr role="row"><th scope="row" role="rowheader">{i}</th><td role="cell">{act}</td><td role="cell">{why}</td><td role="cell">{ev}</td></tr>')
    h.append('</tbody></table></div>')
    return "\n".join(h)

KINDS = {"scope": "Scope in Practice", "safety": "Clinical Safety", "life": "Lifespan Considerations",
         "teach": "Patient Education", "judge": "Clinical Judgment", "canada": "Canadian Context",
         "deeper": "Going Deeper", "rn": "RN Focus"}

def box(kind, title, inner):
    lab = KINDS[kind]
    title = title[:1].upper() + title[1:]      # the title stands on a line of its own
    cls = lab.lower().replace(" ", "-")
    return f'<aside class="box box-{cls}" aria-label="{lab}">\n<h3>{lab}: {title}</h3>\n{inner}\n</aside>'

def table(caption, head, rows, note=None):
    h = ['<div class="tbl"><table>', f'<caption>{caption}</caption>', '<thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in head) + '</tr></thead><tbody>']
    for r in rows:
        h.append('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>')
    h.append('</tbody></table></div>')
    if note:
        h.append(f'<p class="small">{note}</p>')
    return "\n".join(h)

def doc(text):
    return f'<p class="docnote">{text}</p>'

def sbar(s, b, a, r):
    return ('<dl class="sbar">'
            f'<dt>S</dt><dd>{s}</dd><dt>B</dt><dd>{b}</dd><dt>A</dt><dd>{a}</dd><dt>R</dt><dd>{r}</dd></dl>')

def skill_open(purpose, scope_title, scope_html, equipment):
    return (f'<h2 id="{{ID}}-purpose">Purpose</h2>\n{purpose}\n' + box("scope", scope_title, scope_html) +
            '\n<h2 id="{ID}-equipment">Equipment</h2>\n<ul>' + ''.join(f'<li>{e}</li>' for e in equipment) + '</ul>')
