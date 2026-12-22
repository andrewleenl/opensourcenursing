"""Makes medsurg-competency-map.html: about the medical-surgical textbook, how it was made, exams and the competency map.

    python _tools\\medsurg_pdf\\make_medsurg_about.py

The words are in book_text.py and the competency numbers in competency_map.json. The page frame is copied from accessibility.html.
Run optimize_site.py afterwards, which updates the search index and the sitemap.
"""
import glob, json, os, re
import book_text as t
ROOT = os.path.abspath(os.path.join(t.HERE, '..', '..'))
TITLE, NAME = 'About the Medical-Surgical Textbook', 'medsurg-competency-map.html'
DESC = 'How Medical-Surgical Nursing: A Canadian Open Text was made and reviewed, how it applies outside Ontario, how its questions compare with the REx-PN and NCLEX-RN, and its competency map.'
CSS = '''<style id="map-style">
.page .tbl{overflow-x:auto;margin:1.2rem 0 1.8rem}
.page .tbl table{width:100%;border-collapse:collapse;border-top:2px solid var(--primary);border-bottom:2px solid var(--primary);font-size:.95rem;line-height:1.5}
.page .tbl caption{text-align:left;font-weight:700;color:var(--primary);padding:0 0 .5rem}
.page .tbl th,.page .tbl td{text-align:left;vertical-align:top;padding:.5rem .6rem;border-top:1px solid var(--line)}
.page .tbl thead th{background:var(--primary-soft);color:var(--primary);border-top:0}
.page .tbl .cmap td:first-child{white-space:nowrap;font-weight:700}
.page .tbl .cmap th:nth-child(2){min-width:16rem}
</style>
'''


def main():
    chs = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'Medical-Surgical_Nursing', 'Ch[0-9][0-9]_*.html'))):
        d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(f, encoding='utf-8').read(), re.S)[1])
        d['file'] = os.path.basename(f)
        chs.append(d)
    s = open(os.path.join(ROOT, 'accessibility.html'), encoding='utf-8', newline='').read()
    old = re.search(r'<title>(.*?) ·', s)[1]
    desc = re.search(r'<meta name="description" content="([^"]*)"', s)[1]
    s = s.replace(desc, DESC).replace('<title>' + old, '<title>' + TITLE).replace('content="%s ·' % old, 'content="%s ·' % TITLE)
    head, rest = s.split('</head>', 1)
    head = head.replace('opensourcenursing.ca/accessibility"', 'opensourcenursing.ca/medsurg-competency-map"')
    link = lambda d, name: '<a href="Medical-Surgical_Nursing/%s">%s</a>' % (d['file'], name)
    body = '''<p class="back"><a class="btn outline sm" href="./">&larr; Home</a></p>
<p class="kicker">Medical-Surgical Nursing</p>
<h1>%s</h1>
<p class="lead">Who the book is for, how it was made and reviewed, how to use it outside Ontario, and how it lines up with the entry-to-practice exams and competencies.</p>
<ul><li><a href="#preface">Preface</a></li><li><a href="#made">How this book was made and reviewed</a></li><li><a href="#lens">Using this book outside Ontario</a></li><li><a href="#exams">The entry-to-practice exams</a></li><li><a href="#map">Competency map</a></li></ul>
<h2 id="preface">Preface</h2>%s%s%s
<h2 id="made">How This Book Was Made and Reviewed</h2>%s
<h2 id="lens">Using This Book Outside Ontario</h2>%s
<h2 id="exams">The Entry-to-Practice Exams</h2>%s
<h2 id="map">Competency Map</h2>%s
<p class="meta">Corrections to this book are listed on the <a href="errata">errata page</a>.</p>
''' % (TITLE, t.PREFACE, t.TAGS_NOTE, t.UNITS_NOTE, t.MADE, t.LENS, t.exams(chs), t.competencies(chs, link))
    rest = re.sub(r'(<main\b[^>]*>).*?(</main>)', lambda m: m[1] + '\n' + body + m[2], rest, flags=re.S)
    head = re.sub(r'<style id="map-style">.*?</style>\n', '', head, flags=re.S) + CSS
    open(os.path.join(ROOT, NAME), 'w', encoding='utf-8', newline='').write(head + '</head>' + rest)
    print('wrote', NAME)


if __name__ == '__main__':
    main()
