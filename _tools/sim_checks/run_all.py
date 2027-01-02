"""Run every simulator check on all three files, side by side, and print each result. About twenty minutes; "quick" takes about two.
   Nothing is printed until the end.
   python _tools/sim_checks/run_all.py            every check
   python _tools/sim_checks/run_all.py quick      the smoke, clock, storage, PDF, handheld scanner, report verification, offline, charting and content tests only"""
import sys,os,time,subprocess,concurrent.futures
HERE=os.path.dirname(os.path.abspath(__file__)); SIMS=['ehrsim','loyalist','ehrsim-fr']
quick='quick' in sys.argv[1:]
jobs=[('smoke.py',[]),('clock.py',[]),('storage.py',[]),('pdfs.py',[]),('scanner.py',[]),('verify.py',[]),('offline.py',[]),('charting.py',[]),('content.py',[])]
AXE=os.path.exists(os.environ.get('SIM_AXE') or os.path.join(HERE,'axe.min.js'))
print('accessibility checker (axe): '+('on' if AXE else 'NOT FOUND, so its checks are skipped: see simlib.py'),flush=True)
if not quick: jobs+=[(s,[f]) for s in ('sweep.py','windows.py','focus.py','busy.py') for f in SIMS]
def run(job):
    t=time.time(); r=subprocess.run([sys.executable,os.path.join(HERE,job[0])]+job[1],capture_output=True,text=True,encoding='utf-8',errors='replace',env=dict(os.environ,PYTHONIOENCODING='utf-8'))
    return job,r.returncode,(r.stdout+r.stderr).strip(),time.time()-t
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for job,code,out,secs in ex.map(run,jobs):
        print('=====',job[0],' '.join(job[1]),'(%d s)'%secs,'' if code==0 else '(exit %d)'%code,flush=True); print(out[-3000:] if len(out)>3000 else out,flush=True); print()
