"""Shared by the simulator checks: a local web server for the site folder, the test browser, and the command line."""
import os,sys,threading,http.server
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,'..','..'))
SIMS=['ehrsim','loyalist','ehrsim-fr']
# axe-core is not kept in the repository (about 500 KB). Set SIM_AXE to the path of an axe.min.js (or put one in this folder) to add its accessibility checks; without it they are skipped, and run_all.py says so.
_axe=os.environ.get('SIM_AXE') or os.path.join(HERE,'axe.min.js')
AXE=open(_axe,encoding='utf-8').read() if os.path.exists(_axe) else None

class _H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def translate_path(self,path):      # Cloudflare serves /ehrsim for ehrsim.html
        p=super().translate_path(path)
        return p+'.html' if not os.path.exists(p) and os.path.exists(p+'.html') else p

def serve():
    os.chdir(ROOT)
    http.server.ThreadingHTTPServer.request_queue_size=128
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),_H); threading.Thread(target=srv.serve_forever,daemon=True).start()
    return 'http://127.0.0.1:%d/'%srv.server_port

def launch(p):
    """Playwright's own Chrome by default. BROWSER=webkit uses Playwright's Safari-like engine (set WEBKIT_EXE if the installed build is not the one Playwright expects)."""
    if os.environ.get('BROWSER')=='webkit':
        exe=os.environ.get('WEBKIT_EXE')
        return p.webkit.launch(executable_path=exe) if exe else p.webkit.launch()
    return p.chromium.launch(headless=True)

def files_and_ids():
    """Arguments: simulator names (ehrsim, loyalist, ehrsim-fr; all three if none) and, optionally, simulation ids as one comma list (m1,c3)."""
    args=[a[:-5] if a.endswith('.html') else a for a in sys.argv[1:]]
    files=[a for a in args if a in SIMS]; ids=[a for a in args if a not in SIMS]
    return files or SIMS, (ids[0].split(',') if ids else None)
