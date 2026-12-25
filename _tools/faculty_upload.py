"""Send the instructor files in faculty/ to private Cloudflare storage.

Why: the GitHub repository for this site is public, so the PDFs, Word files and .zip files in faculty/ are never
committed (faculty/.gitignore). The website is built from GitHub, so those files cannot reach it as ordinary pages.
They are kept instead in a private Cloudflare KV namespace (bound as FACULTY_FILES in wrangler.jsonc), and the access-code
gate (_faculty_gate/worker.js) hands them out after it has checked the code.

Run it after you add, change or remove a file in faculty/:

    python _tools/faculty_upload.py            sends every new or changed file
    python _tools/faculty_upload.py --prune    also removes stored files that are no longer in the folder
    python _tools/faculty_upload.py --check    only says what it would do

The two pages (faculty/index.html, faculty/sign-in.html) are not sent: they are published with the rest of the site.
A file's address on the site is /faculty/ and then its path in the folder, so files appear a minute or so after this ends.
"""
import os, sys, re, json, base64, hashlib, shutil, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
FAC = os.path.join(ROOT, 'faculty')
BINDING = 'FACULTY_FILES'
NOT_SENT = {'index.html', 'sign-in.html', 'README.md', '.gitignore'}   # the pages and notes, at the top of faculty/
SKIP_NAMES = {'thumbs.db', 'desktop.ini', '.ds_store'}
LIMIT = 24 * 1024 * 1024        # Cloudflare KV holds at most 25 MB in one file
BATCH = 40 * 1024 * 1024        # how much goes to Cloudflare in one request

ARGS = sys.argv[1:]
WHERE = ['--local'] if '--local' in ARGS else ['--remote']     # --local is for testing with "wrangler dev"
PRUNE, CHECK = '--prune' in ARGS, '--check' in ARGS


def stop(msg):
    print('\nStopped: ' + msg)
    sys.exit(1)


def wrangler(*args, quiet=False):
    exe = shutil.which('npx.cmd') or shutil.which('npx')
    if not exe:
        stop('Node.js (npx) was not found on this computer.')
    env = dict(os.environ, WRANGLER_HIDE_BANNER='true')
    r = subprocess.run([exe, 'wrangler', *args, '--binding', BINDING, *WHERE], cwd=ROOT, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode != 0:
        print(r.stdout[-1500:]); print(r.stderr[-1500:])
        stop('Wrangler could not do "' + ' '.join(args[:3]) + '". If it asked you to log in, run "npx.cmd wrangler login" and try again.')
    return r.stdout


def local_files():
    out = {}
    for folder, dirs, names in os.walk(FAC):
        dirs[:] = sorted(d for d in dirs if not d.startswith('.'))
        for n in sorted(names):
            path = os.path.join(folder, n)
            key = os.path.relpath(path, FAC).replace(os.sep, '/')
            if key in NOT_SENT or n.startswith(('~$', '.')) or n.lower() in SKIP_NAMES or n.lower().endswith(('.html', '.htm', '.md', '.py')):
                continue
            if not re.fullmatch(r'[A-Za-z0-9._/-]+', key):
                stop('"' + key + '" has a space, comma or other character that does not work in a web address. Rename it with letters, numbers, underscores and hyphens.')
            size = os.path.getsize(path)
            if size > LIMIT:
                stop('"' + key + '" is %.1f MB. One file can be at most 24 MB here.' % (size / 1e6))
            with open(path, 'rb') as f:
                data = f.read()
            out[key] = {'path': path, 'size': size, 'sha256': hashlib.sha256(data).hexdigest()}
    return out


def stored_files():
    text = wrangler('kv', 'key', 'list')
    # the list is a JSON array; Wrangler may print notices before it, some with a "[" of their own
    for m in re.finditer(r'\[', text):
        try:
            rows, _ = json.JSONDecoder().raw_decode(text[m.start():])
        except ValueError:
            continue
        if isinstance(rows, list) and all(isinstance(k, dict) and 'name' in k for k in rows):
            return {k['name']: (k.get('metadata') or {}) for k in rows}
    stop('Could not read the list of stored files.')


def linked_files():
    """The files that faculty/index.html links to."""
    page = open(os.path.join(FAC, 'index.html'), encoding='utf-8').read()
    return sorted(set(h for h in re.findall(r'href="/faculty/([^"#?]+)"', page) if not h.endswith(('.html', '/')) and '.' in h.rsplit('/', 1)[-1]))


def send(batch, tmp):
    rows = []
    for key, f in batch:
        with open(f['path'], 'rb') as fh:
            rows.append({'key': key, 'value': base64.b64encode(fh.read()).decode('ascii'), 'base64': True, 'metadata': {'sha256': f['sha256'], 'size': f['size']}})
    name = os.path.join(tmp, 'send.json')
    with open(name, 'w', encoding='utf-8') as out:
        json.dump(rows, out)
    wrangler('kv', 'bulk', 'put', name)


def main():
    if not os.path.isdir(FAC):
        stop('There is no faculty folder beside _tools.')
    here = local_files()
    if not here:
        stop('There are no instructor files in faculty/ on this computer. They are not on GitHub, so nothing was changed in storage.')
    there = stored_files()
    new = [k for k in here if k not in there]
    changed = [k for k in here if k in there and there[k].get('sha256') != here[k]['sha256']]
    gone = sorted(k for k in there if k not in here)
    missing = [k for k in linked_files() if k not in here]

    total = sum(f['size'] for f in here.values())
    print('faculty/: %d files, %.1f MB. In storage: %d files.' % (len(here), total / 1e6, len(there)))
    print('To send: %d new, %d changed. Already there and the same: %d.' % (len(new), len(changed), len(here) - len(new) - len(changed)))
    for k in (new + changed)[:12]:
        print('   ' + k)
    if len(new) + len(changed) > 12:
        print('   ... and %d more' % (len(new) + len(changed) - 12))
    if missing:
        print('\nCHECK: faculty/index.html links to %d file(s) that are not in the folder:' % len(missing))
        for k in missing[:10]:
            print('   ' + k)
    if gone:
        print('\n%d stored file(s) are no longer in the folder%s:' % (len(gone), ' and will be removed' if PRUNE else ' (add --prune to remove them)'))
        for k in gone[:10]:
            print('   ' + k)
    if CHECK:
        print('\n--check: nothing was changed.')
        return

    todo = [(k, here[k]) for k in new + changed]
    tmp = tempfile.mkdtemp(prefix='faculty_upload_')        # outside the site folder, and removed afterwards
    try:
        batch, weight, sent = [], 0, 0
        for item in todo:
            if batch and weight + item[1]['size'] * 4 // 3 > BATCH:
                send(batch, tmp); sent += len(batch); print('Sent %d of %d...' % (sent, len(todo))); batch, weight = [], 0
            batch.append(item); weight += item[1]['size'] * 4 // 3
        if batch:
            send(batch, tmp); sent += len(batch)
        if PRUNE and gone:
            name = os.path.join(tmp, 'remove.json')
            with open(name, 'w', encoding='utf-8') as out:
                json.dump(gone, out)
            wrangler('kv', 'bulk', 'delete', name, '--force')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print('\nDone: %d sent%s. Files show on the site within about a minute.' % (len(todo), (', %d removed' % len(gone)) if PRUNE and gone else ''))


if __name__ == '__main__':
    main()
