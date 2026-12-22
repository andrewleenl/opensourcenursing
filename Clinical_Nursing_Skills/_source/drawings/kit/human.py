"""The posable person behind the book's parts kit.

The body is the MakeHuman base mesh, with its skeleton, weights and body-shape targets: CC0 1.0 (model/LICENSE.ASSETS.md).
Units are centimetres. The person faces +z, +y is up, and +x is the person's own LEFT.
A pose is set with plain words: where the hand goes, which way the fingers point, which way the palm faces."""
import gzip, json, os
import numpy as np
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model")
V = lambda *a: np.array(a if len(a) > 1 else a[0], float)
def unit(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) or 1)
def rot(axis, deg):
    a = unit(axis); t = np.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
def frame(a, b):
    """Right-handed frame with first axis a, second axis b made square to a."""
    a = unit(a); b = np.asarray(b, float); b = unit(b - a * (a @ b)); return np.stack([a, b, np.cross(a, b)], 1)
def turn(a0, b0, a1, b1): return frame(a1, b1) @ frame(a0, b0).T
def twist_angle(R, axis):
    """How far R turns about axis (swing-twist)."""
    q = np.array([1 + np.trace(R), R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
    return np.degrees(2 * np.arctan2(q[1:] @ unit(axis), q[0]))

_base = None
def base():
    global _base
    if _base: return _base
    v, g, q = [], None, {}
    with gzip.open(os.path.join(HERE, "base.obj.gz"), "rt") as f:
        for l in f:
            if l.startswith("v "): v.append([float(t) for t in l.split()[1:4]])
            elif l.startswith("g "): g = l[2:].strip()
            elif l.startswith("f "):
                i = [int(t.split("/")[0]) - 1 for t in l.split()[1:]]; q.setdefault(g, []).append(i if len(i) == 4 else i + [i[2]])
    rig = json.load(gzip.open(os.path.join(HERE, "rig.default.json.gz"), "rt")); rig = rig.get("bones", rig)
    w = json.load(gzip.open(os.path.join(HERE, "weights.default.json.gz"), "rt"))["weights"]
    order = []
    def add(b):
        if b in order: return
        if rig[b]["parent"]: add(rig[b]["parent"])
        order.append(b)
    for b in rig: add(b)
    W = np.zeros((len(v), len(order)), np.float32)
    for b, lst in w.items():
        if lst: a = np.array(lst); W[a[:, 0].astype(int), order.index(b)] = a[:, 1]
    s = W.sum(1); W[s == 0, order.index("root")] = 1; W /= W.sum(1, keepdims=True)
    _base = dict(v=np.array(v), q={k: np.array(a) for k, a in q.items()}, rig=rig, order=order, W=W)
    return _base

def target(name):
    out = []
    with gzip.open(os.path.join(HERE, name + ".target.gz"), "rt") as f:
        for l in f:
            if l[0] not in "#\n":
                p = l.split(); out.append([float(t) for t in p])
    return np.array(out)

class Human:
    """Human({"caucasian-female-old": 1}, height=162). pose() sets joints; mesh positions come from skin()."""
    def __init__(s, shape, height=168):
        b = base(); s.b = b; v = b["v"].copy()
        for n, k in shape.items(): t = target(n); v[t[:, 0].astype(int)] += k * t[:, 1:]
        body = v[:13380]; k = height / (body[:, 1].max() - body[:, 1].min()); v = (v - [0, body[:, 1].min(), 0]) * k
        s.rest, s.order, s.W, s.q, s.k = v, b["order"], b["W"], b["q"], k / 10
        s.ix = {n: i for i, n in enumerate(s.order)}
        def pt(e):
            if e["strategy"] == "CUBE": return v[np.unique(b["q"][e["cube_name"]])].mean(0)
            return v[e["vertex_indices"]].mean(0) if e["strategy"] == "MEAN" else v[e["vertex_index"]]
        s.head = {n: pt(b["rig"][n]["head"]) for n in s.order}; s.tail = {n: pt(b["rig"][n]["tail"]) for n in s.order}
        s.par = {n: b["rig"][n]["parent"] for n in s.order}
        s.G = {}; s.L = {n: np.eye(3) for n in s.order}; s.root = (np.eye(3), np.zeros(3))
        s.hand0 = {}
        for d in "LR":
            w = s.head["wrist." + d]; m = [s.head[f"finger{i}-1." + d] for i in (2, 3, 4, 5)]
            f = unit(m[1] * .5 + m[2] * .5 - w); across = unit(m[0] - m[3])             # little finger to index
            n = unit(np.cross(f, across) * (1 if d == "L" else -1)); s.hand0[d] = (f, n)    # n: out of the palm (checked in test)
    # -- forward kinematics
    def fk(s):
        P = {}; R = {}
        for n in s.order:
            p = s.par[n]
            if not p: R[n] = s.root[0] @ s.L[n]; P[n] = s.root[0] @ s.head[n] + s.root[1]
            else: R[n] = R[p] @ s.L[n]; P[n] = P[p] + R[p] @ (s.head[n] - s.head[p])
            if n in s.G: R[n] = s.G[n]
        s.R, s.P = R, P; return s
    def at(s, joint): return s.P[joint]
    def place(s, joint, where):
        """Move the whole person so that a joint lands on a point."""
        s.fk(); s.root = (s.root[0], s.root[1] + np.asarray(where, float) - s.P[joint]); return s.fk()
    def stand(s, R=None, at=(0, 0, 0)): s.root = (np.eye(3) if R is None else R, np.asarray(at, float)); return s.fk()
    def spine(s, flex=0, side=0, twist=0, upper=0):
        """flex: bend forward, side: to the person's left, twist: turn to the left; degrees shared by the five joints."""
        for i, n in enumerate(("spine05", "spine04", "spine03", "spine02", "spine01")):
            s.L[n] = rot((0, 1, 0), twist / 5) @ rot((0, 0, 1), -side / 5) @ rot((1, 0, 0), flex / 5 + (upper / 2 if i > 2 else 0))
        return s.fk()
    def neck(s, nod=0, turn=0, side=0):
        for n, k in (("neck01", .25), ("neck02", .2), ("neck03", .2), ("head", .35)):
            s.L[n] = rot((0, 1, 0), turn * k) @ rot((0, 0, 1), -side * k) @ rot((1, 0, 0), nod * k)
        return s.fk()
    def shoulder(s, d, up=0, fwd=0):
        k = 1 if d == "L" else -1
        s.L["clavicle." + d] = rot((0, 0, 1), k * up) @ rot((0, 1, 0), -k * fwd); return s.fk()
    def _two(s, a, b, c, tgt, pole):
        """Two-bone reach: returns directions of both bones and the reached end."""
        A = s.P[a]; l1 = np.linalg.norm(s.head[b] - s.head[a]); l2 = np.linalg.norm(s.head[c] - s.head[b]); t = np.asarray(tgt, float)
        d = np.linalg.norm(t - A); D = min(d, (l1 + l2) * .9985); u = unit(t - A); ca = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D)
        pl = np.asarray(pole, float); pl = unit(pl - u * (u @ pl)); ca = np.clip(ca, -1, 1)
        K = A + u * l1 * ca + pl * l1 * np.sqrt(1 - ca * ca); E = A + u * D
        if d > D + .5: print(f"   reach short by {d-D:.1f} cm ({c})")
        return unit(K - A), unit(E - K), pl
    def arm(s, d, wrist, elbow=(0, -1, 0), fingers=None, palm=None):
        """wrist: a point; elbow: the way the elbow points; fingers and palm: directions of the fingers and out of the palm."""
        s.fk(); a, b, c = "upperarm01." + d, "lowerarm01." + d, "wrist." + d
        u, l, pl = s._two(a, b, c, wrist, elbow)
        u0 = unit(s.head[b] - s.head[a]); l0 = unit(s.head[c] - s.head[b])
        back = V(0, 0, -1)                                        # at rest the elbow points behind
        Ru = turn(u0, back, u, pl if np.linalg.norm(np.cross(u, pl)) > .05 else back); Rl = turn(l0, back, l, Ru @ back)
        f0, n0 = s.hand0[d]; Rh = Rl if fingers is None else turn(f0, n0, fingers, palm)
        tw = twist_angle(Rl.T @ Rh, l0); tw = (tw + 180) % 360 - 180
        Rp = s.R[s.par[a]]; w0 = unit(Rp @ u0); ax = np.cross(w0, u); sw = (rot(ax, np.degrees(np.arctan2(np.linalg.norm(ax), w0 @ u))) if np.linalg.norm(ax) > 1e-6 else np.eye(3)) @ Rp
        tu = (twist_angle(sw.T @ Ru, u0) + 180) % 360 - 180                  # the shoulder takes a third of the twist, the upper arm the rest
        s.G.update({"upperarm01." + d: sw @ rot(u0, tu * .35), "upperarm02." + d: sw @ rot(u0, tu * .9), "lowerarm01." + d: Rl @ rot(l0, tw * .3), "lowerarm02." + d: Rl @ rot(l0, tw * .75), "wrist." + d: Rh})
        for n in ("metacarpal1.", "metacarpal2.", "metacarpal3.", "metacarpal4."): s.G.pop(n + d, None)
        return s.fk()
    def leg(s, d, ankle, knee=(0, 0, 1), toes=None, sole=None):
        s.fk(); a, b, c = "upperleg01." + d, "lowerleg01." + d, "foot." + d
        u, l, pl = s._two(a, b, c, ankle, knee)
        u0 = unit(s.head[b] - s.head[a]); l0 = unit(s.head[c] - s.head[b]); fr = V(0, 0, 1)
        Ru = turn(u0, fr, u, pl); Rl = turn(l0, fr, l, Ru @ fr)
        s.G.update({"upperleg01." + d: Ru, "upperleg02." + d: Ru, "lowerleg01." + d: Rl, "lowerleg02." + d: Rl})
        s.G["foot." + d] = Rl if toes is None else turn((0, 0, 1), (0, -1, 0), toes, sole if sole is not None else l)
        return s.fk()
    def fingers(s, d, curl=0, spread=0, thumb=0, **one):
        """curl: 0 straight to 1 fist, a number or four numbers (index to little). thumb: (across, curl).
        f2=(a,b,c) gives the degrees at each joint of one finger (2 index to 5 little); f1 for the thumb."""
        c = np.ones(4) * curl; f0, n0 = s.hand0[d]; side = np.cross(n0, f0); t = thumb if isinstance(thumb, tuple) else (thumb, thumb)
        for i in (2, 3, 4, 5):
            a = one.get(f"f{i}", (c[i-2] * 82, c[i-2] * 100, c[i-2] * 62))
            for j in (1, 2, 3):
                n = f"finger{i}-{j}." + d; ax = unit(np.cross(unit(s.tail[n] - s.head[n]), n0))
                R = rot(ax, a[j-1]); s.L[n] = (rot(n0, (i - 3.5) * spread * (-1 if d == "L" else 1)) @ R) if j == 1 else R
        a = one.get("f1", (t[0] * 45, t[1] * 35, t[1] * 60)); n1 = f"finger1-1." + d; td = unit(s.tail[n1] - s.head[n1])
        tn = unit(np.cross(td, np.cross(f0, n0)))                     # thumb flexes across the palm
        for j in (1, 2, 3):
            n = f"finger1-{j}." + d; dd = unit(s.tail[n] - s.head[n]); ax = unit(np.cross(dd, unit(s.head["finger5-1." + d] - s.head["finger2-1." + d])))
            L = rot(ax, a[j-1])
            if j == 1 and "oppose" in one: L = rot(f0, one["oppose"] * (1 if d == "L" else -1)) @ L
            s.L[n] = L
        return s.fk()
    def skin(s):
        s.fk(); R = np.stack([s.R[n] for n in s.order]); t = np.stack([s.P[n] - s.R[n] @ s.head[n] for n in s.order])
        M = np.einsum("vb,bij->vij", s.W, R); T = s.W @ t
        return np.einsum("vij,vj->vi", M, s.rest) + T
