"""Write games/anatomy-cards.html: every anatomy and physiology card in Rosie's Rounds as an accessible web page.

The cards are read from the game's project (GameDev\\Projects\\Rosies-Rounds), so after you
publish the game with new cards, run this again and the page matches the game.

Run from the site folder (PowerShell):
    python _tools\\make_anatomy_cards.py
The page's header, footer and site styles are copied from games/index.html.
"""
import html
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BANK = os.path.join(os.path.expanduser('~'), 'GameDev', 'Projects', 'Rosies-Rounds', 'data', 'ap_terms.json')
GAMES = os.path.join(ROOT, 'games', 'index.html')
OUT = os.path.join(ROOT, 'games', 'anatomy-cards.html')
SITE = 'https://opensourcenursing.ca'


def read_bank():
    return json.load(open(BANK, encoding='utf-8'))


def e(s):
    return html.escape(s, quote=True)


CSS = '''<style id="anatomy-cards">
.ac-tools{display:flex;flex-wrap:wrap;gap:14px 22px;align-items:end;margin:0 0 10px}
.ac-tools label{font-weight:700}
.ac-find{display:flex;flex-direction:column;gap:6px;flex:1 1 260px}
.ac-find input{font:inherit;font-size:17px;min-height:44px;padding:8px 12px;border:2px solid var(--line-strong);border-radius:8px;background:var(--surface);color:var(--ink)}
.ac-quiz{display:flex;align-items:center;gap:10px;min-height:44px}
.ac-quiz input{width:22px;height:22px;accent-color:var(--primary);margin:0}
.ac-status{margin:0 0 18px;color:var(--muted);font-size:15px}
.page .ac-toc{columns:2 240px;column-gap:28px;margin:0 0 30px;padding:0;list-style:none}
.ac-toc li{display:flex;justify-content:space-between;align-items:baseline;margin:0;color:var(--muted);border-bottom:1px solid var(--line);break-inside:avoid}
.ac-toc.ac-toc.ac-toc a{flex:1;padding:10px 0;color:var(--primary);font-weight:600;text-decoration:none}.ac-toc.ac-toc.ac-toc a:hover{text-decoration:underline}
.ac-sys{margin:0 0 34px}
.ac-sys h2{font-size:24px;color:var(--ink);margin:0 0 12px;padding-bottom:6px;border-bottom:2px solid var(--line)}
.ac-sys h2 span{font-size:15px;font-weight:400;color:var(--muted)}
.ac-cards{margin:0;padding:0}
.ac-card{padding:12px 0 12px;border-bottom:1px solid var(--line)}
.ac-card dt{font-weight:700;font-size:18px;color:var(--ink)}
.ac-card dt .lvl{font-weight:400;font-size:14px;color:var(--muted);margin-left:8px}
.ac-card dd{margin:4px 0 0;font-size:17px;line-height:1.6;color:var(--ink)}
.ac-show{display:none;margin-top:8px;font-family:inherit;min-height:44px;padding:8px 14px;font:inherit;font-weight:700;font-size:15px;color:var(--primary);background:transparent;border:2px solid var(--primary);border-radius:8px;cursor:pointer}
.quiz .ac-show{display:block}
.quiz .ac-card dd[hidden]{display:none}
.ac-top{margin:6px 0 0;font-size:15px}
.ac-top a{color:var(--primary)}
@media print{.ac-tools,.ac-status,.ac-show,.ac-top{display:none}.quiz .ac-card dd[hidden]{display:block}}
</style>
'''

JS = '''<script id="anatomy-cards-js">
(function(){
  var q = document.getElementById("ac-q"), quiz = document.getElementById("ac-quiz"), status = document.getElementById("ac-status");
  var cards = [].slice.call(document.querySelectorAll(".ac-card")), main = document.getElementById("main");
  function fold(s){ return s.toLowerCase().normalize("NFKD").replace(/[\\u0300-\\u036f]/g, ""); }
  cards.forEach(function(c){
    c._t = fold(c.textContent);
    var dd = c.querySelector("dd"), b = document.createElement("button");
    b.type = "button"; b.className = "ac-show"; b.textContent = "Show definition";
    b.setAttribute("aria-expanded", "true"); b.setAttribute("aria-controls", dd.id);
    b.addEventListener("click", function(){
      var open = dd.hidden; dd.hidden = !open;
      b.setAttribute("aria-expanded", open ? "true" : "false");
      b.textContent = open ? "Hide definition" : "Show definition";
    });
    c.querySelector("dt").appendChild(b);
  });
  function setQuiz(on){
    main.classList.toggle("quiz", on);
    cards.forEach(function(c){
      var dd = c.querySelector("dd"), b = c.querySelector(".ac-show");
      dd.hidden = on; b.setAttribute("aria-expanded", on ? "false" : "true"); b.textContent = on ? "Show definition" : "Hide definition";
    });
  }
  var timer;
  function filter(){
    var s = fold(q.value.trim()), n = 0;
    cards.forEach(function(c){ var hit = !s || c._t.indexOf(s) >= 0; c.hidden = !hit; if (hit) n++; });
    [].forEach.call(document.querySelectorAll(".ac-sys"), function(sec){
      sec.hidden = !sec.querySelector(".ac-card:not([hidden])");
    });
    status.textContent = s ? (!n ? "No card has that word. Try a shorter one." : n === 1 ? "1 card matches." : n + " cards match.") : cards.length + " cards";
  }
  q.addEventListener("input", function(){ clearTimeout(timer); timer = setTimeout(filter, 200); });
  quiz.addEventListener("change", function(){ setQuiz(quiz.checked); });
  quiz.closest(".ac-quiz").hidden = false;
})();
</script>
'''


def main():
    bank = read_bank()
    levels = {int(k): v.capitalize() for k, v in bank.get('difficulty_key', {}).items()}
    systems = bank['systems']
    total = sum(len(s['cards']) for s in systems)
    toc = ''.join('<li><a href="#sys-%s">%s</a> (%d)</li>' % (e(s['id']), e(s['name']), len(s['cards'])) for s in systems)
    secs = []
    for s in systems:
        items = []
        for c in s['cards']:
            lvl = levels.get(c.get('difficulty'), '')
            items.append('<div class="ac-card"><dt>%s%s</dt><dd id="d-%s">%s</dd></div>'
                         % (e(c['term']), ' <span class="lvl">%s</span>' % lvl if lvl else '', e(c['id']), e(c['definition'])))
        secs.append('<section class="ac-sys" id="sys-%s" aria-labelledby="h-%s"><h2 id="h-%s">%s <span>%d cards</span></h2>'
                    '<dl class="ac-cards">%s</dl><p class="ac-top"><a href="#main">Back to top</a></p></section>'
                    % (e(s['id']), e(s['id']), e(s['id']), e(s['name']), len(s['cards']), ''.join(items)))
    main_html = f'''<main class="page" id="main" tabindex="-1">
<p class="back"><a class="btn outline sm" href="./">&lsaquo; Games</a></p>
<p class="kicker">Rosie's Rounds · Accessible version</p>
<h1>Anatomy and physiology cards</h1>
<p class="lead">All {total:,} cards from <a href="rosies-rounds/">Rosie's Rounds</a> on one page that works with a keyboard, a screen reader and zoom. Find a term with the search box, or choose <strong>Quiz yourself</strong> to hide each definition until you are ready to check it.</p>
<div class="ac-tools" role="search">
 <div class="ac-find"><label for="ac-q">Find a card</label><input id="ac-q" type="search" autocomplete="off" autocapitalize="none" spellcheck="false" placeholder="e.g. nephron, femur, insulin"></div>
 <div class="ac-quiz" hidden><input id="ac-quiz" type="checkbox"><label for="ac-quiz">Quiz yourself (hide definitions)</label></div>
</div>
<p class="ac-status" id="ac-status" role="status">{total:,} cards</p>
<nav aria-label="Body systems"><ul class="ac-toc">{toc}</ul></nav>
{''.join(secs)}
<p class="meta">These are the same anatomy and physiology cards as the game. Card levels: Core, Intermediate and Advanced.</p>
</main>'''
    page = open(GAMES, encoding='utf-8').read()
    title = "Anatomy and Physiology Cards (Rosie's Rounds accessible version) · OpenSourceNursing.ca"
    desc = "All %d anatomy and physiology flash cards from Rosie's Rounds, by body system, on one accessible page with search and a quiz-yourself mode." % total
    page = re.sub(r'<title>.*?</title>', '<title>%s</title>' % e(title), page, count=1, flags=re.S)
    for attr, nm, val in [('name', 'description', desc), ('property', 'og:title', title), ('property', 'og:description', desc),
                          ('name', 'twitter:title', title), ('name', 'twitter:description', desc),
                          ('property', 'og:url', SITE + '/games/anatomy-cards')]:
        page = re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(nm)), lambda m: m.group(1) + e(val) + m.group(2), page, count=1)
    page = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s/games/anatomy-cards">' % SITE, page, count=1)
    page = re.sub(r'<script id="osn-jsonld".*?</script>\r?\n?', '', page, count=1, flags=re.S)
    page = re.sub(r'<style id="anatomy-cards">.*?</style>\n?', '', page, flags=re.S)
    page = re.sub(r'<script id="anatomy-cards-js">.*?</script>\n?', '', page, flags=re.S)
    page = page.replace('</head>', CSS + '</head>', 1)
    page = re.sub(r'<main\b.*?</main>', lambda m: main_html, page, count=1, flags=re.S)
    page = page.replace('</body>', JS + '</body>', 1)
    # links in the copied header and footer are already relative to games/
    open(OUT, 'w', encoding='utf-8', newline='\n').write(page)
    print('wrote games/anatomy-cards.html: %d cards in %d body systems' % (total, len(systems)))


if __name__ == '__main__':
    main()
