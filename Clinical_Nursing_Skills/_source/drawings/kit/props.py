"""Furniture, linen and equipment as simple solids, in centimetres. Each returns a Part or a list of Parts."""
import numpy as np
from human import V, unit, rot
from draw3d import *
I3 = np.eye(3)
def box(c, size, reg, obj, R=I3, r=0):
    """A box centred on c. r rounds the edges."""
    s = np.asarray(size, float) / 2
    if r:
        n = 6; a = np.linspace(-1, 1, 2 * n); P = []; Q = []
        for ax in range(3):
            for sg in (-1, 1):
                i0 = len(P); u, w = [(1, 2), (2, 0), (0, 1)][ax]
                def ramp(k): L = s[k]; e = np.linspace(0, np.pi / 4, n); return np.r_[-(L - r) - r * np.tan(e[::-1]), (L - r) + r * np.tan(e)]
                gu, gw = ramp(u), ramp(w); m = len(gu)
                for x in gu:
                    for y in gw:
                        p = np.zeros(3); p[ax] = sg * s[ax]; p[u] = x; p[w] = y; core = np.clip(p, -(s - r), s - r); d = p - core; P.append(core + unit(d) * r)
                for i in range(m - 1):
                    for j in range(m - 1): k = i0 + i * m + j; q = [k, k + m, k + m + 1, k + 1]; Q.append(q if sg > 0 else q[::-1])
        v = np.array(P); core = np.clip(v, -(s - r), s - r); nn = v - core; nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9
        return Part(v @ R.T + c, tri(Q), reg, obj, nn @ R.T, 1.0)
    v, q = [], []
    for ax in range(3):
        for sg in (-1, 1):
            u, w = [(1, 2), (2, 0), (0, 1)][ax]; i = len(v)
            for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)): p = np.zeros(3); p[ax] = sg * s[ax]; p[u] = x * s[u]; p[w] = y * s[w]; v.append(p)
            q.append([i, i + 1, i + 2, i + 3] if sg > 0 else [i, i + 3, i + 2, i + 1])
    return Part(np.array(v) @ R.T + c, tri(q), reg, obj)
def tube(path, r, reg, obj, n=14, caps=True, closed=False, flat=None, dome=True):
    """A round bar along points. r: a number or one for each point. flat=(direction, ratio) squashes the section."""
    P = np.asarray(path, float); m = len(P); r = np.ones(m) * r; T = np.gradient(P, axis=0) if not closed else np.roll(P, -1, 0) - np.roll(P, 1, 0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
    u = np.cross(T[0], [0, 1, 0] if abs(T[0][1]) < .9 else [1, 0, 0]); u = unit(u); v, nn = [], []
    for i in range(m):
        u = unit(u - T[i] * (u @ T[i])); w = np.cross(T[i], u)
        for a in np.linspace(0, 2 * np.pi, n + 1)[:-1]:
            d = u * np.cos(a) + w * np.sin(a); e = d * r[i]
            if flat is not None: f = unit(flat[0]); e = e - f * (e @ f) * (1 - flat[1])
            v.append(P[i] + e); nn.append(d)
    k = m if closed else m - 1; q = [[i * n + j, i * n + (j + 1) % n, ((i + 1) % m) * n + (j + 1) % n, ((i + 1) % m) * n + j] for i in range(k) for j in range(n)]; ps = Part(v, tri(q), reg, obj, np.array(nn), 1.0)
    if caps and not closed:
        t = list(map(tuple, ps.t)); v2 = list(ps.v); n2 = list(ps.n)
        for i, sg in ((0, -1), (m - 1, 1)) if not dome else ():
            k0 = len(v2); v2 += [ps.v[i * n + j] for j in range(n)]; n2 += [T[i] * sg] * n; t += [(k0, k0 + j, k0 + j + 1) for j in range(1, n - 1)]
        for i, sg in ((0, -1), (m - 1, 1)) if dome else ():
            rings = []
            for e in (np.pi / 6, np.pi / 3, np.pi / 2 - .05):
                rings.append(len(v2))
                for j in range(n): d = ps.n[i * n + j] * np.cos(e) + T[i] * sg * np.sin(e); off = (ps.v[i * n + j] - P[i]) * np.cos(e) + T[i] * sg * np.sin(e) * r[i]; v2.append(P[i] + off); n2.append(d)
            prev = i * n
            for k0 in rings:
                for j in range(n): a, b, c, d = prev + j, prev + (j + 1) % n, k0 + (j + 1) % n, k0 + j; t += [(a, b, c), (a, c, d)]
                prev = k0
            t += [(prev, prev + j, prev + j + 1) for j in range(1, n - 1)]
        ps = Part(np.array(v2), np.array(t), reg, obj, np.array(n2), 1.0)
    return ps
def bar(a, b, r, reg, obj, n=14): return tube(np.linspace(a, b, 3), r, reg, obj, n)
def curve3(pts, n=12):
    """Smooth line through points."""
    P = np.asarray(pts, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i-1:i+3]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    return np.array(o + [P[-2]])
def ribbon(path, across, width, thick, reg, obj):
    """Cloth: a path swept sideways. across: direction of the width."""
    P = np.asarray(path, float); a = unit(across); T = np.gradient(P, axis=0); N = np.cross(T, a); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; m = len(P); v = []
    for p, n in zip(P, N):
        for s, h in ((-1, 1), (1, 1), (1, -1), (-1, -1)): v.append(p + a * s * width / 2 + n * h * thick / 2)
    q = [[i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j] for i in range(m - 1) for j in range(4)] + [[0, 1, 2, 3], [m * 4 - 1, m * 4 - 2, m * 4 - 3, m * 4 - 4]]
    q = np.array(q); w = np.array(v)[q].reshape(-1, 3); return Part(w, tri(np.arange(len(w)).reshape(-1, 4)), reg, obj, None, 1.0)
def surface(f, nu, nv, reg, obj, wrap=False, crease=1.0):
    """f(u, v) for u, v from 0 to 1."""
    v = np.array([f(u, w) for u in np.linspace(0, 1, nu) for w in np.linspace(0, 1, nv)]); q = [[i * nv + j, (i + 1) * nv + j, (i + 1) * nv + j + 1, i * nv + j + 1] for i in range(nu - 1) for j in range(nv - 1)]
    return Part(v, tri(q), reg, obj, None, crease)
def pillow(c, size, obj, R=I3, reg="pillow", e=.55):
    s = np.asarray(size, float) / 2; f = lambda w, p: np.sign(w) * np.abs(w) ** p; m, n = 28, 48; v = []
    for a in np.linspace(-np.pi / 2, np.pi / 2, m):
        for b in np.linspace(0, 2 * np.pi, n, endpoint=False): v.append((s[0] * f(np.cos(a), .75) * f(np.cos(b), e), s[1] * np.sin(a), s[2] * f(np.cos(a), .75) * f(np.sin(b), e)))
    q = [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(m - 1) for j in range(n)]; p = Part(np.array(v) @ R.T + c, tri(q), reg, obj, None, 1.5); p.n = -p.n if ((p.v - c) * p.n).sum() < 0 else p.n; return p
def bed(top=60, length=205, width=92, head=-100, obj="bed", frame=True, x=0, rails=()):
    """Mattress with its top at `top`, along z from `head` (the head end) toward +z; x is the middle."""
    ps = [box((x, top - 8, head + length / 2), (width, 16, length), "mattress", obj, r=3)]
    if frame:
        ps += [box((x, top - 20, head + length / 2), (width - 6, 6, length - 4), "steel", obj + "f")]
        for sx in (-1, 1):
            for z in (head + 22, head + length - 22): ps += [bar((x + sx * (width / 2 - 8), top - 22, z), (x + sx * (width / 2 - 8), 7, z), 2, "steel", obj + "f"), wheel((x + sx * (width / 2 - 8), 6, z), 6, 3, obj + "w")]
        ps += [box((x, top + 4, head - 3), (width, 46, 4), "steel", obj + "hb", r=1.5), box((x, top - 4, head + length + 3), (width, 30, 4), "steel", obj + "fb", r=1.5)]
    return ps
def wheel(c, r, w, obj, axis=(1, 0, 0), reg="dark"):
    a = unit(axis); c = np.asarray(c, float); return disc(c - a * w / 2, c + a * w / 2, r, reg, obj)
def ring(c, R_, r, axis, reg, obj, n=40):
    a = unit(axis); u = unit(np.cross(a, [0, 1, 0] if abs(a[1]) < .9 else [1, 0, 0])); w = np.cross(a, u); return tube([np.asarray(c) + R_ * (u * np.cos(t) + w * np.sin(t)) for t in np.linspace(0, 2 * np.pi, n + 1)[:-1]], r, reg, obj, 10, closed=True)
def disc(a, b, r, reg, obj, n=40): return tube(np.linspace(a, b, 3), r, reg, obj, n, dome=False)
def roll(c, r0, r1, turns, tail, along, length, reg, obj, side=1, thick=.6, a0=0):
    """Rolled-up cloth lying along a direction: a spiral in the x-y plane with an optional flat tail (a list of x, y points)."""
    n = int(26 * turns); t = np.linspace(0, 1, n); a = np.radians(a0) - side * 2 * np.pi * turns * t[::-1]; r = r0 + (r1 - r0) * t
    P = [V(c[0] + ri * np.cos(ai), c[1] + ri * np.sin(ai), c[2]) for ri, ai in zip(r, a)] + [V(x, y, c[2]) for x, y in tail]; return ribbon(P, along, length, thick, reg, obj)
