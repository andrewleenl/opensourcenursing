"""Makes abbreviations.html: the abbreviations used in the three textbooks, with what each one means and where to read about it.

    python _tools/make_abbreviations.py [output file]

The list is _tools/abbreviations.txt. The link beside a meaning goes to the section that spells the abbreviation out, found here.
The page frame, the box and the look are copied from medsurg-glossary.html. Run optimize_site.py afterwards.
"""
import glob, html, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
TITLE = 'Abbreviations'
DESC = 'The abbreviations used in three free Canadian nursing textbooks, from A to Z: what each one means and where to read about it.'
BOOKS = [('Medical-Surgical_Nursing/Ch*.html', 'Medical-Surgical Nursing'), ('Clinical_Nursing_Skills/CNS*.html', 'Clinical Nursing Skills'), ('Survival_Math/SM*.html', 'Survival Math')]


def words(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'</?(?:p|li|td|th|div|h\d|tr|br|dt|dd|caption|figcaption)\b[^>]*>', ' ', s)))
    return re.sub(r'\s+', ' ', re.sub('[‐-―-]', ' ', s.replace('’', "'")))


def sections():
    for pattern, book in BOOKS:
        for f in sorted(glob.glob(os.path.join(ROOT, *pattern.split('/')))):
            d = json.loads(re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>', open(f, encoding='utf-8').read(), re.S)[1])
            for p in d['pages']:
                m = re.match(r'(\w+\.\d+)\s', words(p['title']))
                if m:
                    yield {'book': book, 'n': m[1], 'title': words(p['title']), 'name': html.unescape(re.sub('<[^>]+>', '', p['title'])), 'text': words(p.get('html') or ''),
                           'url': pattern.split('/')[0] + '/' + os.path.basename(f) + '#' + p['id']}


def where(short, meaning, pages):
    """The section to read: best one titled with the words, then one titled with the abbreviation, then one that spells it out."""
    full = re.sub(r'\s*\([^)]*\)', '', words(meaning))
    a, w = r'\b%ss?\b' % re.escape(words(short)), r'(?i:\b%s)' % (re.escape(full).rstrip('s') + r's?')
    beside = re.compile(r'%s\s?[(,]\s?%s|%s\s?\(\s?%s' % (w, a, a, w))

    def score(p):
        spelled = len(re.findall(w, p['text']))
        return bool(spelled) * (100 * bool(re.search(w, p['title'])) + 40 * bool(re.search(a, p['title'])) + 30 * bool(beside.search(p['text']))
                                + min(20, len(re.findall(a, p['text']))) + min(10, spelled))
    best = max(pages, key=score)
    return best if score(best) >= 12 else None


def main():
    pages, groups, count, found = list(sections()), {}, 0, 0
    for line in open(os.path.join(ROOT, '_tools', 'abbreviations.txt'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        short, *means = [x.strip() for x in line.split('|')]
        dd = ''
        for m in means:
            m, _, chosen = m.partition(' @')
            p = where(short, m, pages) if not chosen else next((p for p in pages if p['n'] == chosen[1:] and p['book'][0] == chosen[0]), None)
            assert p or not chosen or chosen == 'none', line
            found += bool(p)
            dd += '<dd>%s%s</dd>' % (html.escape(m), ' <span>(<a href="%s" title="%s">%s %s</a>)</span>' % (p['url'], html.escape(p['name']), p['book'], p['n']) if p else '')
        count += 1
        groups.setdefault(short[0].upper(), []).append('<div><dt>%s</dt>%s</div>' % (html.escape(short), dd))
    body = '''<p class="back"><a class="foot-link" href="./">&lsaquo; Home</a></p>
<h1>Abbreviations</h1>
<p class="lead">What the abbreviations in the three textbooks mean, and where to read about them. In your own charting, use only those your agency allows: some are <a href="%s">never safe for medications</a>.</p>
<div class="gl-tools" role="search"><label for="glFind">Find an abbreviation</label>
<input type="search" id="glFind" aria-label="Find an abbreviation" placeholder="e.g. SBAR, INR, heart" autocomplete="off">
<p id="glCount" role="status">%d abbreviations</p>
<nav class="gl-az" aria-label="Letters">%s</nav></div>
<div class="gl">
%s
</div>
''' % (next(p['url'] for p in pages if 'Some dangerous abbreviations' in p['text']), count, ''.join('<a href="#gl-%s">%s</a>' % (g.lower(), g) for g in groups),
       '\n'.join('<section aria-labelledby="gl-%s"><h2 id="gl-%s">%s</h2><dl>\n%s\n</dl></section>' % (g.lower(), g.lower(), g, '\n'.join(v)) for g, v in groups.items()))
    s = open(os.path.join(ROOT, 'medsurg-glossary.html'), encoding='utf-8', newline='').read()
    old, desc = re.search(r'<title>(.*?) ·', s)[1], re.search(r'<meta name="description" content="([^"]*)"', s)[1]
    s = s.replace(desc, DESC).replace('<title>' + old, '<title>' + TITLE).replace('content="%s ·' % old, 'content="%s ·' % TITLE)
    s = s.replace('opensourcenursing.ca/medsurg-glossary"', 'opensourcenursing.ca/abbreviations"')
    s = re.sub(r'<script id="osn-jsonld".*?</script>\s*', '', s, flags=re.S)
    s = re.sub(r'(<main\b[^>]*>).*?(</main>)', lambda m: m[1] + '\n' + body + m[2], s, flags=re.S)
    s = s.replace('" terms"', '" abbreviations"').replace("'No terms match.", "'No abbreviations match.").replace('/* Find a term: every word typed must begin a word in the term or its definition. */', '/* Find an abbreviation: every word typed must begin a word in it or its meaning. */')
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'abbreviations.html')
    open(out, 'w', encoding='utf-8', newline='').write(s)
    print('wrote', os.path.basename(out), count, 'abbreviations,', found, 'links')


if __name__ == '__main__':
    main()
