"""Writes the review sheet: one row for every ★ step in the book, for a reviewer to fill in.

    python export_critical_steps.py          writes reviews\\critical_steps.xlsx (opens in Excel)
    python export_critical_steps.py 14 19    only these chapters, in reviews\\critical_steps_14_19.xlsx

The first seven columns come from the built chapters. Reviewer, date, decision and comment are empty, for a person to fill in.
A sheet that somebody has saved in Excel is never overwritten: move or rename it first.
"""
import html, json, os, re, sys, zipfile
import backmatter
HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = [("Chapter", 26), ("Table", 30), ("Step", 6), ("Action", 60), ("Reason", 45), ("Evidence", 38), ("Type of evidence", 20), ("Reviewer", 20), ("Date", 12), ("Decision", 16), ("Comment", 45)]

def rows(only=()):
    """[[chapter, table, step, action, reason, evidence, type of evidence]] for every ★ step"""
    out = []; P = backmatter.plain
    for d in backmatter.chapters():
        if only and d["n"] not in only: continue
        for p in d["pages"]:
            for t in re.findall(r'<table class="steps".*?</table>', p.get("html", ""), re.S):
                cap = re.sub(r"\s*\(★.*", "", P(re.search(r"<caption.*?</caption>", t, re.S).group(0)))
                for r in re.findall(r'<tr class="crit".*?</tr>', t, re.S):
                    kind = P("".join(re.findall(r'<span class="evt">(.*?)</span>', r))); c = [P(x) for x in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", re.sub(r'<span class="vh">.*?</span>|<span class="evt">.*?</span>', "", r), re.S)]
                    out.append([f"{d['n']}. {d['meta']['title']}", cap, int(re.search(r"\d+", c[0]).group(0)), c[1], c[2], c[3], kind])
    return out

def book(R, path):
    """A small Excel file: bold frozen header, wrapped text, filters, and a list to choose the decision from."""
    if os.path.exists(path) and "docProps/app.xml" in zipfile.ZipFile(path).namelist(): sys.exit(f"{path} has been saved in Excel, so it may hold somebody's review. Move or rename it, and run this again.")
    esc = lambda s: html.escape(str(s), quote=False); col = lambda i: "ABCDEFGHIJK"[i]
    cell = lambda r, i, v, s: f'<c r="{col(i)}{r}" s="{s}"><v>{v}</v></c>' if isinstance(v, int) else f'<c r="{col(i)}{r}" s="{s}" t="inlineStr"><is><t xml:space="preserve">{esc(v)}</t></is></c>'
    line = lambda r, L, s: f'<row r="{r}">' + "".join(cell(r, i, v, s) for i, v in enumerate(L)) + "</row>"
    n = len(R) + 1; ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'; rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    sheet = (f'<worksheet {ns}><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>' +
             "".join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, (_, w) in enumerate(HEAD, 1)) + "</cols><sheetData>" + line(1, [h for h, _ in HEAD], 1) +
             "".join(line(k, r + [""] * 4, 2) for k, r in enumerate(R, 2)) + f'</sheetData><autoFilter ref="A1:K{n}"/><dataValidations count="1"><dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="J2:J{n}"><formula1>"Agree,Change,Remove the star,Discuss"</formula1></dataValidation></dataValidations>'
             '<pageSetup orientation="landscape" fitToWidth="1" fitToHeight="0"/></worksheet>')
    X = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'; ct = "application/vnd.openxmlformats-officedocument.spreadsheetml."
    files = {"[Content_Types].xml": f'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="{ct}sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="{ct}worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="{ct}styles+xml"/></Types>',
             "_rels/.rels": f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{rel}/officeDocument" Target="xl/workbook.xml"/></Relationships>',
             "xl/workbook.xml": f'<workbook {ns} xmlns:r="{rel}"><sheets><sheet name="Critical steps" sheetId="1" r:id="rId1"/></sheets><definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">\'Critical steps\'!$A$1:$K${n}</definedName><definedName name="_xlnm.Print_Titles" localSheetId="0">\'Critical steps\'!$1:$1</definedName></definedNames></workbook>',
             "xl/_rels/workbook.xml.rels": f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{rel}/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="{rel}/styles" Target="styles.xml"/></Relationships>',
             "xl/styles.xml": f'<styleSheet {ns}><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FFE6EBF2"/></patternFill></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="3"><xf/><xf fontId="1" fillId="2" applyFont="1" applyFill="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs></styleSheet>',
             "xl/worksheets/sheet1.xml": sheet}
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for k, v in files.items(): z.writestr(k, X + v)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); only = [int(x) for x in sys.argv[1:]]; R = rows(only)
    stars = sum(p.get("html", "").count('<tr class="crit"') for d in backmatter.chapters() if not only or d["n"] in only for p in d["pages"])
    assert len(R) == stars, f"{len(R)} rows and {stars} starred steps"
    f = os.path.join(HERE, "reviews", "critical_steps" + "".join(f"_{n}" for n in only) + ".xlsx"); book(R, f); print(f"wrote {f}: {len(R)} rows, one for each of the {stars} starred steps")
