"""Apply the same edits to the three simulator files. Usage: ep.py edits.py [--dry]
edits.py defines EDITS = [(old, new) or (old, new, {'ehrsim-fr': new_fr, 'loyalist': new_loy}) ...]; every old text must be found exactly once per file
(or, with a dict key 'old' per file, that file's own old text). Line endings are kept."""
import sys,os,runpy
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
FILES=['ehrsim','loyalist','ehrsim-fr']
ed=runpy.run_path(sys.argv[1]); EDITS=ed['EDITS']; only=ed.get('FILES',FILES); dry='--dry' in sys.argv
texts={}
for f in only:
    s=open(f+'.html',encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
    for i,e in enumerate(EDITS):
        old,new=e[0],e[1]; opt=e[2] if len(e)>2 else {}
        if f in opt:
            v=opt[f]
            if v is None: continue
            if isinstance(v,tuple): old,new=v
            else: new=v
        n=s.count(old)
        if n!=1: sys.exit('%s: edit %d found %d times: %s'%(f,i,n,old[:90]))
        s=s.replace(old,new)
    texts[f]=(s.replace('\n','\r\n') if crlf else s)
if not dry:
    for f,s in texts.items(): open(f+'.html','w',encoding='utf-8',newline='').write(s)
print('ok' if not dry else 'would apply',len(EDITS),'edits to',', '.join(texts))
