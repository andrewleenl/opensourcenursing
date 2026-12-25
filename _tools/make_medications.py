"""Makes medications.html: every medication the two nursing textbooks name with its class in square brackets,
"furosemide [loop diuretic]", from A to Z, with the class as the books give it and the sections to read.

    python _tools/make_medications.py [output file]      (add --list to print the names and classes only)

Nothing is typed in by hand: the names, classes and sections come from the chapters. _tools/medications.txt holds the few
corrections the reading rules need (a name to drop, or to write another way). The other names a medication is searched
under (Lasix, Tylenol) come from the list SAME in search.html. The page frame and the look are copied from
medsurg-glossary.html. Run optimize_site.py afterwards.
"""
import collections, glob, html, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
TITLE = 'Medications A to Z'
DESC = 'The medications named in two free Canadian nursing textbooks, from A to Z, each with its class and the sections to read about it.'
BOOKS = [('Medical-Surgical_Nursing/Ch*.html', 'Medical-Surgical Nursing'), ('Clinical_Nursing_Skills/CNS*.html', 'Clinical Nursing Skills')]
# words that end a two-word name ("potassium chloride") and words that begin one ("insulin glargine")
TAILS = set('chloride sulfate sulphate acid lactate gluconate bicarbonate oxide hydroxide phosphate phosphates carbonate citrate nitrate bromide dinitrate mononitrate '
            'succinate tartrate fumarate alfa peroxide sulfadiazine glycol iodine glargine lispro aspart detemir degludec glulisine nph regular k d b12 c d3 b1 b6 '
            'concentrate complex globulin albumin plasma platelets cells charcoal salts solution enema water saline dextrose acetate disoproxil alafenamide beta-1a beta-1b '
            'cyclosilicate zirconium emulsion carboxymaltose sucrose valerate propionate furoate maleate mesylate besylate hydrochloride bitartrate pamoate decanoate hydrobromide subsalicylate sulfonate polystyrene toxin sodium therapy replacement system intrauterine biguanide vaccine'.split())
HEADS = set('insulin vitamin sodium potassium magnesium calcium ferrous ferric aluminum lithium nitrous folic tranexamic valproic zoledronic ursodeoxycholic '
            'mycophenolate medroxyprogesterone silver zinc iron human regular unfractionated activated polyethylene hypertonic isotonic nitroglycerin fentanyl '
            'conjugated tetanus hepatitis pneumococcal influenza immune prothrombin fresh packed red sterile normal lactated glucose oral benzathine bismuth botulinum ethinyl rabies zoster recombinant conjugate'.split())
NOT = set('and or with of the a an to for such as like on taking receiving give given giving hold holding by plus than from if when while after before her his their '
          'iv im oral subcutaneous nebulized inhaled topical intranasal intravenous sublingual rectal intrathecal epidural transdermal buccal ophthalmic '
          'dose doses daily prescribed scheduled prn regular low-dose high-dose long-acting short-acting rapid-acting basal bolus started starting continue continued '
          'stop stopped is are was were be been has have had receives received takes took also not no include includes including e.g. i.e. usually often then '
          'both either only still now new home his her mg mcg g ml units unit mmol l add its use uses using need needs needed avoid consider order ordered orders'.split())
# words of a dose or a form after the name: "ramipril 10 mg daily [ACE inhibitor]", "hydrocortisone cream [topical corticosteroid]"
DOSE = set('mg mcg g ml l units unit mmol meq daily twice once every hours hour h at bedtime morning night iv po im subcut subcutaneous subcutaneously orally oral intravenous prn '
           'cream ointment gel drops patch spray tablet tablets capsule capsules inhaler infusion injection extended-release immediate-release sustained-release '
           'doses dose times a day per kg min over as needed with meals breakfast supper in the and by mouth eye ear nasal topical sublingual rectal transdermal powder jelly solution high low'.split())



def words(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'</?(?:p|li|td|th|div|h\d|tr|br|dt|dd|caption|figcaption)\b[^>]*>', ' . ', s)))
    return re.sub(r'\s+', ' ', s.replace('’', "'"))


def sections():
    for pattern, book in BOOKS:
        for f in sorted(glob.glob(os.path.join(ROOT, *pattern.split('/')))):
            d = json.loads(re.search(r'<script[^>]*id="data"[^>]*>(.*?)</script>', open(f, encoding='utf-8').read(), re.S)[1])
            sec = None
            for p in d['pages']:      # cases and questions count for finding names, and are filed under no section
                m = re.match(r'(\w+\.\d+)\s', words(p['title']))
                text = words((p.get('html') or '') + ' ' + (p.get('case') or ''))
                if p.get('qids'):
                    text += ' ' + words(' '.join(q.get('stem', '') + ' ' + ' '.join(map(str, q.get('opts') or [])) + ' ' + q.get('rat', '') for q in d['questions'] if q['id'] in p['qids']))
                yield {'book': book, 'n': m[1] if m else None, 'name': html.unescape(re.sub('<[^>]+>', '', p['title'])), 'text': text,
                       'url': pattern.split('/')[0] + '/' + os.path.basename(f) + '#' + p['id']}


def a_class(c):
    """True for a class of medication in the brackets, not an organization's short form or a group of medications."""
    return bool(re.search(r'[a-z]{4}', c)) and not re.match(r'[A-Z][a-z]{2}', c) and not re.fullmatch(r'class|sic|.*\b(agents|analgesics|inhibitors|anticoagulants|antagonists|agonists|blockers|paralytics|antibiotics|drugs|diuretics|steroids|corticosteroids)', c) \
        and not re.search(r'\d{4}|et al|see |Canada|Ontario|Table|Figure|emphasis|added|[Gg]uidelines?$|^number$', c)


def name_before(text):
    """The medication's name at the end of text: its last word, with the word before it where the two make one name."""
    toks = re.findall(r"[\w%.'\u2013/-]+", re.split(r'[.;:(),"\u201c\u201d!?]\s|[()\[\]]', text)[-1])
    while toks and (toks[-1].lower() in DOSE or re.fullmatch(r'[\d.,/\u2013-]+|q\d+h|\d+(\.\d+)?(mg|mcg|g|mL|h)', toks[-1])) and not (toks[-1].lower() in ('water', 'in') or re.fullmatch(r'\d+(\.\d+)?%', toks[-1])):
        toks.pop()
    if not toks:
        return None
    name = [toks[-1]]
    for t in reversed(toks[:-1]):
        low, first = t.lower(), name[0].lower()
        if low in NOT and low not in ('regular', 'oral'):
            break
        if (first in TAILS or low in HEADS or re.fullmatch(r'\d+(\.\d+)?%', t) or t.endswith("'s")) and len(name) < 4:
            name.insert(0, t)
        else:
            break
    while len(name) > 1 and name[0].lower() in ('oral', 'regular', 'normal', 'sterile') and name[1].lower() not in ('insulin', 'rehydration', 'saline', 'water'):
        name.pop(0)
    if re.fullmatch(r'[a-z-]+[^s]s', name[-1].lower()) and not re.search(r'(us|is|platelets|cells|salts|phosphates|sennosides)$', name[-1]):      # "opioids", "antibiotics": a group, not a medication
        return None
    out = ' '.join(w if re.search(r'[A-Z]', w[1:]) or re.search(r'\d', w) or w.endswith("'s") else w.lower() for w in name)
    return out if re.search(r'[a-zA-Z]{3}', out) else None


def rules():
    drop, write = set(), {}
    path = os.path.join(ROOT, '_tools', 'medications.txt')
    for line in open(path, encoding='utf-8') if os.path.exists(path) else []:
        if line.strip() and not line.startswith('#'):
            a, _, b = [x.strip() for x in line.partition('=')]
            if b:
                write[a] = b
            else:
                drop.add(a)
    return drop, write


def collect(pages):
    drop, write = rules()
    meds = {}
    for p in pages:
        for m in re.finditer(r'\[([^\]\d][^\]]{2,70})\]', p['text']):
            c = m[1].strip()
            if not a_class(c):
                continue
            n = name_before(p['text'][max(0, m.start() - 90):m.start()].rstrip())
            n = write.get(n, n)
            if not n or n in drop:
                continue
            e = meds.setdefault(n.lower().replace('\u2013', '-'), {'names': collections.Counter(), 'classes': collections.Counter(), 'in': collections.Counter()})
            e['names'][n] += 1
            e['classes'][c] += 1
            if p['n']:
                e['in'][p['url']] += 1
    return meds


# Other names. The search page's list is all in small letters; a brand name gets its capital here, and these are written their own way.
# A product that holds a second medication as well (Symbicort, Percocet) is not another name for one of them, so it is left out.
WRITE = {'epipen': 'EpiPen', 'solu-cortef': 'Solu-Cortef', 'solu-medrol': 'Solu-Medrol', 'oxycontin': 'OxyContin', 'glucagen': 'GlucaGen', 'restoralax': 'RestoraLAX',
         'peg 3350': 'PEG 3350', 'hctz': 'HCTZ', 'paracetamol': 'paracetamol', 'adrenaline': 'adrenaline', 'noradrenaline': 'noradrenaline', 'albuterol': 'albuterol',
         'acetylsalicylic acid': 'acetylsalicylic acid'}
LEAVE = set('symbicort suboxone sinemet septra bactrim percocet nitro solucortef solumedrol'.split())


def also():
    """Other names from the search page's own list: {"furosemide": ["Lasix"]}"""
    s = open(os.path.join(ROOT, 'search.html'), encoding='utf-8').read()
    out = {}
    for group in re.findall(r'"([^"]+)"', s[s.index('var SAME = ['):s.index('];', s.index('var SAME = ['))]):
        ws = [w.strip() for w in group.split(',')]
        for w in ws:
            out[w] = [WRITE.get(x, x[0].upper() + x[1:]) for x in ws if x != w and x not in LEAVE]
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    pages = list(sections())
    meds = collect(pages)
    if '--list' in sys.argv:
        for k in sorted(meds):
            e = meds[k]
            print('%-38s %3d  %s' % (e['names'].most_common(1)[0][0], sum(e['names'].values()), ' | '.join('%s (%d)' % x for x in e['classes'].most_common(3))))
        print(len(meds), 'names')
        return
    byurl, other, groups, links = {p['url']: p for p in pages}, also(), {}, 0
    for k in sorted(meds, key=lambda k: (re.sub(r'^[\d.%\s]+', '', k), float((re.match(r'[\d.]+', k) or [0])[0]))):      # "0.9% sodium chloride" is under S, weakest first
        e = meds[k]
        name, cls = e['names'].most_common(1)[0][0], e['classes'].most_common(1)[0][0]
        # where to read: the sections that name it with its class most often, then those that name it most
        say = re.compile(r'(?i)\b%s\b' % re.escape(k))
        named = e['in'] or {p['url']: 0 for p in pages if p['n'] and say.search(p['text'])}      # named with its class only in a case or a question: the sections that name it
        best = sorted(named, key=lambda u: (-named[u], -len(say.findall(byurl[u]['text'])), u))[:3]
        best.sort(key=lambda u: [(i, [int(x) for x in re.findall(r'\d+', byurl[u]['n'])]) for i, b in enumerate(BOOKS) if b[1] == byurl[u]['book']][0])
        where, book = '', None
        for u in best:      # "Medical-Surgical Nursing 5.4, 5.7; Clinical Nursing Skills 12.3": the book is named once
            p = byurl[u]
            full = '%s %s' % (p['book'], p['n'])
            where += ('' if book is None else ', ' if book == p['book'] else '; ') + ('<a href="%s" title="%s">%s</a>' % (u, html.escape(p['name']), full) if book != p['book'] else
                                                                                '<a href="%s" title="%s" aria-label="%s">%s</a>' % (u, html.escape(p['name']), full, p['n']))
            book = p['book']
        links += len(best)
        aka = [x for x in other.get(k, []) if x.lower() not in meds]
        dd = '<dd>%s%s%s</dd>' % (html.escape(cls), ' <span class="gl-aka">Also called: %s</span>' % html.escape(', '.join(aka)) if aka else '', ' <span class="gl-where">(%s)</span>' % where if where else '')
        letter = re.sub(r'^[\d.%\s]+', '', name)[0].upper()
        groups.setdefault(letter, []).append('<div><dt>%s</dt>%s</div>' % (html.escape(name), dd))
    count = sum(map(len, groups.values()))
    body = '''<p class="back"><a class="foot-link" href="./">&lsaquo; Home</a></p>
<h1>Medications A to Z</h1>
<p class="lead">The medications named in <em>Medical-Surgical Nursing</em> and <em>Clinical Nursing Skills</em>, each with its class as the books give it and the sections to read. The names are the generic names used in Canada. This list is a way into the books, not a drug guide: check doses and cautions in your agency&rsquo;s drug reference.</p>
<div class="gl-tools" role="search"><label for="glFind">Find a medication or a class</label>
<input type="search" id="glFind" aria-label="Find a medication or a class" placeholder="e.g. furosemide, Lasix, loop diuretic" autocomplete="off">
<p id="glCount" role="status">%d medications</p>
<nav class="gl-az" aria-label="Letters">%s</nav></div>
<div class="gl">
%s
</div>
''' % (count, ''.join('<a href="#gl-%s">%s</a>' % (g.lower(), g) for g in groups),
       '\n'.join('<section aria-labelledby="gl-%s"><h2 id="gl-%s">%s</h2><dl>\n%s\n</dl></section>' % (g.lower(), g.lower(), g, '\n'.join(v)) for g, v in groups.items()))
    s = open(os.path.join(ROOT, 'medsurg-glossary.html'), encoding='utf-8', newline='').read()
    old, desc = re.search(r'<title>(.*?) ·', s)[1], re.search(r'<meta name="description" content="([^"]*)"', s)[1]
    s = s.replace(desc, DESC).replace('<title>' + old, '<title>' + TITLE).replace('content="%s ·' % old, 'content="%s ·' % TITLE)
    s = s.replace('opensourcenursing.ca/medsurg-glossary"', 'opensourcenursing.ca/medications"')
    s = re.sub(r'<script id="osn-jsonld".*?</script>\s*', '', s, flags=re.S)
    s = s.replace('</head>', '<style id="med-style">\n.gl dd span:is(.gl-where,.gl-aka){white-space:normal}\n.gl-where a{white-space:nowrap}\n.gl-aka{display:block}\n</style>\n</head>', 1)
    s = re.sub(r'(<main\b[^>]*>).*?(</main>)', lambda m: m[1] + '\n' + body + m[2], s, flags=re.S)
    s = s.replace('" terms"', '" medications"').replace("'No terms match.", "'No medications match.").replace('/* Find a term: every word typed must begin a word in the term or its definition. */', '/* Find a medication: every word typed must begin a word in its name, its class or another name it is searched under. */')
    out = args[0] if args else os.path.join(ROOT, 'medications.html')
    open(out, 'w', encoding='utf-8', newline='').write(s)
    print('wrote', os.path.basename(out), count, 'medications,', links, 'links')


if __name__ == '__main__':
    main()
