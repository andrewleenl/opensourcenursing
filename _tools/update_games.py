"""Copy the finished web builds of Critical Cues and Rosie's Rounds into the site, ready for Cloudflare.

Run from the site folder after building a game (PowerShell):
    python _tools\\update_games.py                  both games
    python _tools\\update_games.py critical-cues    one game

Cloudflare does not accept a file over 25 MiB. The Godot engine file (index.wasm) is about 38 MiB, so it is stored
compressed (.wasm.gz, about 10 MiB) and cf-wasm-shim.js unpacks it in the student's browser (iOS 16.4 or later).
The big files are named by their contents, so a browser can keep them for a year (_headers) and a new build gets a new name:
    games/engine/godot-<fingerprint>.*           the engine, one copy for every game built with the same Godot version
    games/<game>/play/data/<game>-<fingerprint>.pck.gz  the game itself, compressed, and unpacked by the same shim
Godot's text data for Burmese, Chinese, Japanese, Khmer, Lao and Thai (icudt_godot.dat, 5 MB) is left out: see slim().
The game's page (games/<game>/index.html) shows a picture and "Play (20 MB download)". Nothing is fetched before that is
pressed (games/fullscreen.js). This script writes the size into it.
Only finished builds are copied: never put a game's raw art folder in this repository (Pixel Clinic licence).
"""
import gzip
import hashlib
import os
import re
import shutil
import struct
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PROJECTS = os.path.join(os.path.expanduser('~'), 'GameDev', 'Projects')
GAMES = {'critical-cues': 'Critical-Cues', 'rosies-rounds': 'Rosies-Rounds'}
LIMIT = 25 * 1024 * 1024
TAG = '<script src="index.js"></script>'
ENGINE = ('index.js', 'index.wasm', 'index.audio.worklet.js', 'index.audio.position.worklet.js')
ENGINE_DIR = os.path.join(ROOT, 'games', 'engine')


def read(path):
    with open(path, 'rb') as fh:
        return fh.read()


def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as fh:
        fh.write(data)


def swap(page, old, new):
    if page.count(old) != 1:
        raise SystemExit('index.html does not have %s exactly once; nothing was changed' % old)
    return page.replace(old, new)


LEAVE_OUT = {'icudt_godot.dat'}      # finds where lines may break in languages written without spaces: the games are in English


def slim(pack):
    """The game file (.pck, format 4 of Godot 4.7) without the files in LEAVE_OUT. Another format is returned as it is."""
    if pack[:4] != b'GDPC' or struct.unpack_from('<I', pack, 4)[0] != 4:
        print('  note: a new .pck format, so nothing was left out of it')
        return pack
    base, at = struct.unpack_from('<QQ', pack, 24)
    count, p, files = struct.unpack_from('<I', pack, at)[0], at + 4, []
    for _ in range(count):
        n = struct.unpack_from('<I', pack, p)[0]
        name, (start, size) = pack[p + 4:p + 4 + n], struct.unpack_from('<QQ', pack, p + 4 + n)
        files.append((name, start, size, pack[p + 20 + n:p + 40 + n]))      # the last part: its MD5 and flags
        p += 40 + n
    keep = [f for f in files if f[0].rstrip(b'\0').decode() not in LEAVE_OUT]
    if len(keep) == len(files):
        return pack
    body, where = bytearray(), {}
    for name, start, size, _ in sorted(keep, key=lambda f: f[1]):
        where[name] = len(body)
        body += pack[base + start:base + start + size]
        body += bytes(-len(body) % 16)
    head = bytearray(pack[:base])
    struct.pack_into('<Q', head, 32, base + len(body))
    listing = struct.pack('<I', len(keep)) + b''.join(
        struct.pack('<I', len(name)) + name + struct.pack('<QQ', where[name], size) + rest for name, _, size, rest in keep)
    return bytes(head + body + listing)


def update(name):
    src = os.path.join(PROJECTS, GAMES[name], 'export', 'web')
    out = os.path.join(ROOT, 'games', name, 'play')
    page = read(os.path.join(src, 'index.html')).decode('utf-8').replace('\r\n', '\n')
    pack = slim(read(os.path.join(src, 'index.pck')))
    shim = read(os.path.join(ROOT, '_tools', 'cf-wasm-shim.js')).replace(b'\r\n', b'\n')
    parts = {f: read(os.path.join(src, f)) for f in ENGINE}
    engine = 'godot-' + hashlib.sha256(b''.join(parts[f] for f in ENGINE) + shim).hexdigest()[:8]
    data = 'data/%s-%s.pck' % (name, hashlib.sha256(pack).hexdigest()[:8])

    # Godot looks for the engine beside "executable" and for the game at "mainPack"
    base = '../../engine/' + engine
    page = swap(page, TAG, '<script src="%s.shim.js"></script>\n<script src="%s.js"></script>' % (base, base))
    page = swap(page, '"executable":"index"', '"executable":"%s","mainPack":"%s"' % (base, data))
    page, n = re.subn(r'"index\.pck":\d+', '"%s":%d' % (data, len(pack)), page)      # the loading bar counts the unpacked size
    if n != 1:
        raise SystemExit('index.html does not have the size of index.pck exactly once; nothing was changed')
    page = swap(page, '"index.wasm":', '"%s.wasm":' % base)

    if os.path.isdir(out):
        shutil.rmtree(out)
    for f in sorted(os.listdir(src)):
        if f.endswith('.import') or f in ENGINE or f in ('index.html', 'index.pck'):
            continue
        write(os.path.join(out, f), read(os.path.join(src, f)))
    write(os.path.join(out, 'index.html'), page.encode('utf-8'))
    write(os.path.join(out, data + '.gz'), gzip.compress(pack, 9, mtime=0))
    for f, body in parts.items():
        to = os.path.join(ENGINE_DIR, engine + f[len('index'):])
        if f.endswith('.wasm'):
            to, body = to + '.gz', gzip.compress(body, 9, mtime=0)
        write(to, body)
    write(os.path.join(ENGINE_DIR, engine + '.shim.js'), shim)

    load = [os.path.join(out, data + '.gz')] + [os.path.join(ENGINE_DIR, engine + x) for x in ('.wasm.gz', '.js')]
    size = '%d MB' % round(sum(os.path.getsize(f) for f in load) / 1e6)
    door = os.path.join(ROOT, 'games', name, 'index.html')
    text = read(door).decode('utf-8')
    text, n = re.subn(r'Play \(\d+ MB download\)', 'Play (%s download)' % size, text)
    if n != 1:
        raise SystemExit('%s: the page has no "Play (… MB download)" button' % name)
    write(door, text.encode('utf-8'))
    print('%s: %s, engine %s' % (name, size, engine))


def tidy():
    """Remove an engine that no game uses any more, and stop if a file is too big for Cloudflare."""
    used = set()
    for name in GAMES:
        used.update(re.findall(r'engine/(godot-\w+)\.js', read(os.path.join(ROOT, 'games', name, 'play', 'index.html')).decode('utf-8')))
    for f in sorted(os.listdir(ENGINE_DIR)):
        if f.split('.')[0] not in used:
            os.remove(os.path.join(ENGINE_DIR, f))
    for folder, _, files in os.walk(os.path.join(ROOT, 'games')):
        for f in files:
            if os.path.getsize(os.path.join(folder, f)) > LIMIT:
                raise SystemExit('over the Cloudflare limit: ' + os.path.join(folder, f))


for g in sys.argv[1:] or GAMES:
    update(g)
tidy()
