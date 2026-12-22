# list cross-chapter "Section N.M" with the plan's skill title, for eye-checking
import re,glob,html,sys
plan=open('BOOK_PLAN.md',encoding='utf8').read()
sk={}; c=None
for l in plan[plan.index('## Skills inventory'):].splitlines():
    m=re.match(r'### Ch (\d+)',l)
    if m: c=m.group(1); n=0; continue
    if c and l.startswith('| ') and not l.startswith('| Skill'):
        n+=1; sk[f'{c}.{n}']=l.split('|')[1].strip()
# finished chapters: use the real page titles
for f in glob.glob('ch[0-9][0-9]_meta.py'):
    for n,t in re.findall(r'"(\d+\.\d+) ([^"]+)"',open(f,encoding='utf8').read()): sk[n]=t
print(len(sk),'skills in plan')
want=sys.argv[1:]
for f in sorted(glob.glob('ch[0-9][0-9]_*.py')):
    c=int(f[2:4])
    if want and str(c) not in want: continue
    s=html.unescape(re.sub('<[^>]+>','',open(f,encoding='utf8').read()))
    for m in re.finditer(r'Sections? ((?:\d+\.\d+(?:, | and | to )?)+)',s):
        for n in re.findall(r'\d+\.\d+',m.group(1)):
            if int(n.split('.')[0])!=c and n!='1.1' : print(f[:6],n,'=',sk.get(n,'*** NOT IN PLAN')[:48],'|',s[max(0,m.start()-70):m.start()].replace('\n',' '))
