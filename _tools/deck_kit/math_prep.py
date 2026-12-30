r"""Reads the finished chapters of Survival Math for their presentations: worked examples, questions, survival cards and
figures, so that every number on a slide is the book's own. The figures are drawings in the page; Playwright's Chrome turns them into PNG.
From the site folder (PowerShell):   python _tools\deck_kit\math_prep.py $env:TEMP\deck\math 1 2 3 A B      (no numbers = all)
Needs: pip install beautifulsoup4 playwright pillow   (then python -m playwright install chromium)"""
import glob, json, os, re, sys
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
site = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); book = os.path.join(site, 'Survival_Math')
out = os.path.abspath(sys.argv[1]); want = [x if x in 'AB' else f'{int(x):02d}' for x in sys.argv[2:]] or [f'{n:02d}' for n in range(1, 16)] + ['A', 'B']
soup = lambda h: BeautifulSoup(h, 'html.parser')
def text(e, bold=True):
    e = soup(str(e))
    for t in e.select('svg, button, .sr-only'): t.decompose()
    if bold:
        for t in e.select('strong, b'): t.insert_before('**'); t.insert_after('**')
    for t in e.select('small'): t.insert_before(' · ')
    for t in e.select('br'): t.replace_with(' · ')
    s = re.sub(r'\s+', ' ', e.get_text().replace('\xa0', ' ')).strip().replace('****', '')
    return re.sub(r'\*\*\s*([^*]+?)\s*\*\*', lambda m: f'**{m[1]}**', s)
def keys(e): return {'keys': [k.get_text().replace('\xa0', ' ') for k in e.select('kbd')], 'res': text(e.select_one('.res'), False) if e.select_one('.res') else ''}
def chain_part(z):                                        # one fraction, a sign, or the answer; ~mg~ is a unit that cancels
    if 'frac' in z['class']:
        for s in z.select('s'): s.replace_with('~' + s.get_text() + '~')
        return [re.sub(r'\s+', ' ', p.get_text().replace('\xa0', ' ')) for p in z.find_all('span', recursive=False)]
    return z.get_text().replace('\xa0', ' ').strip()
def example(s):
    h = text(s.h3, False); m = re.match(r'Example (\d+): (.*)', h); steps = []
    for st in s.select('.sm-step'):
        items = []
        for c in st.find('div').find_all(True, recursive=False):
            if 'keys' in (c.get('class') or []): items.append(keys(c))
            elif 'chain' in (c.get('class') or []): items.append({'chain': [chain_part(z) for z in c.find_all(recursive=False)], 'say': c['aria-label']})
            elif c.select_one('.keys'): items += [keys(k) for k in c.select('.keys')]
            elif c.select_one('.sm-give'): items.append({'give': text(c, False)})
            elif c.select_one('.sm-stop'): items.append({'stop': text(c, False)})
            elif c.name in ('ul', 'ol'): items += [{'p': text(li)} for li in c.find_all('li')]
            else: items.append({'p': text(c)})
        steps.append({'l': text(st.b, False), 'items': items, 'cls': ' '.join(st.get('class'))})
    return {'n': int(m[1]), 't': m[2], 'why': text(s.select_one('.why')) if s.select_one('.why') else '', 'cards': cards(s), 'steps': steps}
def cards(s): return [{'who': text(c.select_one('.who'), False), 'what': text(c.select_one('.what'), False)} for c in s.select('.sm-card')]
def rat(h):
    if re.match(r'\s*<strong>[A-F][ ,]', h):
        parts = re.split(r'<strong>([A-F](?:(?:, | and )[A-F])*) (?:is|are) (correct|incorrect)[.:]</strong>', h)
        return {'why': [[parts[i], parts[i + 1], text(parts[i + 2])] for i in range(1, len(parts) - 2, 3)]}
    return {'rows': [text(p) for p in soup(h if '<p>' in h else '<p>' + re.sub(r'<br\s*/?>', '</p><p>', h) + '</p>').find_all('p')]}
def lead(h):
    s = soup(h); return {'t': text(s.h3, False), 'chart': [[text(r.th, False), text(r.td, False)] for r in s.select('.tbl table')[0].select('tr') if r.th and r.td] if s.select('.tbl') else [], 'cards': cards(s)}
os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': 1300, 'height': 1000}, device_scale_factor=2.6, color_scheme='light')
    for a in want:
        f = glob.glob(os.path.join(book, f'SM{a}*.html')); assert len(f) == 1, f
        d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(f[0], encoding='utf-8').read(), re.S)[1]); m = d['meta']
        R = {'key': a, 'file': os.path.basename(f[0])[:-5], 'title': m['title'], 'label': m['label'], 'outcomes': [text(li) for li in soup(m['outcomes']).select('ol.steps li')], 'refs': [text(x, False) for x in soup(m['refs']).select('.refs p')], 'ex': {}, 'figs': {}, 'q': {}, 'card': []}
        for pg in d['pages']:
            s = soup(pg.get('html', ''))
            for e in s.select('section.sm-ex'): x = example(e); x['sec'] = pg['id'][1:].replace('-', '.'); R['ex'][x['n']] = x
            for fig in s.select('figure.sm-fig'):
                cap = text(fig.figcaption, False); n = re.match(r'Figure (\w+\.\d+) (.*)', cap); k = 'f' + n[1].split('.')[1]
                R['figs'][k] = {'n': n[1], 'cap': n[2], 'alt': text(fig.select_one('details p'), False), 'svg': str(fig.svg), 'file': os.path.join(out, f'{a}_{k}.png')}
            if pg['id'] == 'summary':
                lone = [f for f in s.select('.sm-card2 > .sm-formula') if not f.find_previous_sibling('h3')]
                if lone: R['card'].append(['The formulas', [{'f': [text(x, False) for x in f.select('.lbl, .f, .short')]} for f in lone]])
                for h in s.select('.sm-card2 h3'):
                    items = []
                    for sib in h.find_next_siblings():
                        if sib.name == 'h3': break
                        if sib.name in ('ul', 'ol'): items += [text(li) for li in sib.find_all('li')]
                        elif 'sm-formula' in (sib.get('class') or []): items.append({'f': [text(x, False) for x in sib.select('.lbl, .f, .short')]})
                        elif 'sm-ladder' in (sib.get('class') or []): items.append(text(sib, False))
                        elif sib.name == 'p' and 'sm-say' not in (sib.get('class') or []): items.append(text(sib))
                    R['card'].append([text(h, False), items])
        for q in d['questions']:
            x = {'n': q['n'], 'num': q.get('type') == 'num', 'stem': text(q['stem']), 'ans': q['ans'], 'unit': q.get('unit', ''), 'slips': [[v, text(w)] for v, w in q.get('slips', [])], 'opts': [text(o) for o in q.get('opts', [])], **rat(q['rat'])}
            if q.get('lead'): x['lead'] = lead(q['lead'])
            R['q'][q['n']] = x
        g.goto('file:///' + f[0].replace(os.sep, '/')); g.wait_for_timeout(300)                 # the page brings the book's typeface
        for k, fig in R['figs'].items():
            g.evaluate("s=>{document.body.innerHTML='<div id=osnshot style=\"display:inline-block;background:#fff;padding:6px\">'+s+'</div>';const v=document.querySelector('#osnshot svg');v.style.cssText='display:block;width:'+v.getAttribute('width')+'px;height:auto;max-width:none';window.scrollTo(0,0)}", fig.pop('svg')); g.evaluate('()=>document.fonts.ready')
            g.locator('#osnshot').screenshot(path=fig['file'])
        json.dump(R, open(os.path.join(out, a + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(a, R['title'], '| examples', len(R['ex']), '| figures', len(R['figs']), '| questions', len(R['q']), '| card', len(R['card']))
    b.close()
