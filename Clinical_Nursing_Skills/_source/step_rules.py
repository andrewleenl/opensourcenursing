"""The rules for a steps table that a script can check (AUTHORING.md, "Steps"). check_chapter.py runs them on every chapter."""
import re
from evidence import plain

ROUTINE = re.compile(r"(?:Complete|Do) (?:your|the) (?:before-care )?routine\b|(?:Complete|Do) the before-care routine\b")

def sentences(s):
    """The sentences of a step. A closing tag, quote or bracket after the full stop stays with its sentence."""
    out, at = [], 0
    for m in re.finditer(r'[.?!](?:</\w+>|["”’)])*\s+(?=\S)', s):
        if re.search(r"(?:\be\.g|\bi\.e|\bvs|\bNo|\bDr|\bReg|\bs)\.$", s[at:m.end()].rstrip()): continue
        out.append(s[at:m.end()].rstrip()); at = m.end()
    return out + [s[at:]]

def plain_tags(s): return re.sub(r"\s+", " ", re.sub(r"<(?!/?strong)[^>]*>", "", s.replace("&quot;", '"'))).strip()

def problems(table):
    """What is wrong with one steps table (its html)."""
    cap = plain(re.search(r"<caption.*?</caption>", table, re.S).group(0)); num = re.search(r"Table \d+\.\d+", cap).group(0); bad = []
    for row in re.findall(r"<tr[^>]*>(?=\s*<th scope=\"row\").*?</tr>", table, re.S):
        n = int(re.search(r"\d+", plain(re.search(r"<th.*?</th>", row, re.S).group(0))).group(0)); star = 'class="crit"' in row
        act = re.search(r"<td[^>]*>(.*?)</td>", row, re.S).group(1)
        L = sentences(re.sub(r'["“][^"”]*["”]', lambda q: '"' + re.sub(r"[.?!]", "", q.group(0)[1:-1]) + q.group(0)[-2:-1] + '"', re.sub(r"^<strong>[^<]*\.</strong>\s*", "", plain_tags(act))))      # a short label in bold, and what somebody says, are not extra actions
        if star and len(L) > 3: bad.append(f"{num} step {n}: a critical step with {len(L)} sentences: split it, so that it is one action")
        if ROUTINE.match(plain(act)):
            if star: bad.append(f"{num} step {n}: the routine is starred")
            if len(L) > 1: bad.append(f"{num} step {n}: the routine shares its step with something else")
    return bad
