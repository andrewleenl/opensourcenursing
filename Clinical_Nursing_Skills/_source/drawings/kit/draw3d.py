"""Turns posed people and simple solids into a flat SVG picture: filled shapes, two line weights, one soft shadow.

A scene is a list of Part(verts, tris, region ids). Scene.draw(cam) finds what is in front at every point (a depth buffer),
then traces each region and each edge. Where two different things meet the line is heavy; folds and fingers get a light line."""
import numpy as np, numba as nb
from scipy import ndimage as ndi
from skimage import measure

REG = {}                                     # name -> (fill, edge colour)
def colour(name, fill, edge): REG[name] = (fill, edge); return name
for n, f, e in (("skin1", "#F3D3B5", "#8A5A3C"), ("skin2", "#DDA983", "#7A4A2C"), ("skin3", "#B57B52", "#5C3620"), ("skin4", "#7E5138", "#3A2116"),
                ("gown", "#A9C3E6", "#31507F"), ("shirt", "#7F9CC4", "#2C4872"), ("trousers", "#56698A", "#24344F"), ("scrub", "#4E9D79", "#1B4B38"), ("scrub2", "#3C8465", "#1B4B38"),
                ("yellow", "#E3B84E", "#7A5A10"), ("hair1", "#3A2A20", "#1C130D"), ("hair2", "#8F8F8F", "#4A4A4A"), ("hair3", "#6B4327", "#38220F"), ("hair4", "#1F1A18", "#0C0908"),
                ("glove", "#8DB7DE", "#2B5685"), ("shoe", "#3A3F47", "#16191D"), ("white", "#FFFFFF", "#1E3A5F"), ("sheet", "#F6F3EC", "#8C8371"), ("mattress", "#D3DCE8", "#1E3A5F"),
                ("steel", "#C3CBD3", "#3F4A55"), ("dark", "#4A5260", "#1B2027"), ("navy", "#1E3A5F", "#10223A"), ("pillow", "#FFFFFF", "#6F7F93"), ("blue", "#4FA3D1", "#125A80"),
                ("orange", "#F0A63C", "#8A520B"), ("red", "#B3261E", "#6E130E"), ("sling", "#8FC1DE", "#1B567B"), ("tan", "#EAD9A8", "#7A6020"), ("green", "#2F6B4F", "#173A2A"), ("gel", "#BFE4F5", "#3A7FA6"), ("patch", "#F3E3BE", "#8A6A22"), ("ecru", "#EFE6D2", "#8C7A55"), ("stock", "#FDFDFD", "#4A5668"), ("stockin", "#D9DEE6", "#4A5668"), ("ltgreen", "#BFE0CE", "#2F6B4F"), ("ltred", "#E9A7A1", "#8C1D17"), ("blood", "#A3171C", "#5E0D10"), ("clear", "#DCEBF5", "#3A6C93"), ("basin", "#C9D3DE", "#34495E"), ("teeth", "#FFFFFF", "#8A5A3C"), ("lip", "#B8604F", "#7A3A2C")): colour(n, f, e)

class Part:
    """v: points, t: triangles, reg: one region name or a list per triangle, obj: name of the thing (edges inside one thing are light)."""
    def __init__(s, v, t, reg, obj, n=None, crease=.8, shade=True):
        s.v, s.t, s.obj, s.crease, s.shade = np.asarray(v, float), np.asarray(t, int), obj, crease, shade
        s.reg = np.array([reg] * len(s.t) if isinstance(reg, str) else reg); s.n = normals(s.v, s.t) if n is None else n
def normals(v, t):
    f = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]); n = np.zeros_like(v)
    for i in range(3): np.add.at(n, t[:, i], f)
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
def tri(q): q = np.asarray(q); t = np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]); return t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]

def clip(v, t, d, *att):
    """Cuts triangles along d = 0. Returns (v, t, att), keeping only d >= 0, with a clean edge."""
    v = list(map(tuple, v)); att = [list(map(tuple, a)) for a in att]; new = {}; out = []
    ins = d >= 0; c = ins[t].sum(1); keep = t[c == 3].tolist()
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k not in new:
            f = d[a] / (d[a] - d[b]); new[k] = len(v)
            for L in [v] + att: L.append(tuple(np.array(L[a]) * (1 - f) + np.array(L[b]) * f))
        return new[k]
    for T in t[(c == 1) | (c == 2)]:
        T = list(T)
        while not (ins[T[0]] and (not ins[T[2]])): T = T[1:] + T[:1]
        a, b, e = T
        if ins[b]: p, q = mid(b, e), mid(a, e); out += [[a, b, p], [a, p, q]]
        else: out += [[a, mid(a, b), mid(a, e)]]
    return np.array(v), np.array(keep + out, int).reshape(-1, 3), [np.array(a) for a in att]

def subdivide(v, q, lim=None):
    """One Catmull-Clark step on quads (for hands and faces seen close up)."""
    F = v[q].mean(1); e = np.sort(np.stack([q, np.roll(q, -1, 1)], 2).reshape(-1, 2), 1); E, inv, cnt = np.unique(e, axis=0, return_inverse=True, return_counts=True); inv = inv.reshape(-1)
    fs = np.zeros((len(E), 3)); np.add.at(fs, inv, np.repeat(F, 4, 0)); m = v[E].mean(1); ep = np.where(cnt[:, None] == 2, (v[E].sum(1) + fs) / 4, m)
    n = np.bincount(q.ravel(), minlength=len(v)); Q = np.zeros_like(v); np.add.at(Q, q.ravel(), np.repeat(F, 4, 0)); R = np.zeros_like(v); ne = np.bincount(E.ravel(), minlength=len(v))
    for i in (0, 1): np.add.at(R, E[:, i], m)
    nz = np.maximum(n, 1)[:, None]; vp = (Q / nz + 2 * R / np.maximum(ne, 1)[:, None] + (nz - 3) * v) / nz
    b = np.zeros(len(v), bool); b[E[cnt != 2].ravel()] = True; vp[b | (n == 0)] = v[b | (n == 0)]
    nv, nf = len(v), len(q); fi = nv + np.arange(nf); ei = (nv + nf + inv).reshape(-1, 4)
    nq = np.concatenate([np.stack([q[:, i], ei[:, i], fi, ei[:, i - 1]], 1) for i in range(4)]); return np.concatenate([vp, F, ep]), nq

@nb.njit(cache=True)
def raster(p, t, n, gid, W, H, Z, G, Nx, Ny, Nz, T):
    for k in range(len(t)):
        a, b, c = t[k]; x0, y0, z0 = p[a]; x1, y1, z1 = p[b]; x2, y2, z2 = p[c]; A = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(A) < 1e-12: continue
        for y in range(max(0, int(np.floor(min(y0, y1, y2)))), min(H - 1, int(np.ceil(max(y0, y1, y2)))) + 1):
            for x in range(max(0, int(np.floor(min(x0, x1, x2)))), min(W - 1, int(np.ceil(max(x0, x1, x2)))) + 1):
                w1 = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) / A; w2 = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) / A; w0 = 1 - w1 - w2
                if w0 < -1e-6 or w1 < -1e-6 or w2 < -1e-6: continue
                z = w0 * z0 + w1 * z1 + w2 * z2
                if z < Z[y, x]:
                    Z[y, x] = z; G[y, x] = gid[k]; T[y, x] = k
                    Nx[y, x] = w0 * n[a, 0] + w1 * n[b, 0] + w2 * n[c, 0]; Ny[y, x] = w0 * n[a, 1] + w1 * n[b, 1] + w2 * n[c, 1]; Nz[y, x] = w0 * n[a, 2] + w1 * n[b, 2] + w2 * n[c, 2]

class Cam:
    """look: direction of view; up; scale: SVG units per cm; box: (x, y, w, h) of the picture in SVG units; centre: the point that
    lands in the middle of the box."""
    def __init__(s, look, centre, scale, size, up=(0, 1, 0), ss=3.5):
        f = np.asarray(look, float); f /= np.linalg.norm(f); u = np.asarray(up, float); r = np.cross(f, u); r /= np.linalg.norm(r); s.M = np.stack([r, -np.cross(r, f), f])
        s.c, s.k, s.size, s.ss = np.asarray(centre, float), scale, size, ss
    def __call__(s, p):
        q = (np.atleast_2d(p) - s.c) @ s.M.T; q[:, :2] = q[:, :2] * s.k + np.array(s.size) / 2; return q
    def xy(s, p): q = s(p)[0]; return round(float(q[0]), 1), round(float(q[1]), 1)

def simplify(P, tol):
    """Ramer-Douglas-Peucker on a closed or open line."""
    return measure.approximate_polygon(P, tol)
def field_path(F, ss, level=.5, tol=.22, minlen=7, pad=2, off=(0, 0)):
    F = np.pad(F, pad); d = []
    for c in measure.find_contours(F, level):
        if len(c) < minlen * ss: continue
        c = (c[:, ::-1] - pad + [off[1], off[0]]) / ss; closed = np.allclose(c[0], c[-1]); s = simplify(c, tol)
        if len(s) < 4: continue
        s = s[:-1] if closed else s; n = len(s); g = lambda i: s[i % n]
        # corners stay sharp; other points become a smooth curve through the points
        z = np.round(s[0], 1); o = [f"M{z[0]:g},{z[1]:g}c"]
        for i in range(n if closed else n - 1):
            a, b, e, h = g(i - 1), g(i), g(i + 1), g(i + 2); L = np.linalg.norm(e - b) + 1e-9
            def tang(p, q, r):
                u, w = q - p, r - q; lu, lw = np.linalg.norm(u) + 1e-9, np.linalg.norm(w) + 1e-9
                if u @ w / lu / lw < .3: return None
                t = u / lu * lw + w / lw * lu; return t / (np.linalg.norm(t) + 1e-9)
            t1, t2 = tang(a, b, e), tang(b, e, h); h1 = min(L, 1.5 * np.linalg.norm(b - a) + .5) / 3; h2 = min(L, 1.5 * np.linalg.norm(h - e) + .5) / 3; c1 = b + (t1 * h1 if t1 is not None else (e - b) / 3); c2 = e - (t2 * h2 if t2 is not None else (e - b) / 3)
            w = [np.round(p - z, 1) + 0. for p in (c1, c2, e)]; z = np.round(z + w[2], 1); o.append(" ".join(f"{p[0]:g},{p[1]:g}" for p in w) + " ")
        d.append("".join(o).strip() + ("Z" if closed else ""))
    return "".join(d)

def draw(parts, cam, heavy=3.0, light=1.6, light_dir=(-.45, .75, .55), shade=.13, marks=(), smooth=1.0, seam=True, soft=2.4, valley=0):
    """Returns the SVG of the scene. marks: (points, colour, width) lines that lie on a surface; hidden pieces are left out."""
    ss = cam.ss; W, H = int(cam.size[0] * ss), int(cam.size[1] * ss)
    Z = np.full((H, W), 1e9); G = np.full((H, W), -1, np.int32); T = np.zeros((H, W), np.int32); N = [np.zeros((H, W)) for _ in range(3)]
    names, objs = [], []
    for i, p in enumerate(parts):
        q = cam(p.v); q[:, :2] *= ss; q[:, 2] *= 1.0; ids = []
        for r in p.reg:
            k = (i, r)
            if k not in names: names.append(k)
            ids.append(names.index(k))
        raster(q, p.t, p.n @ cam.M.T, np.array(ids, np.int32), W, H, Z, G, *N, T)
    onames = []
    for p in parts:
        if p.obj not in onames: onames.append(p.obj)
    Ob = np.array([onames.index(parts[i].obj) for i, _ in names] + [-1])[G]; cr = np.array([parts[i].crease for i, _ in names] + [1e9])[G]
    # edges: compare every point with its right and lower neighbour; the one in front owns the line
    step = 1 / (cam.k * ss); own_h = np.zeros((H, W), bool); own_l = np.zeros((H, W), bool); L2 = np.asarray(light_dir, float); L2 /= np.linalg.norm(L2)
    nz = np.maximum(np.abs(N[2]), .12)
    for ax in (0, 1):
        a = [slice(None)] * 2; b = [slice(None)] * 2; a[ax] = slice(None, -1); b[ax] = slice(1, None); a, b = tuple(a), tuple(b)
        dz = Z[b] - Z[a]; front_a = dz > 0; diffo = Ob[a] != Ob[b]; reg = (G[a] != G[b]) & ~diffo
        exp = step * (np.abs(N[1 - ax][a]) / nz[a] + np.abs(N[1 - ax][b]) / nz[b]) * 1.2
        jump = ~diffo & (np.abs(dz) > np.minimum(cr[a], cr[b]) + exp) & (G[a] >= 0)
        for M, E in ((own_h, diffo), (own_l, (jump | (reg if seam else False)))): M[a] |= E & front_a; M[b] |= E & ~front_a
    own_l &= ~ndi.binary_dilation(own_h, iterations=int(ss))
    for mk in marks:
        if isinstance(mk[0], str) and mk[0] == "erase":
            q = cam(mk[1])[0]; r = mk[2] * cam.k * ss; yy, xx = np.ogrid[:H, :W]; own_l &= ~(((xx - q[0] * ss) ** 2 + ((yy - q[1] * ss) * 1.3) ** 2) < r * r)
    out = []; sm = .55 * ss * smooth
    blur = lambda m, g=sm: ndi.gaussian_filter(m.astype(np.float32), g)
    off = [0, 0]
    def box(m, g=int(6 * ss)):
        ys, xs = np.flatnonzero(m.any(1)), np.flatnonzero(m.any(0)); off[0], off[1] = max(0, ys[0] - g), max(0, xs[0] - g); return m[off[0]:ys[-1] + g, off[1]:xs[-1] + g]
    col = {}
    for k, (i, r) in enumerate(names): col.setdefault(r, []).append(k)
    for r, ks in col.items():
        m = np.isin(G, ks)
        if m.sum() < 12 * ss * ss: continue
        out.append(f'<path fill="{REG[r][0]}" fill-rule="evenodd" d="{field_path(blur(ndi.binary_dilation(box(m), iterations=2)), ss, off=off)}"/>')
    if shade:
        cov = G >= 0; lam = sum(n * c for n, c in zip(N, (L2[0], -L2[1], -L2[2]))); ok = np.isin(G, [k for k, (i, r) in enumerate(names) if parts[i].shade])
        g = soft * ss; sh = (lam < .02) & ok; d = field_path(blur(sh, g) * cov, ss, .5, .4, 14)
        if d: out.append(f'<path fill="#000000" fill-opacity="{shade}" fill-rule="evenodd" d="{d}"/>')
    if valley:                                                    # hollows (the folds of an ear) as a darker tone; valley: how sharp, per cm
        nx, ny = (ndi.gaussian_filter(N[i], 1.2 * ss) for i in (0, 1)); dv = (np.gradient(nx, axis=1) + np.gradient(ny, axis=0)) * cam.k * ss; vm = (dv < -valley) & np.isin(G, [k for k, (i, r) in enumerate(names) if r.startswith("skin")]) & ~ndi.binary_dilation(own_h, iterations=int(3 * ss)); d = field_path(blur(vm, .8 * ss), ss, .5, .3, 10)
        if d: out.append(f'<path fill="#000000" fill-opacity="{shade * 2.6:.2f}" fill-rule="evenodd" d="{d}"/>')
    for mk in marks:                                              # whole marks on a face: drawn when the face turns this way and nothing is in front
        if not isinstance(mk[0], str) or mk[0] != "mark": continue
        _, pts, f, st, sw, n, c = mk; cq = cam(c)[0]; x, y = int(cq[0] * ss), int(cq[1] * ss)
        if not (0 <= x < W and 0 <= y < H) or -(cam.M[2] @ n) < .12 or cq[2] > Z[y, x] + 2.2: continue
        q = cam(pts)[:, :2]; out.append(f'<path fill="{f}" stroke="{st}" stroke-width="{sw:.2g}" stroke-linecap="round" stroke-linejoin="round" d="M' + " ".join(f"{a:.1f},{b:.1f}" for a, b in q) + ('Z' if f != "none" else "") + '"/>')
    for mk in [m for m in marks if not isinstance(m[0], str)]:    # eyes, mouth, nails, seams: drawn only where they can be seen
        nail = len(mk) == 5; pts, c, w = mk[:3]; tol = mk[4] if nail else (mk[3] if len(mk) == 4 else 1.4)
        q = cam(pts); xi = np.clip((q[:, 0] * ss).astype(int), 0, W - 1); yi = np.clip((q[:, 1] * ss).astype(int), 0, H - 1)
        vis = (q[:, 2] < Z[yi, xi] + tol) & (q[:, 0] > 0) & (q[:, 1] > 0) & (q[:, 0] < cam.size[0]) & (q[:, 1] < cam.size[1])
        solid = nail or w == 0; runs = []; run = []
        if solid: runs = [q[:, :2]] if vis.mean() > .8 else []
        else:
            for P, ok in list(zip(q[:, :2], vis)) + [(None, False)]:
                if ok: run.append(P); continue
                if len(run) > 1: runs.append(run)
                run = []
        for run in runs:
            pth = "M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in run) + ("Z" if solid else "")
            f, st, sw = (c, w, mk[3]) if nail else (c, "none", 0) if solid else ("none", c, w)
            out.append(f'<path fill="{f}" stroke="{st}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" d="{pth}"/>')
    for own, w in ((own_l, light), (own_h, heavy)):
        for r, ks in col.items():
            m = own & np.isin(G, ks)
            if not m.any(): continue
            lab, n = ndi.label(m, np.ones((3, 3)));
            if n: sz = np.bincount(lab.ravel()); m &= sz[lab] > (4 if own is own_h else 11) * ss
            if not m.any(): continue
            D = ndi.distance_transform_edt(~box(m)); d = field_path(np.clip(.5 + (w * ss / 2 - ndi.gaussian_filter(D.astype(np.float32), 1.0 * ss)) / (4 * ss), 0, 1), ss, .5, .16, 5, off=off)
            if d: out.append(f'<path fill="{REG[r][1]}" fill-rule="evenodd" d="{d}"/>')
    s = "".join(out); return s
