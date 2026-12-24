/* The faculty section of OpenSourceNursing.ca: everything under /faculty opens only with an access code.

   How it works
   - wrangler.jsonc sends every address that starts with /faculty here before any file is served ("run_worker_first").
   - A visitor without a pass gets the sign-in page (faculty/sign-in.html), whatever address they asked for.
   - The right code sets a cookie that lasts 30 days in that browser. The cookie is signed with the code itself,
     so changing the code signs everybody out.
   - The code is never in this file or anywhere in the site folder. It is a Cloudflare secret named FACULTY_CODE:

         npx wrangler secret put FACULTY_CODE

     Several codes can be active at once (one for each school, or an old and a new one during a change):
     separate them with commas. Capital letters do not matter.
   - Until FACULTY_CODE is set, the section stays closed to everyone.

   The rest of the site never runs this file: its pages are served directly, as before. */

const AREA = '/faculty';
const HOME = '/faculty/';
const SIGN_IN = '/faculty/sign-in';
const SIGN_OUT = '/faculty/sign-out';
const COOKIE = 'osn_faculty';
const DAYS = 30;

const WRONG = 'That code did not work. Check it and try again.';
const TOO_MANY = 'Too many tries. Wait a minute, then try again.';
const NOT_READY = 'The faculty section is not open yet. Please check back soon.';

const text = new TextEncoder();

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname;
    // Anything else that reaches this file (an address with no page, for example) is answered by the site as usual
    if (path !== AREA && !path.startsWith(AREA + '/')) return env.ASSETS.fetch(request);
    try {
      return closed(await gate(request, env, url));
    } catch (err) {
      console.error('faculty gate:', err && err.stack || err);
      return closed(new Response('Something went wrong. Please try again.', { status: 500, headers: { 'Content-Type': 'text/plain; charset=utf-8' } }));
    }
  }
};

async function gate(request, env, url) {
  const path = url.pathname;
  const codes = String(env.FACULTY_CODE || '').split(/[,\n]/).map(tidy).filter(Boolean);
  if (!codes.length) return signInPage(env, url, 503, NOT_READY);

  if (path === SIGN_OUT) {
    return new Response(null, { status: 303, headers: { Location: HOME, 'Set-Cookie': cookie('', 0) } });
  }

  if (request.method === 'POST') {
    if (env.FACULTY_LIMITER) {
      const who = request.headers.get('CF-Connecting-IP') || 'unknown';
      const { success } = await env.FACULTY_LIMITER.limit({ key: 'faculty-code:' + who });
      if (!success) return signInPage(env, url, 429, TOO_MANY);
    }
    let tried = '';
    try { tried = tidy((await request.formData()).get('code')); } catch (e) {}
    const code = await matching(tried, codes);
    if (!code) return signInPage(env, url, 401, WRONG);
    const ends = Math.floor(Date.now() / 1000) + DAYS * 86400;
    const back = isSignIn(path) ? HOME : path + url.search;
    return new Response(null, { status: 303, headers: { Location: back, 'Set-Cookie': cookie(ends + '.' + await sign(code, ends), DAYS * 86400) } });
  }

  if (await hasPass(request, codes)) {
    if (isSignIn(path)) return new Response(null, { status: 303, headers: { Location: HOME } });
    return env.ASSETS.fetch(request);
  }
  return signInPage(env, url, 401, '');
}

function isSignIn(path) {
  return path === SIGN_IN || path === SIGN_IN + '.html';
}

// A code as typed or as stored: no spaces around it, capital letters ignored
function tidy(value) {
  return typeof value === 'string' ? value.normalize('NFKC').trim().toLowerCase() : '';
}

function hmacKey(secret) {
  return crypto.subtle.importKey('raw', text.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
}

// The stored code that the typed one equals, or null. Both are run through the same keyed hash first,
// so the time the comparison takes says nothing about how close a guess was.
async function matching(tried, codes) {
  if (!tried || tried.length > 200) return null;
  const probe = text.encode('osn-faculty-code-check');
  const mine = await crypto.subtle.sign('HMAC', await hmacKey(tried), probe);
  let found = null;
  for (const code of codes) {
    if (await crypto.subtle.verify('HMAC', await hmacKey(code), mine, probe)) found = found || code;
  }
  return found;
}

async function sign(code, ends) {
  const mac = await crypto.subtle.sign('HMAC', await hmacKey(code), text.encode('osn-faculty-pass.' + ends));
  return btoa(String.fromCharCode(...new Uint8Array(mac))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

async function hasPass(request, codes) {
  const m = (request.headers.get('Cookie') || '').match(new RegExp('(?:^|;\\s*)' + COOKIE + '=(\\d{1,12})\\.([A-Za-z0-9_-]{20,64})(?:;|$)'));
  if (!m) return false;
  const ends = Number(m[1]);
  if (!(ends > Date.now() / 1000)) return false;
  let mac;
  try {
    mac = Uint8Array.from(atob(m[2].replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  } catch (e) {
    return false;
  }
  const signed = text.encode('osn-faculty-pass.' + ends);
  let ok = false;
  for (const code of codes) {
    if (await crypto.subtle.verify('HMAC', await hmacKey(code), mac, signed)) ok = true;
  }
  return ok;
}

function cookie(value, seconds) {
  return COOKIE + '=' + value + '; Path=' + AREA + '; Max-Age=' + seconds + '; HttpOnly; Secure; SameSite=Lax';
}

// The sign-in page is an ordinary page of the site (faculty/sign-in.html), so its look is edited there.
// A message goes into its <p id="gate-msg">.
async function signInPage(env, url, status, message) {
  let page = null;
  try {
    page = await env.ASSETS.fetch(new Request(new URL(SIGN_IN, url), { headers: { Accept: 'text/html' } }));
  } catch (e) {}
  if (!page || page.status !== 200) {
    // faculty/sign-in.html is missing: a plain form still lets people in
    const plain = '<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' +
      '<meta name="robots" content="noindex"><title>Faculty resources · OpenSourceNursing.ca</title></head><body><h1>Faculty resources</h1>' +
      (message ? '<p role="alert">' + message + '</p>' : '') +
      '<form method="post"><label for="code">Access code</label> <input type="password" id="code" name="code" required autocomplete="current-password"> ' +
      '<button type="submit">Continue</button></form><p><a href="/">Home page</a></p></body></html>';
    return new Response(plain, { status, headers: { 'Content-Type': 'text/html; charset=utf-8' } });
  }
  const headers = new Headers(page.headers);
  headers.delete('ETag');
  headers.delete('Content-Length');
  const shown = new Response(page.body, { status, headers });
  if (!message) return shown;
  return new HTMLRewriter().on('#gate-msg', {
    element(el) {
      el.removeAttribute('hidden');
      el.setInnerContent(message);
    }
  }).transform(shown);
}

// Nothing from this section is kept by browsers or shared caches, or listed by search engines
function closed(response) {
  const out = new Response(response.body, response);
  out.headers.set('Cache-Control', 'private, no-store');
  out.headers.set('X-Robots-Tag', 'noindex, nofollow');
  if (!out.headers.has('X-Content-Type-Options')) out.headers.set('X-Content-Type-Options', 'nosniff');
  if (!out.headers.has('Referrer-Policy')) out.headers.set('Referrer-Policy', 'strict-origin-when-cross-origin');
  return out;
}
