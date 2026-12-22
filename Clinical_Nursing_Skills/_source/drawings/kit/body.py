"""Dresses a posed Human: skin, hair, a simple face, and clothes cut cleanly at the sleeve, hem and neck."""
import numpy as np
from human import *
from draw3d import *
from scipy.sparse import coo_matrix

def _smooth(v, q, n=8, k=.5):
    e = np.concatenate([q, np.roll(q, -1, 1)], 0); a, b = np.concatenate([q[:, i] for i in range(4)]), np.concatenate([np.roll(q, -1, 1)[:, i] for i in range(4)])
    A = coo_matrix((np.ones(len(a) * 2), (np.r_[a, b], np.r_[b, a])), (len(v), len(v))).tocsr(); A.data[:] = 1; d = np.maximum(np.asarray(A.sum(1)).ravel(), 1)[:, None]
    for _ in range(n):                                            # out and back (Taubin), so that the shape keeps its size
        v = v * (1 - k) + (A @ v) / d * k; v = v * (1 + k * 1.04) - (A @ v) / d * k * 1.04
    return v
def _compact(v, q, *att):
    u, i = np.unique(q, return_inverse=True); return v[u], i.reshape(q.shape), [a[u] for a in att]

def armness(h):
    """Share of each point that moves with an arm."""
    return h.W[:, [i for n, i in h.ix.items() if n.startswith(("upperarm", "lowerarm", "wrist", "finger", "metacarpal"))]].sum(1)
def arm_frac(h, r, m):
    """0 at the shoulder, 1 at the elbow, 2 at the wrist, for rest points r that belong to an arm (m, from armness); -9 elsewhere."""
    out = np.full(len(r), -9.)
    for d in "LR":
        S, E, W = h.head["upperarm01." + d], h.head["lowerarm01." + d], h.head["wrist." + d]; sgn = 1 if d == "L" else -1
        a = (r - S) @ unit(E - S) / np.linalg.norm(E - S); b = 1 + (r - E) @ unit(W - E) / np.linalg.norm(W - E); t = np.where(a < 1, a, np.maximum(b, 1))
        out = np.where((np.ravel(m) > .45) & (r[:, 0] * sgn > 0), t, out)
    return out
def nails(h, P, d, skin, lw=1.0, fill="#F6DCCB"):
    """Fingernails of one hand, as marks."""
    out = []
    f0, n0 = h.hand0[d]; V0 = P[:13380]; w = h.W[:13380]
    for i in (1, 2, 3, 4, 5):
        b = f"finger{i}-3." + d; R = h.R[b]; a = R @ unit(h.tail[b] - h.head[b]); up = -(R @ n0)
        if i == 1: up = R @ unit(np.cross(unit(h.tail[b] - h.head[b]), np.cross(f0, n0))) ; up = R @ unit(np.cross(unit(h.tail[b] - h.head[b]), unit(h.head["finger5-1." + d] - h.head["finger2-1." + d]))) * (1 if d == "L" else -1)
        up = unit(up - a * (a @ up)); s = np.cross(a, up); c = h.P[b]; q = V0[w[:, h.ix[b]] > .5] - c; L = (q @ a).max(); half = np.abs(q @ s - np.median(q @ s)).max(); m0 = np.median(q @ s); ring = []
        for t in np.linspace(0, 2 * np.pi, 17):
            x, y = L * .66 + L * .27 * np.sin(t), m0 + half * .68 * np.cos(t); near = np.argsort((q @ a - x) ** 2 + (q @ s - y) ** 2 + np.where(q @ up > 0, 0, 99))[:3]
            ring.append(c + a * x + s * y + up * ((q[near] @ up).mean() + .04))
        out.append((np.array(ring), fill, REG[skin][1], lw, .35))
    return out
def is_hand(h): return h.W[:, [i for n, i in h.ix.items() if n.startswith(("wrist", "finger", "metacarpal"))]].sum(1)

def cloth(h, P, obj, reg, lo, hi=None, sleeve=1.0, off=1.2, keep=None, sm=10, crease=1.2, arms=True, vneck=0, skirt=False, legs=None):
    """A garment from the loose layer around the body: lo and hi are rest heights as a share of standing height, sleeve ends
    at arm_frac, legs = lowest leg height for trousers."""
    g = "helper-tights"; q = h.q[g]; H = h.rest[:13380, 1].max(); Vp = P
    v, qq, (r, am) = _compact(Vp, q, h.rest, np.repeat(armness(h)[:, None], 3, 1)); v = _smooth(v, qq, sm); v, q2 = subdivide(v, qq); r, _ = subdivide(r, qq); am, _ = subdivide(am, qq); qq = q2; t = tri(qq); n = normals(v, t); v = v + n * off; n = normals(v, t)
    af = arm_frac(h, r, am[:, 0]); y = r[:, 1] / H
    if arms: d = np.where(af > .02, sleeve - af, (y - lo) * H / 40)
    else: d = np.where(af > -.3, -1., (y - lo) * H / 40)
    v, t, (n, r, am) = clip(v, t, d, n, r, am)
    if hi is not None:
        y = r[:, 1] / H; lim = hi - (vneck * np.clip(1 - np.abs(r[:, 0]) / (.045 * H), 0, 1) * (r[:, 2] > 0) if vneck else 0); d = (lim - y) * H
        d = np.where(arm_frac(h, r, am[:, 0]) > .02, 1., d); v, t, (n, r) = clip(v, t, d, n, r)
    return Part(v, t, reg, obj, n / np.linalg.norm(n, axis=1, keepdims=True), crease)

def skirt(h, P, obj, reg, length=.30, off=1.5, top=.60):
    """The loose lower part of a gown or nightshirt."""
    v, qq, (r,) = _compact(P, h.q["helper-skirt"], h.rest); v = _smooth(v, qq, 4); t = tri(qq); n = normals(v, t); v = v + n * off; H = h.rest[:13380, 1].max()
    v, t, (n,) = clip(v, t, r[:, 1] / H - length, n); return Part(v, t, reg, obj, n, 1.5)

def hair(h, P, reg, style="short", obj="hair"):
    """A cap that follows the skull. style: short, bun, long, grey fringe."""
    r = h.rest; top = r[:13380, 1].max(); q = h.q["body"]; hd = h.head["head"]; k = h.k
    sel = r[q].mean(1)[:, 1] > top - 24 * k; q = q[sel]; v, qq, (rr,) = _compact(P, q, r); v0, q0 = subdivide(v, qq); rr, _ = subdivide(rr, qq); n = normals(v0, tri(q0)); t = tri(q0)
    y = (top - rr[:, 1]) / k; z = (rr[:, 2] - r[:13380][r[:13380, 1] > top - 14 * k][:, 2].min()) / k; x = np.abs(rr[:, 0]) / k      # cm: down from the crown, forward from the back of the head, sideways
    front = 4.2 + .10 * x * x if style != "bald" else 2
    nape = {"short": 16.2, "bun": 15.8, "long": 19}.get(style, 16.2)
    line = np.interp(z, [0, 6.0, 7.6, 9.0, 11.2, 12.6, 14.0, 16.0, 22], [nape, nape - .4, 11.2, 9.6, 10.6, 8.2, 5.6, 4.4, 4.0]) + (.3 if style != "bald" else -3)
    if style == "clear": line = np.interp(z, [0, 4.0, 5.6, 7.4, 11.4, 12.8, 14.0, 16.0, 22], [nape, nape - .4, 11.5, 7.6, 7.4, 7.6, 5.6, 4.4, 4.0])      # cut above the ear
    d = np.clip(line - y, -3, 9)
    thick = {"short": 1.0, "bun": .8, "long": 1.6}.get(style, 1.0) * k * np.clip(d / 2.2, .25, 1)[:, None]; v1 = v0 + n * thick; v1, t1, (n1,) = clip(v1, t, d, n)
    ps = [Part(v1, t1, reg, obj, n1, 1.0, True)]
    if style == "bun": ps.append(sphere(P_at(h, hd) + h.R["head"] @ V(0, 13.5 * k, -9.0 * k), 3.8 * k, reg, obj))
    return ps
def P_at(h, p, bone="head"): return h.P[bone] + h.R[bone] @ (np.asarray(p, float) - h.head[bone])

def sphere(c, r, reg, obj, n=14, squash=(1, 1, 1)):
    a = np.linspace(0, np.pi, n + 1); b = np.linspace(0, 2 * np.pi, 2 * n + 1)[:-1]; v = np.array([[np.sin(i) * np.cos(j), np.cos(i), np.sin(i) * np.sin(j)] for i in a for j in b]); m = 2 * n
    t = [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m] for i in range(n) for j in range(m)] + [[i * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(n) for j in range(m)]
    R = np.asarray(squash, float) * r; nn = v / R; return Part(v * R + c, t, reg, obj, nn / np.linalg.norm(nn, axis=1, keepdims=True))

def face(h, P, skin, mood="calm", scale=1.0, closed=False, lw=2.0, look=(0, 0)):
    """Brows, eyes and mouth as short lines on the face. Returns marks for draw()."""
    r = h.rest; k = h.k; H = h.R["head"]; out = []; edge = REG[skin][1]; fwd = unit(H @ V(0, 0, 1)); body = r[:13380]
    top = body[:, 1].max(); fz = body[(body[:, 1] > top - 24 * k)]; kp = P[:13380][(body[:, 1] > top - 24 * k)]
    def on0(x, y):
        """the skin point at rest x (person's left +), y, seen from the front"""
        d = (fz[:, 0] - x) ** 2 + (fz[:, 1] - y) ** 2 + (fz[:, 2] < h.head["head"][2]) * 99; i = np.argsort(d)[:4]; w = 1 / (d[i] + .01); p = (fz[i] * w[:, None]).sum(0) / w.sum()
        return h.P["head"] + H @ (V(x, y, p[2] + .25 * k) - h.head["head"])
    eL = r[h.q["helper-l-eye"]].reshape(-1, 3).mean(0); eR = r[h.q["helper-r-eye"]].reshape(-1, 3).mean(0); mw = r[h.q["helper-upper-teeth"]].reshape(-1, 3); my = h.head["oris05"][1]; ey = eL[1]
    def both(e, pts):
        """points on a smooth surface laid over the eye socket"""
        if e[0] not in fit:
            d = fz[(np.abs(fz[:, 0] - e[0]) < 2.6 * k) & (fz[:, 1] - e[1] < 4.2 * k) & (fz[:, 1] - e[1] > -2.4 * k) & (fz[:, 2] > e[2] - 2.5 * k)]; x, y = (d[:, 0] - e[0]) / k, (d[:, 1] - e[1]) / k
            fit[e[0]] = np.linalg.lstsq(np.stack([x * 0 + 1, x, y, x * x, y * y], 1), d[:, 2], rcond=None)[0]
        x, y = np.array(pts, float).T; z = np.stack([x * 0 + 1, x, y, x * x, y * y], 1) @ fit[e[0]] + .1 * k
        return h.P["head"] + (np.stack([e[0] + x * k, e[1] + y * k, z], 1) - h.head["head"]) @ H.T
    fit = {}
    for e in (eL, eR):
        s = np.sign(e[0]); c = both(e, [(0, 0)])[0]; n = unit(fwd + .45 * s * (H @ V(1, 0, 0))); X = np.linspace(-1.75, 1.75, 9)
        out.append(("erase", c, 2.4 * k))
        out.append(("mark", both(e, [(x, 2.75 + .45 * np.cos(x * .8) + s * x * (-.12 if mood not in ("worried", "pain") else -.32)) for x in X]), "none", edge, lw * 1.3, n, c))
        if closed: out.append(("mark", both(e, [(x, -.45 + .22 * x * x) for x in np.linspace(-1.5, 1.5, 9)]), "none", edge, lw, n, c)); continue
        a = np.linspace(0, 2 * np.pi, 21); out.append(("mark", both(e, [(1.55 * np.cos(t), .05 + .78 * np.sin(t)) for t in a]), "#FFFFFF", "none", 0, n, c))
        out.append(("mark", both(e, [(.70 * np.cos(t) + look[0], .05 + look[1] + .74 * np.sin(t)) for t in a]), "#20180F", "none", 0, n, c))
        out.append(("mark", both(e, [(x, .92 - .34 * x * x) for x in np.linspace(-1.6, 1.6, 9)]), "none", edge, lw, n, c))
    ny = eL[1] - 4.3 * k; c = on0(0, ny); out.append(("mark", np.array([c + H @ V(x * k, (.35 * x * x - .2) * k, 0) for x in np.linspace(-1.0, 1.0, 7)]), "none", edge, lw * .8, fwd, c))
    mid = (h.head["oris05"][1] + h.head["oris01"][1]) / 2; w = 2.5 * k; b = {"calm": .10, "smile": .32, "worried": -.2, "pain": -.25}.get(mood, .1)
    d = fz[(np.abs(fz[:, 0]) < 3.2 * k) & (np.abs(fz[:, 1] - mid) < 1.8 * k) & (fz[:, 2] > h.head["oris05"][2] - 1.5 * k)]; x_, y_ = d[:, 0] / k, (d[:, 1] - mid) / k
    cf = np.linalg.lstsq(np.stack([x_ * 0 + 1, x_ * x_, y_, y_ * y_], 1), d[:, 2], rcond=None)[0]
    def on(x, y): a, b_ = x / k, (y - mid) / k; return h.P["head"] + H @ (V(x, y, cf @ [1, a * a, b_, b_ * b_] + .15 * k) - h.head["head"])
    c = on(0, mid)
    if mood == "open": a = np.linspace(0, 2 * np.pi, 21); out.append(("mark", np.array([on(1.5 * k * np.cos(t), mid + 1.2 * k * np.sin(t)) for t in a]), "#5A1F1A", edge, lw * .8, fwd, c))
    elif mood in ("droop", "droopsmile"):                          # the person's left side of the mouth is weak
        X = np.linspace(-w, w, 17) * (1.12 if mood == "droopsmile" else 1); f = lambda x: (-.95 * np.clip(x / w, 0, 2) ** 1.4 if x > 0 else (.95 if mood == "droopsmile" else .12) * np.clip(-x / w, 0, 2) ** 1.6) * k
        up = np.array([on(x, mid + f(x)) for x in X])
        if mood == "droopsmile": lo = np.array([on(x, mid + f(x) - 1.15 * k * np.clip(1 - (abs(x + .25 * w) / (w * .95)) ** 2, 0, 1)) for x in X[::-1]]); out.append(("mark", np.concatenate([up, lo]), "#FFFFFF", "#7A2E26", lw, fwd, c))
        out.append(("mark", up, "none", "#7A2E26", lw * 1.2, fwd, c)); g = 1.25 if mood == "droopsmile" else 1.0
        out.append(("mark", np.array([on0(-(2.0 + (1.5 * t_ + .75 * np.sin(np.pi * t_)) * g) * k, eL[1] - (3.9 + 2.3 * t_) * k) for t_ in np.linspace(0, 1, 9)]), "none", edge, lw * .6, fwd, c))
    else: out.append(("mark", np.array([on(x, mid + b * ((x / w) ** 2 * 1.6 - .6) * k) for x in np.linspace(-w, w, 13)]), "none", "#7A2E26", lw * 1.15, fwd, c))
    return out

def skinparts(h, P, skin, obj, gloves=False, sub=True, crease=.8, hide=None):
    """The bare body (what clothes cover stays hidden behind them)."""
    q = h.q["body"]; v, qq, (r, hd, am) = _compact(P, q, h.rest, is_hand(h)[:, None], armness(h))
    if hide is not None: qq = qq[~hide(r, am)[qq].all(1)]
    if sub: v, q2 = subdivide(v, qq); hd = subdivide(np.repeat(hd, 3, 1), qq)[0][:, :1]; qq = q2
    t = tri(qq); n = normals(v, t); 
    if gloves:
        cut = hd[:, 0] - .5; a = clip(v, t, cut, n); b = clip(v, t, -cut, n); return [Part(a[0] + a[2][0] * .12, a[1], "glove", obj, a[2][0], .3), Part(b[0], b[1], skin, obj, b[2][0], crease)]
    return [Part(v, t, skin, obj, n, crease)]
def eyes(h, P, skin):
    ps = []
    for g in ("helper-l-eye", "helper-r-eye"): q = h.q[g]; v, qq, _ = _compact(P, q); ps.append(Part(v, tri(qq), "white", "eye"))
    return ps

def arms_only(h, sides="LR", start=.55):
    def f(r, am):
        a = arm_frac(h, r, am); side = np.where(r[:, 0] > 0, "L", "R"); return (a < start) | ~np.isin(side, list(sides))
    return f

class Person:
    """A dressed person. look: skin, hair colour, hair style, outfit (client, gown, staff, plain)."""
    N = 0; hem = .30; shoes = True
    def __init__(s, shape, height, skin="skin2", hairc="hair1", style="short", outfit="client", gloves=False, mood="calm", closed=False, sleeve=.62, name=None):
        Person.N += 1; s.h = Human(shape, height); s.skin, s.hairc, s.style, s.outfit, s.gloves, s.mood, s.closed, s.sleeve = skin, hairc, style, outfit, gloves, mood, closed, sleeve; s.name = name or f"p{Person.N}"
    def parts(s, marks=True, hide=None, sub=True):
        h = s.h; P = h.skin(); s.P = P; o = s.name; H0 = h.rest[:13380, 1].max()
        if hide is None and s.outfit:
            lo = {"client": .06, "staff": .06, "child": .06, "gown": .44, "shorts": .38}.get(s.outfit, 9); hi = .80 if s.outfit != "shorts" else .58
            hide = lambda r, am: np.where(arm_frac(h, r, am) > .02, (arm_frac(h, r, am) < s.sleeve - .10) & (s.outfit != "shorts"), (r[:, 1] > lo * H0) & (r[:, 1] < hi * H0))
        ps = skinparts(h, P, s.skin, o, s.gloves, sub, hide=hide)
        if s.style: ps += hair(h, P, s.hairc, s.style, o)
        top, leg = {"client": ("shirt", "trousers"), "staff": ("scrub", "scrub2"), "gown": ("gown", None), "shorts": (None, "shirt"), "belly": ("gown", "shirt"), "bare": (None, None), "child": ("yellow", "trousers")}.get(s.outfit, (None, None))
        if leg: ps.append(cloth(h, P, o, leg, {"shorts": .36, "belly": .40}.get(s.outfit, .045), .60 if s.outfit != "belly" else .525, arms=False, off=.9))
        if top: ps.append(cloth(h, P, o, top, {"gown": .595, "belly": .675}.get(s.outfit, .47), .835, crease=1.2 if s.outfit != "gown" else 5, sleeve=s.sleeve, off=1.6, vneck=.05 if s.outfit == "staff" else .012))
        if s.outfit == "gown": ps.append(skirt(h, P, o, "gown", s.hem))
        if s.outfit in ("staff", "client", "child") and s.shoes:
            q = h.q["body"]; y = h.rest[q].mean(1)[:, 1]; H = h.rest[:13380, 1].max(); af = armness(h)[q].mean(1) - .4; v, qq, _ = _compact(P, q[(y < .055 * H) & (af < 0)]); v = _smooth(v, qq, 12); n = normals(v, tri(qq)); ps.append(Part(v + n * .9, tri(qq), "shoe", o, n, 1.5))
        return ps
    def marks(s, lw=2.0, look=(0, 0)): return face(s.h, s.P, s.skin, s.mood, closed=s.closed, lw=lw, look=look) if s.mood else []

def drape(P, q, centre, normal, up, w, h, lift=.25, n=13, reach=1.3, round_=2.2, thick=.25):
    """A flat thing stuck on a curved body: a smooth sheet w by h fitted to the skin around a point. Returns (points grid, normals) as a Part maker."""
    N = unit(normal); U = unit(np.asarray(up, float) - N * (N @ np.asarray(up, float))); S = np.cross(U, N); v = P[np.unique(q)]; d = v - centre
    a, b, c = d @ S, d @ U, d @ N; m = (np.abs(a) < w * .5 * reach) & (np.abs(b) < h * .5 * reach) & (c > -max(w, h) * .45); a, b, c = a[m], b[m], c[m]
    B = lambda a, b: np.stack([a * 0 + 1, a, b, a * a, a * b, b * b], 1); k = np.linalg.lstsq(B(a, b), c, rcond=None)[0]
    def at(x, y, up_=0.): x, y = np.atleast_1d(x).astype(float), np.atleast_1d(y).astype(float); return centre + np.outer(x, S) + np.outer(y, U) + np.outer(B(x, y) @ k + lift + up_, N)
    return at
def patch(at, w, h, reg, obj, r=1.0, up_=0., n=30):
    """A rounded sheet on a drape()."""
    t = np.linspace(0, 2 * np.pi, 4 * n + 1)[:-1]; sx, sy = w / 2 - r, h / 2 - r; ex = np.sign(np.cos(t)) * sx + r * np.cos(t); ey = np.sign(np.sin(t)) * sy + r * np.sin(t); R = [at(0, 0, up_)]; m = len(t); T = []
    for j, f in enumerate(np.linspace(.1, 1, 10)): R.append(at(ex * f, ey * f, up_))
    T += [(0, 1 + i, 1 + (i + 1) % m) for i in range(m)]
    for j in range(9):
        a0, b0 = 1 + j * m, 1 + (j + 1) * m
        for i in range(m): T += [(a0 + i, b0 + i, b0 + (i + 1) % m), (a0 + i, b0 + (i + 1) % m, a0 + (i + 1) % m)]
    return Part(np.concatenate(R), T, reg, obj, None, .5, False)

def girth(P, sel, axis0, axis1, n=48, m=40, side=None):
    """The outside of a limb or trunk between two points, as a function r(u, angle) -> point and outward direction. angle 0 points along side."""
    a0, a1 = np.asarray(axis0, float), np.asarray(axis1, float); A = unit(a1 - a0); L = np.linalg.norm(a1 - a0); S = unit(np.asarray(side, float) - A * (A @ np.asarray(side, float))); T = np.cross(A, S); d = P[sel] - a0; u = d @ A / L; x, y = d @ S, d @ T; ang = np.arctan2(y, x); rr = np.hypot(x, y); Rg = np.zeros((m, n))
    for i, uu in enumerate(np.linspace(0, 1, m)):
        k = np.abs(u - uu) < 1.8 / m + .02
        for j, aa in enumerate(np.linspace(-np.pi, np.pi, n, endpoint=False)):
            q = k & (np.abs((ang - aa + np.pi) % (2 * np.pi) - np.pi) < .22); Rg[i, j] = rr[q].max() if q.any() else 0
        z = Rg[i] == 0
        if z.any() and not z.all(): Rg[i, z] = np.interp(np.flatnonzero(z), np.flatnonzero(~z), Rg[i, ~z], period=n)
    from scipy.ndimage import gaussian_filter; Rg = gaussian_filter(Rg, (1.2, 1.2), mode=("nearest", "wrap"))
    def f(uu, aa, gap=0., k=1.):
        i = np.clip(uu, 0, 1) * (m - 1); j = ((aa + np.pi) / (2 * np.pi) * n) % n; i0 = int(min(i, m - 2)); j0 = int(j) % n; fi, fj = i - i0, j - int(j); r = (Rg[i0, j0] * (1 - fj) + Rg[i0, (j0 + 1) % n] * fj) * (1 - fi) + (Rg[i0 + 1, j0] * (1 - fj) + Rg[i0 + 1, (j0 + 1) % n] * fj) * fi
        o = S * np.cos(aa) + T * np.sin(aa); return a0 + A * L * uu + o * (r * k + gap)
    return f
