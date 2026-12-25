"""Makes medsurg-glossary.html: every key term of Medical-Surgical Nursing in one list, with a box to find a term.

    python _tools\\medsurg_pdf\\make_medsurg_glossary.py

The terms are the key terms in the chapters, joined the same way as the glossary in the PDF (back_matter.glossary).
The page frame is copied from accessibility.html. Run this after a chapter's key terms change, and optimize_site.py afterwards.
"""
import glob, html, json, os, re, types
import back_matter as b
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TITLE, NAME = 'Medical-Surgical Glossary', 'medsurg-glossary.html'
DESC = 'Every key term in Medical-Surgical Nursing: A Canadian Open Text, from A to Z, with a plain definition and a link to the chapter that explains it.'
CSS = '''<style id="glossary-style">
html{scroll-behavior:auto!important}
.gl-tools{position:sticky;top:var(--gl-top,0);z-index:2;margin:1.2rem 0;padding:12px 0;background:var(--bg);border-bottom:2px solid var(--primary)}
.gl-tools label{display:block;margin-bottom:6px;font-weight:700;color:var(--primary)}
.gl-tools input{width:100%;min-height:44px;padding:10px 12px;font-size:16px;border:1.5px solid var(--line-strong);border-radius:6px;background:var(--surface);color:var(--ink)}
.gl-tools p{margin:6px 0 0;color:var(--muted)}
.gl-az{display:flex;flex-wrap:wrap;margin:6px 0 0 -8px}
.gl-az a{min-width:29px;padding:6px 5px;text-align:center;font-weight:600;color:var(--primary);text-underline-offset:4px}
.page .gl h2{margin:2rem 0 .3rem;scroll-margin-top:calc(var(--gl-top,0px) + var(--gl-h,175px) + 8px)}
.gl dl{margin:0}
.gl dl>div{padding:.7rem 0;border-bottom:1px solid var(--line)}
.gl dt{font-weight:700;color:var(--primary)}
.gl dd{margin:.15rem 0 0;line-height:1.55}
.gl dd span{color:var(--muted);white-space:nowrap}
.gl [hidden]{display:none!important}
.page .lead a,.gl a{color:var(--primary);font-weight:600;text-underline-offset:3px}
@media (max-width:640px){.gl-az,.gl-tools label{display:none}.gl-tools{padding:8px 0}}
@media print{.gl-tools{display:none}.gl{columns:2;font-size:9pt}.gl dl>div{break-inside:avoid;padding:3pt 0}}
</style>
'''
JS = '''<script>
/* Find a term: every word typed must begin a word in the term or its definition. */
(function () {
  "use strict";
  var box = document.getElementById("glFind"), say = document.getElementById("glCount"), az = document.querySelector(".gl-az");
  function norm(s) { return s.toLowerCase().normalize("NFKD").replace(/[\\u0300-\\u036f]/g, "").replace(/[\\u2018\\u2019]/g, "'"); }
  var groups = [].map.call(document.querySelectorAll(".gl section"), function (s) {
    return { s: s, items: [].map.call(s.querySelectorAll("dl>div"), function (d) { return { d: d, text: norm([].map.call(d.children, function (x) { return x.textContent; }).join(" ")) }; }) };
  });
  var all = groups.reduce(function (n, g) { return n + g.items.length; }, 0);
  function draw() {
    var words = norm(box.value).split(/\\s+/).filter(Boolean).map(function (w) { return new RegExp("(^|[^a-z0-9])" + w.replace(/[.*+?^${}()|[\\]\\\\]/g, "\\\\$&")); }), shown = 0;
    groups.forEach(function (g) {
      var here = 0;
      g.items.forEach(function (i) { var ok = words.every(function (w) { return w.test(i.text); }); i.d.hidden = !ok; if (ok) here++; });
      g.s.hidden = !here; shown += here;
    });
    az.hidden = !!words.length;
    say.innerHTML = !words.length ? all.toLocaleString("en-CA") + " terms" : shown ? "Showing " + shown + " of " + all.toLocaleString("en-CA") + " terms" :
      'No terms match. Try a shorter word, or <a href="search?q=' + encodeURIComponent(box.value.trim()) + '">search all three textbooks</a>.';
  }
  /* the box stays in view, just under the site's own header */
  var head = document.querySelector("header");
  function place() { document.documentElement.style.setProperty("--gl-top", (head && getComputedStyle(head).position === "sticky" ? head.offsetHeight : 0) + "px"); document.documentElement.style.setProperty("--gl-h", document.querySelector(".gl-tools").offsetHeight + "px"); }
  place(); window.addEventListener("resize", place); window.addEventListener("load", place);
  box.addEventListener("input", draw);
  draw();
})();
</script>
'''


def main():
    chs = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'Medical-Surgical_Nursing', 'Ch[0-9][0-9]_*.html'))):
        d = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', open(f, encoding='utf-8').read(), re.S)[1])
        chs.append(types.SimpleNamespace(d=d, n=int(d['meta']['chapter']), file=os.path.basename(f), title=d['meta']['title']))
    groups, count = {}, 0
    for term, meanings in b.glossary(chs):
        a = b.az(b.plain(term))[0].upper()
        count += 1
        dd = ''
        for text, where in meanings:
            links = ', '.join('<a href="Medical-Surgical_Nursing/%s#terms" title="%s">%d</a>' % (c.file, html.escape(b.plain(c.title)), c.n) for c in where)
            dd += '<dd>%s <span>(Chapter%s %s)</span></dd>' % (text, 's' if len(where) > 1 else '', links)
        groups.setdefault('0–9' if a.isdigit() else a, []).append('<div><dt>%s</dt>%s</div>' % (term, dd))
    key = lambda g: 'num' if g == '0–9' else g.lower()
    body = '''<p class="back"><a class="foot-link" href="Medical-Surgical_Nursing/">&lsaquo; All Chapters</a></p>
<p class="kicker">Medical-Surgical Nursing</p>
<h1>Glossary</h1>
<p class="lead">Every key term in the book. The numbers are the chapters that define it. For short forms, see <a href="abbreviations">Abbreviations</a>.</p>
<div class="gl-tools" role="search"><label for="glFind">Find a term</label>
<input type="search" id="glFind" aria-label="Find a term" placeholder="e.g. preload, sepsis, MAP" autocomplete="off">
<p id="glCount" role="status">%s terms</p>
<nav class="gl-az" aria-label="Letters">%s</nav></div>
<div class="gl">
%s
</div>
''' % (format(count, ','), ''.join('<a href="#gl-%s">%s</a>' % (key(g), g) for g in groups),
       '\n'.join('<section aria-labelledby="gl-%s"><h2 id="gl-%s">%s</h2><dl>\n%s\n</dl></section>' % (key(g), key(g), g, '\n'.join(v)) for g, v in groups.items()))
    s = open(os.path.join(ROOT, 'accessibility.html'), encoding='utf-8', newline='').read()
    old, desc = re.search(r'<title>(.*?) ·', s)[1], re.search(r'<meta name="description" content="([^"]*)"', s)[1]
    s = s.replace(desc, DESC).replace('<title>' + old, '<title>' + TITLE).replace('content="%s ·' % old, 'content="%s ·' % TITLE)
    head, rest = s.split('</head>', 1)
    head = head.replace('opensourcenursing.ca/accessibility"', 'opensourcenursing.ca/medsurg-glossary"')
    rest = re.sub(r'(<main\b[^>]*>).*?(</main>)', lambda m: m[1] + '\n' + body + m[2], rest, flags=re.S)
    i = rest.index('</main>')
    i = rest.index('<script', i)
    open(os.path.join(ROOT, NAME), 'w', encoding='utf-8', newline='').write(head + CSS + '</head>' + rest[:i] + JS + rest[i:])
    print('wrote', NAME, count, 'terms')


if __name__ == '__main__':
    main()
