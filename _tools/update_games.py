"""Copy the finished web builds of Critical Cues and Rosie's Rounds into the site, ready for Cloudflare.

Run from the site folder after building a game (PowerShell):
    python _tools\\update_games.py                  both games
    python _tools\\update_games.py critical-cues    one game

Cloudflare does not accept a file over 25 MiB. The Godot engine file (index.wasm) is about 38 MiB, so it is stored
compressed (index.wasm.gz, about 10 MiB) and cf-wasm-shim.js unpacks it in the student's browser (iOS 16.4 or later).
Only finished builds are copied: never put a game's raw art folder in this repository (Pixel Clinic licence).
"""
import gzip
import os
import shutil
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PROJECTS = os.path.join(os.path.expanduser('~'), 'GameDev', 'Projects')
GAMES = {'critical-cues': 'Critical-Cues', 'rosies-rounds': 'Rosies-Rounds'}
LIMIT = 25 * 1024 * 1024
TAG = '<script src="index.js"></script>'


def update(name):
    src = os.path.join(PROJECTS, GAMES[name], 'export', 'web')
    out = os.path.join(ROOT, 'games', name, 'play')
    page = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
    if page.count(TAG) != 1:
        raise SystemExit('%s: index.html does not load index.js the expected way; nothing was changed' % name)
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    for f in sorted(os.listdir(src)):
        if f.endswith('.import') or f == 'index.html':
            continue
        if f == 'index.wasm':
            with open(os.path.join(src, f), 'rb') as a, open(os.path.join(out, f + '.gz'), 'wb') as b:
                b.write(gzip.compress(a.read(), 9, mtime=0))
        else:
            shutil.copyfile(os.path.join(src, f), os.path.join(out, f))
    shutil.copyfile(os.path.join(ROOT, '_tools', 'cf-wasm-shim.js'), os.path.join(out, 'cf-wasm-shim.js'))
    page = page.replace(TAG, '<script src="cf-wasm-shim.js"></script>\n' + TAG)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(page)
    sizes = {f: os.path.getsize(os.path.join(out, f)) for f in os.listdir(out)}
    big = [f for f, n in sizes.items() if n > LIMIT]
    if big:
        raise SystemExit('%s: over the Cloudflare limit: %s' % (name, ', '.join(big)))
    print('%s: %d files, %.1f MB' % (name, len(sizes), sum(sizes.values()) / 1e6))


for g in sys.argv[1:] or GAMES:
    update(g)
