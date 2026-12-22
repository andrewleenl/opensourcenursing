"""The glossary, abbreviations and index at the back of the med-surg PDF."""
import html as htmlmod
import json
import os
import re
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {'client', 'nurse', 'assessment', 'pain', 'care', 'health', 'scope of practice', 'evaluation', 'sodium chloride', 'oxygen', 'infection', 'inflammation', 'sign', 'symptom', 'water', 'stress', 'race'}
NOT_DRUGS = {'the', 'and', 'or', 'a', 'an', 'of', 'to', 'for', 'with', 'oral', 'iv', 'class', 'drug', 'inhaler', 'therapy', 'agents', 'agent', 'solution', 'injection', 'infusion', 'gel', 'cream', 'ointment', 'patch', 'patches', 'tablets', 'lactate', 'carbonate', 'phosphate', 'sulfate', 'chloride', 'gluconate',
             'acid', 'acetate', 'insulin', 'glycol', 'oxide', 'concentrate', 'plasma', 'vaccine', 'complex', 'saline', 'dextrose', 'albumin', 'globulin', 'hydroxide', 'citrate', 'bicarbonate', 'blue', 'oil', 'extract', 'medications', 'medication', 'tablet', 'nasal', 'spray', 'eye', 'drops', 'powder', 'fluids', 'fluid', 'etformin',
             'bedtime', 'bromide', 'clavulanate', 'cyclosilicate', 'daily', 'doses', 'emulsion', 'enema', 'examples', 'extended-release', 'fumarate', 'hydrobromide', 'inhibitors', 'iodide', 'jelly', 'mofetil', 'mononitrate',
             'needed', 'peroxide', 'products', 'regular', 'sequestrants', 'sodium', 'subsalicylate', 'sulfonate', 'supplements', 'system', 'tazobactam', 'toxin', 'carboxymaltose', 'opioids', 'alafenamide', 'contraceptives'}


def plain(s):
    return re.sub(r'\s+', ' ', htmlmod.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def az(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]', '', s).strip()


def glossary(chs):
    """[(term, [(definition, chapters)])]. A term that two chapters define in the same words is given once."""
    seen = {}
    for c in chs:
        for t in c.d['terms']:
            name = plain(t['t'])
            entry = seen.setdefault(az(name), [t['t'], []])
            same = next((x for x in entry[1] if az(plain(x[0])) == az(plain(t['d']))), None)
            if same:
                same[1].append(c)
            else:
                entry[1].append((t['d'], [c]))
    return [(v[0], v[1]) for _, v in sorted(seen.items())]


def abbreviations():
    return sorted(json.load(open(os.path.join(HERE, 'abbreviations.json'), encoding='utf-8')).items(), key=lambda x: az(x[0]))


class Index:
    """Every key term and every drug that carries a class label, and the sections that say the most about it."""
    def __init__(self, chs, pages_file):
        self.found, self.terms = {}, {}
        self.file = pages_file
        self.same = json.load(open(pages_file, encoding='utf-8')) if os.path.exists(pages_file) else {}
        names = {}
        for c in chs:
            for t in c.d['terms']:
                name = re.sub(r'\s*\([^)]*\)\s*$', '', plain(t['t']))
                names.setdefault(az(name), name)
        for c in chs:
            for p in c.d['pages']:
                if p['id'] == 'references':
                    continue
                for m in re.finditer(r'([A-Za-z][a-z]+(?:-[a-z]+)*) \[[a-z0-9][^\]<>]{3,90}\]', (p.get('html') or '') + (p.get('case') or '')):
                    w = m.group(1).lower()
                    if w not in NOT_DRUGS and len(w) > 4:
                        names.setdefault(az(w), w)
        for key, name in names.items():
            if key in SKIP or len(key) < 3:
                continue
            exact = name.isupper() or re.fullmatch(r'[A-Z0-9][A-Za-z0-9]{1,5}', name) and sum(x.isupper() for x in name) > 1
            end = '' if exact else r'(?:s|es)?'
            pat = re.compile(r'(?<![\w-])%s%s(?![\w-])' % (re.escape(name).replace(r'\ ', r'\s+'), end), 0 if exact else re.I)
            show = name if exact or re.match(r'\S*[A-Z]\S*[A-Z]', name) else name
            self.terms[show] = (pat, name.lower())

    def mark(self, soup, page, title):
        from bs4 import NavigableString
        nodes = [t for t in soup.find_all(string=True) if t.strip() and t.find_parent(['table', 'p', 'li', 'h3', 'h4', 'h5', 'dd'])
                 and not t.find_parent(class_=['credit', 'credits', 'fig-credits', 'bx-label', 'qcard'])]
        whole = [str(t) for t in nodes]
        low, put = ' '.join(whole).lower(), {}
        for entry, (pattern, literal) in self.terms.items():
            if literal not in low:
                continue
            hits = [(n, m.start()) for n, t in enumerate(whole) if literal in t.lower() for m in pattern.finditer(t)]
            if not hits:
                continue
            anchor = 'ix-%s-%s' % (az(entry).replace(' ', '-'), page)
            self.found.setdefault(entry, []).append((len(hits) + (20 if pattern.search(title) else 0), anchor))
            put.setdefault(hits[0][0], []).append((hits[0][1], anchor))
        for n, marks in put.items():
            t, at, last = whole[n], 0, nodes[n]
            for pos, anchor in sorted(marks) + [(len(t), None)]:
                if t[at:pos]:
                    piece = NavigableString(t[at:pos])
                    last.insert_after(piece)
                    last = piece
                if anchor:
                    el = soup.new_tag('span', id=anchor)
                    last.insert_after(el)
                    last = el
                at = pos
            nodes[n].extract()

    def entries(self, most=6):
        """Up to six places for each entry, one for each page, in page order."""
        out = []
        for entry, places in self.found.items():
            if len(places) > 3:
                top = sorted(places, key=lambda x: -x[0])[:most]
                places = [x for x in places if x in top and x[0] >= min(3, top[0][0])]
            kept, pages = [], set()
            for _, a in places:
                page = self.same.get(a, a)
                if page not in pages:
                    pages.add(page)
                    kept.append(a)
            if all(a in self.same for a in kept):
                kept.sort(key=self.same.get)
            out.append((entry, kept))
        return sorted(out, key=lambda x: az(x[0]))

    def save(self, laid):
        """Remember the page of each anchor, for the next build. Returns how many entries this build lists twice on one page."""
        where = {}
        for n, page in enumerate(laid.pages, 1):
            for a in page.anchors:
                if a.startswith('ix'):
                    where.setdefault(a, n)
        twice = sum(len({where.get(a) for a in L}) < len(L) for _, L in self.entries())
        json.dump(where, open(self.file, 'w', encoding='utf-8'))
        return twice, where != self.same
