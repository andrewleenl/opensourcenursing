"""Checks every page pointer in the finished med-surg PDF: contents, answers and index. Takes under a minute.

    python _tools\\medsurg_pdf\\check_pdf.py                  the website copy
    python _tools\\medsurg_pdf\\check_pdf.py FILE.pdf         another copy (for example print\\Medical-Surgical_Nursing_print.pdf)
"""
import collections, concurrent.futures as cf, os, re, sys
import pymupdf
HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, '..', '..', 'Medical-Surgical_Nursing', 'Medical-Surgical_Nursing_A_Canadian_Open_Text.pdf')


def part(job):
    path, a, b = job
    d = pymupdf.open(path)
    pages, links = {}, []
    for n in range(a, b):
        p = d[n]
        pages[n] = p.get_text()
        words = p.get_text('words')
        for l in p.get_links():
            if l.get('page', -1) >= 0:
                r = l['from']
                links.append((n, ' '.join(w[4] for w in words if r.x0 - 1 <= (w[0] + w[2]) / 2 <= r.x1 + 1 and r.y0 - 1 <= (w[1] + w[3]) / 2 <= r.y1 + 1), l['page']))
    return pages, links


def main(path):
    with pymupdf.open(path) as d:
        total, toc = len(d), {t: p - 1 for _, t, p in d.get_toc()}
    pages, links = {}, []
    with cf.ProcessPoolExecutor(8) as ex:
        for a, b in ex.map(part, [(path, i, min(total, i + 100)) for i in range(0, total, 100)]):
            pages.update(a)
            links += b
    bad, n = [], collections.Counter()
    end = toc.get('Index', total)
    for at, text, to in links:
        m = re.search(r'Answer and rationale, page (\d+)$', text)
        if m:
            n['answers'] += 1
            if int(m[1]) != to + 1:
                bad.append('page %d: "%s" goes to page %d' % (at + 1, text, to + 1))
        elif at > end and re.fullmatch(r'\d{1,4},?', text):
            n['index pages'] += 1
            if int(text.strip(',')) != to + 1:
                bad.append('index, page %d: %s goes to page %d' % (at + 1, text, to + 1))
        elif at < 5 and re.search(r'\d{1,4}$', text) and '.' in text:
            n['contents'] += 1
            if int(re.search(r'(\d+)$', text)[1]) != to + 1:
                bad.append('contents: "%s" goes to page %d' % (text[-60:], to + 1))
    for at, t in pages.items():
        flat = re.sub(r'\s+', ' ', t)
        for q, pg in re.findall(r'Question (\d+\.\d+)\b(?:(?!Question \d).)*?Answer and rationale, page (\d+)', flat):
            n['questions'] += 1
            if not re.search(r'(?<![\d.])%s(?!\d)' % re.escape(q), pages.get(int(pg) - 1, '')):
                bad.append('page %d: the answer to %s is not on page %s' % (at + 1, q, pg))
        if at > end:
            for e in re.split(r'\n(?=[^\d\s])', t):
                nums = re.findall(r'(?<=, )\d{1,4}(?![\w-])', re.sub(r'\s+', ' ', e))
                if len(nums) != len(set(nums)):
                    bad.append('index, page %d: lists a page twice: %s' % (at + 1, ' '.join(e.split())[:70]))
    return bad, n, total


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    bad, n, total = main(sys.argv[1] if len(sys.argv) > 1 else WEB)
    for b in bad[:60]:
        print('PROBLEM:', b)
    print('%d pages; checked %s; %d problems' % (total, dict(n), len(bad)))
    sys.exit(1 if bad else 0)
