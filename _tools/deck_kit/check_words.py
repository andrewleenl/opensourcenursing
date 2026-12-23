"""Compare a presentation with its chapter: every number must be in the chapter, the takeaways must be word for word,
and no slide may talk about how the material was made.   python check_words.py <deck.pptx> <chapter.html>"""
import sys, re, json, html
from pptx import Presentation
from pptx.enum.shapes import PP_PLACEHOLDER
deck, chap = sys.argv[1:3]
src = open(chap, encoding='utf-8').read()
data = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', src, re.S).group(1))
def flat(o):
    if isinstance(o, dict): return ' '.join(flat(v) for v in o.values())
    if isinstance(o, list): return ' '.join(flat(v) for v in o)
    return str(o)
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\u00a0', ' ').replace('\u202f', ' ').replace('\u2011', '-').replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"'))
clean = lambda s: norm(html.unescape(re.sub(r'<[/!]?[a-zA-Z-][^>]*>', ' ', re.sub(r'</?su[bp]>', '', html.unescape(s)))))
C = clean(flat(data)); Cl = re.sub(r'\s+([.,;:)])', r'\1', C).lower()
key = lambda s: ' '.join(re.findall(r'[a-z0-9]+', re.sub(r'\[[^\]]*\]', ' ', s.translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹', '01234567890123456789')).lower())))
CK = key(C)
sub = lambda s: s.translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹', '01234567890123456789'))   # SpO₂ and SpO<sub>2</sub> are the same word
num = re.compile(r'\d+(?:[.,/]\d+)*'); have = set(num.findall(C)); have |= {x.replace(',', '') for x in have}
bad = 0
def say(n, m):
    global bad; bad += 1; print(f'slide {n}: {m}')
P = Presentation(deck); banned = re.compile(r'essentials|\bedition\b(?! of)|rebuil|simplif|plainer|shorter version|\bAI\b|Claude|—', re.I)
for n, s in enumerate(P.slides, 1):
    out = []
    for sh in s.shapes:
        if 'number' in sh.name.lower() or sh.name.startswith('Letter'): continue
        if sh.name in ('Caption', 'Photo credit'): continue
        if sh.has_text_frame: out += [p.text for p in sh.text_frame.paragraphs]
        if sh.has_table: out += [c.text for r in sh.table.rows for c in r.cells]
    T = norm('\n'.join(out)); N = norm(s.notes_slide.notes_text_frame.text) if s.has_notes_slide else ''
    title = next((x.text for x in s.placeholders if x.placeholder_format.type in (PP_PLACEHOLDER.TITLE, PP_PLACEHOLDER.CENTER_TITLE)), '')
    if title.startswith(('References', 'Picture credits')): continue
    for where, x in (('slide', T), ('notes', N)):
        miss = [m for m in dict.fromkeys(num.findall(x)) if m not in have and m.replace(',', '') not in have]
        if miss: say(n, f'{where}: numbers that are not in the chapter: {", ".join(miss)}')
        for m in banned.finditer(x): say(n, f'{where}: "{x[max(0, m.start() - 25):m.end() + 25]}"')
    for m in re.finditer(r'[“]([^”]+)[”]', '\n'.join(out)):                      # quoted words must be the chapter's words; a cut is shown with …
        for part in re.split(r'…', norm(m.group(1))):
            k = key(part)
            if len(k.split()) > 3 and k not in CK: say(n, f'quotation is not in the chapter word for word: {part.strip()[:110]}')
    if title == 'Key takeaways':
        for sh in s.shapes:
            if sh.name.startswith('Step ') and sh.has_text_frame and 'number' not in sh.name:
                if sub(norm(sh.text_frame.text)).lower() not in sub(Cl): say(n, 'takeaway is not word for word: ' + sh.text_frame.text[:90])
print(f'{len(P.slides)} slides compared with the chapter, {bad} to look at')
