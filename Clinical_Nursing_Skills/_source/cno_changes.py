"""Lists every place in the book that depends on the two CNO standards that change on March 1, 2027.

    python cno_changes.py          writes CNO_2027.md, the working list for the change

When the new standards are read and the text is right:
  1. change the year (and title note) of "scope" and "medication" in common.CNO and their entries in common.REFLIB
  2. set "done" to True in common.CNO_CHANGES
  3. rebuild all chapters and the PDF, and add a line to the errata page
"""
import glob, html, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {"medication": "Medication"}      # scope was done on December 23, 2026

def main():
    out = ["# CNO standards that change on March 1, 2027", "",
           "Made by `cno_changes.py`. The *Scope of Practice* and *Medication* standards were approved by CNO Council on September 24, 2026 and take effect on March 1, 2027.", "",
           "**Scope of Practice: done on December 23, 2026.** Andrew provided the new standard and said that he has permission for Claude to read it. The book now cites it. "
           "**Medication: done on December 23, 2026**, in the same way. Its only new content is on aesthetic services, which the book does not cover, so no sentence changed: only the year and the link. "
           "The book keeps the standards that are in force now. `check_book.py` fails after March 1, 2027 until this is done.", "",
           "What CNO's public news page says will change: clearer delegation requirements; an assessment by an authorized provider before a client-specific order; and, in aesthetic services, "
           "client-specific orders in place of directives, with the delegating nurse on site for the whole procedure. The new *Scope of Practice* also replaces *Decisions About Procedures and Authority* "
           "and two guidelines (*Authorizing Mechanisms*; *RN and RPN Practice: The Client, the Nurse and the Environment*).", "",
           "## Edit once, for the whole book", "",
           "- `common.py`, `INITIATE`: the paragraph about initiating controlled acts outside hospitals. It appears in most chapters. `INITIATE_SHORT`, just below it, is the short form for later sections of the same chapter.",
           "- `common.py`, `CNO` and `REFLIB`: the years, titles and links.", "- `ch01_c.py`: Section 1.4 (tables 1.8 to 1.10, the delegation box and the box about this change).", "", "## Every sentence to check", ""]
    for key, name in NAMES.items():
        rows = []
        for f in sorted(glob.glob(os.path.join(HERE, "ch[0-9][0-9]_*.py")) + [os.path.join(HERE, "common.py")]):
            for n, line in enumerate(open(f, encoding="utf-8").read().splitlines(), 1):
                for m in re.finditer(r"\{?\{y:%s\}" % key, line):
                    t = re.sub(r"<[^>]+>", "", html.unescape(line)); p = t.find("{y:%s}" % key)
                    a = max(t.rfind(". ", 0, max(0, p - 12)) + 1, p - 320, 0)
                    rows.append(f"| [ ] | `{os.path.basename(f)}` {n} | {t[a:p + 14].strip().replace('|', '/').replace('{y:%s}' % key, 'year')} |")
        rows = list(dict.fromkeys(rows))
        out += [f"### {name} ({len(rows)} places)", "", "| Done | File and line | Sentence that cites it |", "|---|---|---|"] + rows + [""]
    open(os.path.join(HERE, "CNO_2027.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out)); print("wrote CNO_2027.md")

if __name__ == "__main__": main()
