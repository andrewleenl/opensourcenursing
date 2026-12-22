"""Makes the pictures in parts/ from posed models. Needs numpy, scipy, scikit-image and numba.
python make_parts.py            everything
python make_parts.py rub1 eye   only these"""
import sys, time
from scenes import *
ALL = {}
def scene(f): ALL[f.__name__] = f; return f

# ---- hand rub (2.5, 2.3)
C0 = V(0, 112, 34); T = dict(spread=-5)
def rub(L, R, fl, fr, look, size=(296, 206), k=8.2, c=C0, skin="skin3", ss=3.0):
    p = who("nurseF", skin, style=None, outfit=None, mood=None); h = p.h; h.stand(); h.shoulder("L", 0, 10); h.shoulder("R", 0, 10)
    h.arm("L", L[0], elbow=(1, -1, -.3), fingers=L[1], palm=L[2]); h.arm("R", R[0], elbow=(-1, -1, -.3), fingers=R[1], palm=R[2]); h.fingers("L", **fl); h.fingers("R", **fr)
    a, m = hands(p); return show(a, m, look, c, k, size, {"c": c}, ss=ss)
@scene
def rub1(): return rub((C0+V(1.4,-9,-3),(.08,.95,.3),(-1,.05,0)), (C0+V(-1.4,-6.5,-1),(-.12,.95,.25),(1,.05,0)), dict(curl=.02,thumb=.1,**T), dict(curl=.02,thumb=.1,**T), (-.9,-.2,-.6), c=C0+V(0,1,0))
@scene
def rub2(): return rub((C0+V(8,-3,0),(-1,.05,.25),(0,1,0)), (C0+V(-5.5,9.6,-1),(.35,-1,.1),(.9,.3,-.1)), dict(curl=.10,spread=-2,thumb=-.2), dict(curl=.26,thumb=.45,**T), (0,-.42,-1), c=C0+V(0,2,0))
@scene
def rub3(): return rub((C0+V(4,-6,0),(-.5,.1,.85),(-.85,.1,-.5)), (C0+V(-7.5,3.2,1.5),(.85,0,.5),(.45,-.1,-.85)), dict(curl=.25,thumb=(-.6,0),**T), dict(curl=.66,thumb=(.6,.5)), (0,-.15,-1), c=C0+V(0,-1,0))
@scene
def rub4(): return rub((C0+V(8,-2,0),(-.75,0,.65),(0,-1,0)), (C0+V(-7,.8,-1),(.75,0,.65),(0,-1,0)), dict(curl=.06,spread=0), dict(curl=.10,spread=0), (0,-.9,-.5), c=C0+V(0,0,4))
F5 = {f"f{i}": (38,55,15) for i in (2,3,4,5)}
@scene
def rub5(): return rub((C0+V(3.4,-5,-7),(-.28,.3,.9),(-.93,.05,-.3)), (C0+V(-3.4,-4,-6.2),(.28,.3,.9),(.93,.05,-.3)), dict(thumb=.2,**F5), dict(thumb=.2,**F5), (0,-.5,-.9), c=C0+V(0,-1,0), ss=4.4)
@scene
def palm():
    """A cupped palm with the rub in it."""
    p = who("nurseF", "skin2", style=None, outfit=None, mood=None); h = p.h; h.stand(); h.arm("L", C0+V(9,-3,0), elbow=(1,-1,-.3), fingers=(-1,.12,.25), palm=(0,.85,.5)); h.fingers("L", curl=(.20,.17,.17,.22), spread=-4, thumb=(.0,.1))
    a, m = hands(p, "L"); c = (h.at("finger3-1.L") * .55 + h.at("wrist.L") * .45) + V(.4, 1.6, 1.1); a.append(sphere(c, 1, "gel", "gel", 18, (2.5, .8, 1.7)))
    return show(a, m, (0, -.9, -1), c + V(2, 0, 0), 17, (560, 270), {"gel": c, "tips": h.at("finger3-3.L"), "wrist": h.at("wrist.L")})
# ---- soft-touch call pad (1.7)
def callpad(c, R=I3, r=5.2): return [disc(c, c + R @ V(0, 1.3, 0), r + 1.2, "white", "pad"), disc(c + R @ V(0, 1.2, 0), c + R @ V(0, 2.0, 0), r, "red", "padr")]
@scene
def padhand():
    p = who("oldF", "skin1", style=None, outfit=None, mood=None); h = p.h; h.stand(); c = V(0, 100, 34); h.arm("R", c + V(-9.5, 4.8, -4), elbow=(-1, -.4, -.5), fingers=(.92, -.16, .35), palm=(.05, -1, 0)); h.fingers("R", curl=(.10,.11,.13,.15), spread=11, thumb=(.2,.3))
    a, m = hands(p, "R", crease=.12); a += callpad(c) + [tube(curve3([c+V(5.5,.6,0), c+V(10,.4,2), c+V(15,.4,0), c+V(24,.4,4)]), .45, "navy", "cord"), box(c+V(0,-2,0), (80,4,60), "sheet", "sheet")]
    return show(a, m, (0, -1, -.75), c + V(-2, 2, 1), 12, (440, 300), {"pad": c + V(3.6, 2, 2.5)})
@scene
def padcheek():
    p = supine(who("oldM", "skin3", outfit="gown"), 60, -20); h = p.h; h.neck(nod=6, turn=24); P = p.parts(); M = p.marks(2.2); hd = h.at("head")
    c = hd + V(14.5, 1.2, -8); P += callpad(c, rot((0, 0, 1), 18), 4.4) + [tube(curve3([c+V(4.5,.4,2), c+V(10,-2,5), c+V(14,-5,16), c+V(16,-5,34)]), .5, "navy", "cord"), pillow(hd + V(3, -8, -6), (52, 11, 36), "pillow"), box((0, 52, 0), (92, 14, 205), "sheet", "bed")]
    return show(P, M, (0, -1, -.12), hd + V(5, 0, -1), 7.6, (440, 300), {"pad": c + V(1.5, 2, 1.5)}, up=(0, 0, -1))
# ---- puncture site (11.4)
@scene
def palmup():
    p = who("woman", "skin1", style=None, outfit=None, mood=None); h = p.h; h.stand(); w = V(24, 150, 22); h.arm("L", w, elbow=(.3, -1, 0), fingers=(0, 1, 0), palm=(0, 0, 1)); h.fingers("L", curl=.02, spread=0, thumb=(-.7, -.1)); a, m = hands(p, "L")
    return show(a, m, (0, 0, -1), w + V(0, 8.2, 0), 15.5, (440, 350), {f"t{i}": h.P[f"finger{i}-3.L"] * .35 + (h.P[f"finger{i}-3.L"] + h.R[f"finger{i}-3.L"] @ (h.tail[f"finger{i}-3.L"] - h.head[f"finger{i}-3.L"])) * .65 for i in (1, 2, 3, 4, 5)})
@scene
def fingertip():
    p = who("woman", "skin1", style=None, outfit=None, mood=None); h = p.h; h.stand(); w = V(30, 120, 35); h.arm("L", w, elbow=(1, -1, -.3), fingers=(0, 1, 0), palm=(0, 0, 1)); h.fingers("L", curl=0)
    P = h.skin(); q = h.q["body"]; ok = h.W[:, [h.ix[n] for n in ("finger3-2.L", "finger3-3.L", "finger3-1.L")]].sum(1) > .5; q = q[ok[q].all(1)]; v, qq, _ = _c(P, q); v, qq = subdivide(v, qq); v, qq = subdivide(v, qq)
    t = h.P["finger3-3.L"]; return show([Part(v, tri(qq), "skin1", "f")], [], (0, 0, -1), t + V(0, .4, 0), 78, (440, 330), {"tip": t + V(0, 2.2, 0)}, ss=2)
def _c(P, q): u, i = np.unique(q, return_inverse=True); return P[u], i.reshape(q.shape), u
# ---- patch on the upper arm (12.14)
@scene
def armpatch():
    p = who("oldM", "skin3", outfit="gown", sleeve=.34); h = p.h; h.stand(); arms_down(h, 10, 2); P = p.parts(); M = p.marks()
    S, E = h.at("upperarm01.L"), h.at("lowerarm01.L"); c = S * .36 + E * .64; n = V(.87, 0, .48); at = drape(p.P, h.q["body"][arm_sel(h, "L")], c, n, S - E, 4.2, 5); P += [patch(at, 4.2, 4.8, "patch", "patch", .9, .5), patch(at, 3.3, 3.9, "ecru", "patch", .7, .6)]
    return show(P, M, (-1, -.05, -.55), S * .5 + E * .5 + V(0, 1, 0), 10.5, (450, 470), {"patch": at(-1, .6)[0], "edge": at(1.2, 2.2, .6)[0], "skin": at(0, 4.6)[0], "elbow": E + V(4, 0, 0), "shoulder": S + V(4, 2, 0)})
def arm_sel(h, d, lo=.15, hi=1.1):
    r = h.rest[h.q["body"]].mean(1); a = arm_frac(h, r, armness(h)[h.q["body"]].mean(1)); return (a > lo) & (a < hi) & ((r[:, 0] > 0) == (d == "L"))
# ---- eye drops (12.16): closing the eye and pressing the inner corner
@scene
def eyepress():
    c = who("oldF", "skin2", closed=True, outfit="client"); c.h.stand(); P = c.parts(); M = c.marks(3.4); h = c.h; e = h.at("eye.R"); inner = e + V(1.95 * h.k, -.3, 2.7)
    n = who("nurseF", "skin4", style=None, outfit=None, gloves=True, mood=None); g = n.h; g.stand(YAW(180), (0, -2, 60)); f = unit((-.46, .62, -.63)); pl = unit((-.62, -.55, -.30)); ef = (.6, -1, .2)
    for i in (1, 2): g.arm("L", inner - f * 17 if i == 1 else g.at("wrist.L") + inner + V(-.75, -.5, 0) - tip, elbow=ef, fingers=f, palm=pl); g.fingers("L", f2=(10, 20, 14), f3=(70, 85, 40), f4=(78, 90, 45), f5=(80, 92, 45), thumb=(.7, .6)); b = "finger2-3.L"; tip = g.P[b] + g.R[b] @ (g.tail[b] - g.head[b])
    a, _ = hands(n, "L", gloves=True, start=1.2); return show(P + a, M, (0, 0, -1), e + V(2.6, -1.5, 0), 25, (440, 300), {"tip": inner, "eye": e}, soft=5)

# ======== people in and around a bed
TOP = 60
def rolled(p, a, hipz=0, x=0, bend=40, top=TOP, hip=16.5, tuck=.45, nod=12, under=True):
    """On the back and turned by a degrees: + turns the person's left side up (they face -x), - the right side up (they face +x)."""
    h = p.h; R = rot((0, 0, 1), a) @ SUPINE; h.stand(R); s = np.sin(np.radians(abs(a))); h.place("root", (x, top + 10.5 + (hip - 10.5) * s, hipz)); up = "L" if a > 0 else "R"; dn = "R" if a > 0 else "L"
    for d, k in ((dn, .55), (up, 1.0)):
        hp = h.at("upperleg01." + d); b = np.radians(bend * k * s + 4); L1 = np.linalg.norm(h.head["lowerleg01.L"] - h.head["upperleg01.L"]); L2 = np.linalg.norm(h.head["foot.L"] - h.head["lowerleg01.L"]); fwd = R @ V(0, 0, 1)
        kn = hp + fwd * L1 * np.sin(b) + V(0, 0, 1) * L1 * np.cos(b); an = kn - fwd * L2 * np.sin(b * .75) + V(0, 0, 1) * L2 * np.cos(b * .75)
        h.leg(d, an, knee=fwd, toes=unit(fwd * .9 + V(0, 0, .45)), sole=unit(V(0, 0, 1) - fwd * .4))
    h.neck(nod=nod); p.hem = .45; return p
@scene
def slide1(): return slides(1)
@scene
def slide2(): return slides(2)
@scene
def slide3(): return slides(3)
def slides(k):
    """Placing slider sheets, seen from the foot of the bed and a little above."""
    z0, ln = -28, 118; c = who("woman", "skin2", outfit="gown"); mat = bed(TOP, frame=False); P = [*mat]; along = (0, 0, 1)
    if k == 1:
        rolled(c, 68, -20, -15, hip=17); h = c.h; h.arm("R", h.at("upperarm01.R") + V(-13, -2, 22), elbow=(-.6, -1, .2), fingers=(-.1, .1, .9), palm=(0, 1, 0)); h.arm("L", h.at("upperarm01.L") + V(-16, -22, 24), elbow=(0, 1, .4), fingers=(-.6, -.6, .4), palm=(0, -.6, -.6))
        for r, dy, w in (("orange", .5, 0), ("blue", 1.6, 2)): P.append(roll((7.5, TOP + 5.2 + dy * .6, z0), 1.0 if r == "blue" else 2.6, 2.4 if r == "blue" else 4.4, 1.6, [(12, TOP + dy), (30, TOP + dy), (44 - w * 2, TOP + dy)], along, ln, r, r, 1, .7, -90))
    if k == 2:
        rolled(c, -68, -20, 13, hip=18); h = c.h; h.arm("L", h.at("upperarm01.L") + V(13, -2, 22), elbow=(.6, -1, .2), fingers=(.1, .1, .9), palm=(0, 1, 0)); h.arm("R", h.at("upperarm01.R") + V(16, -22, 24), elbow=(0, 1, .4), fingers=(.6, -.6, .4), palm=(0, -.6, -.6))
        for r, dy in (("orange", .5), ("blue", 1.6)): P.append(ribbon([V(x, TOP + dy + (3.2 * np.exp(-((x + 34) / 7) ** 2) if r == "blue" else 1.4 * np.exp(-((x + 36) / 6) ** 2)), z0) for x in np.linspace(-44 + dy, 44, 60)], along, ln, .7, r, r))
    if k == 3:
        supine(c, TOP + 2, -20); h = c.h
        for r, dy in (("orange", .5), ("blue", 1.6)): P.append(ribbon([V(x, TOP + dy, z0) for x in np.linspace(-44 + dy * 1.5, 44 - dy * 1.5, 20)], along, ln, .7, r, r))
    h.fk(); hd = h.at("head"); P.append(pillow(V(hd[0] * .6, TOP + 5, hd[2] - 8), (56, 11, 34), "pillow")); P += c.parts()
    return show(P, c.marks(1.6), (0, -.62, -1), (0, TOP + 6, -24), 2.05, (296, 262), {"roll": V(8, TOP + 8, 30), "right": V(44, TOP, 31), "left": V(-44, TOP, 31), "top": V(40, TOP + 2, 31), "body": h.at("spine02")}, heavy=2.2, light=1.2, ss=4)
def staffer(kind, skin, x, z, yaw, flex, **k):
    p = who(kind, skin, **k); p.h.stand(YAW(yaw), (x, 0, z)); p.h.spine(flex=flex); return p
def stand_feet(p, yaw, gap=14, ahead=0):
    h = p.h; R = YAW(yaw)
    for d, s in (("L", 1), ("R", -1)): hp = h.at("root"); a = V(hp[0], 8.2, hp[2]) + R @ V(s * gap, 0, -2 + ahead * s); h.leg(d, a, knee=R @ V(s * .12, 0, 1), toes=R @ V(s * .15, 0, 1), sole=(0, -1, 0))
def grab(p, d, at, fingers, palm, elbow=(0, -1, 0), curl=.3, thumb=.3, back=8.5, off=2.2, spread=-3):
    """Puts the middle of the palm against a point: the palm side touches it."""
    f, n = unit(fingers), unit(palm); n = unit(n - f * (n @ f)); p.h.arm(d, np.asarray(at, float) - f * back - n * off, elbow=elbow, fingers=f, palm=n); p.h.fingers(d, curl=curl, thumb=thumb, spread=spread)
@scene
def logroll():
    c = supine(who("oldM", "skin1", outfit="gown"), TOP + 14, -12, x=-14, arms=False); T2 = TOP + 14; h = c.h; hd = h.at("head"); h.neck(nod=6)
    for d, s in (("L", 1), ("R", -1)): sh = h.at("upperarm01." + d); h.arm(d, h.at("spine03") + V(s * 2, 15 + 2 * s, 16), elbow=(s, -.2, .3), fingers=(-s, .05, -.45), palm=(0, -1, 0)); h.fingers(d, curl=.12, spread=-3)
    one = staffer("nurseF", "skin4", hd[0], hd[2] - 52, 0, 38); one.h.neck(nod=18); 
    for d, s in (("L", 1), ("R", -1)): grab(one, d, hd + V(s * 8.5, 1, 9), (-s * .05, -.15, 1), (-s, .1, 0), elbow=(s, -.4, -.2), curl=.12, back=9, off=1.4)
    two = staffer("nurseM", "skin2", -62, h.at("spine02")[2] + 4, 90, 56); three = staffer("woman", "skin3", -56, h.at("root")[2] + 26, 90, 56, outfit="staff", hairc="hair3")
    for q in (two, three): q.h.neck(nod=8)
    L = lambda z, x, y: V(x - 14, T2 + y, z); zs, zh = h.at("upperarm01.L")[2], h.at("upperleg01.L")[2]; kn = h.at("lowerleg01.L")
    over = ((.30, -.95, 0), (-.95, -.30, 0))
    for q, d, z, x, y, s in ((two, "L", zs + 5, 23, 13, -1), (two, "R", zh - 3, 20, 14, 1), (three, "L", zh - 20, 18, 14, -1), (three, "R", kn[2] - 6, 14, 12, 1)): grab(q, d, L(z, x, y), *over, elbow=(-.3, .9, s * .4), curl=.16, off=1.5, thumb=.1)
    P = c.parts() + one.parts() + two.parts() + three.parts() + bed(T2, 205, 88, -108) + [pillow(hd + V(0, -9, -2), (44, 7, 30), "pillow"), tube(curve3([h.at("neck01") + V(x, y, 2.5) for x, y in ((-6.5, 0), (-5, 6), (0, 8), (5, 6), (6.5, 0))]), 2.4, "ecru", "collar")]
    at = {n: q.h.at("head") + V(0, 14, 0) for n, q in (("one", one), ("two", two), ("three", three))}; at.update(feet=V(0, T2, 92), side=V(44, T2, 60), top=V(44, T2, 30), collar=h.at("neck01") + V(3, 8, 3))
    return show(P, c.marks(1.6), (-.28, -1, 0), (-26, T2, -24), 3.5, (940, 520), at, up=(1, 0, 0), heavy=2.4, light=1.2)
# ======== lifts, wheelchair, stairs
def seat(p, at, yaw=0, lean=0, thigh=0, ankle=None, gap=8, feet=None):
    """Sitting: the hips at a point, facing yaw; lean: trunk back (+) or forward (-); thigh: knees up from level, degrees."""
    h = p.h; Y = YAW(yaw); h.stand(Y @ rot((1, 0, 0), -lean)); h.place("root", at)
    for d, s in (("L", 1), ("R", -1)):
        hp = h.at("upperleg01." + d); L1 = np.linalg.norm(h.head["lowerleg01.L"] - h.head["upperleg01.L"]); L2 = np.linalg.norm(h.head["foot.L"] - h.head["lowerleg01.L"]); a = np.radians(thigh)
        kn = hp + Y @ V(s * (gap - 8) * .6, np.sin(a), np.cos(a)) * L1; dr = np.radians(ankle or 0); an = kn + Y @ V(0, -np.cos(dr), np.sin(dr)) * L2
        h.leg(d, an if feet is None else np.asarray(feet, float) + Y @ V(s * gap, 0, 0), knee=Y @ V(s * .1, .6, 1), toes=Y @ V(s * .1, -.05, 1), sole=(0, -1, 0))
    return p
@scene
def ceiling():
    """Ceiling lift with the client in the sling, all four straps hooked on the hanger bar."""
    c = seat(who("oldF", "skin2", outfit="client"), (0, 92, 0), 90, lean=30, thigh=30, ankle=8); h = c.h; h.neck(nod=14); f = YAW(90) @ V(0, 0, 1)
    for d, s in (("L", 1), ("R", -1)): h.arm(d, h.at("spine03") + V(20, 2, -s * 3), elbow=(-.3, -1, -s * .6), fingers=(.1, .1, s), palm=(-1, -.1, 0)); h.fingers(d, curl=.2, spread=-3)
    bx = 8.; by = 170.; P = c.parts(); kL = h.at("lowerleg01.L"); hips = h.at("root"); sh = (h.at("upperarm01.L") + h.at("upperarm01.R")) / 2; nk = h.at("neck02")
    path = curve3([nk + V(-12, 1, 0), sh + V(-17, -2, 0), (sh + hips) / 2 + V(-17, -5, 0), hips + V(-13, -11, 0), hips + V(6, -15, 0), (hips + (kL[0], kL[1], 0)) / 2 + V(3, -11, 0), V(kL[0] - 6, kL[1] - 10, 0)], 8); m = len(path); Tn = np.gradient(path, axis=0); Tn /= np.linalg.norm(Tn, axis=1, keepdims=True)
    def S(u, v):
        x = u * (m - 1); i = int(min(x, m - 2)); p = path[i] * (1 - x + i) + path[i + 1] * (x - i); n = np.cross(Tn[i], V(0, 0, 1)) * -1; w = 2 * v - 1; return p + V(0, 0, 1) * w * 24 + n * 14 * abs(w) ** 2.6 * min(1, .25 + u * 4)
    s1 = surface(S, 60, 24, "sling", "sling", crease=2); P.append(s1); hook = {}
    for sd in (0, 1):
        z = -22 if sd == 0 else 22
        for nme, u in (("back", .02), ("leg", .985)): hk = V(bx + (-13 if nme == "back" else 13), by - 3, z * .95); q = S(u, sd); hook[(nme, sd)] = hk; P.append(tube([q, q * .02 + hk * .98], 1.1, "navy", "strap" + nme + str(sd), flat=((0, 0, 1), .5))); P.append(ring(hk, 2.2, .5, (1, 0, 0), "steel", "hk" + nme + str(sd), 20))
    for z in (-21, 21): P.append(bar((bx - 14, by, z), (bx + 14, by, z), 1.4, "navy", "bar"))
    P += [bar((bx, by, -21), (bx, by, 21), 1.5, "navy", "bar"), bar((bx, by, 0), (bx, 204, 0), .7, "dark", "strap"), box((bx, 206, 0), (34, 14, 18), "white", "motor", r=2), disc((bx + 10, 206, 8.5), (bx + 10, 206, 10.5), 2.4, "red", "stop"), box((20, 217, 0), (400, 6, 9), "steel", "track"), wheel((bx - 9, 214, 0), 2, 12, "w1", (0, 0, 1)), wheel((bx + 9, 214, 0), 2, 12, "w2", (0, 0, 1))]
    P += [tube(curve3([(bx + 16, 203, 9), (bx + 34, 192, 12), (bx + 46, 172, 14), (bx + 52, 160, 14)]), .55, "dark", "cord"), box((bx + 53, 150, 14), (8, 20, 4), "white", "hand", r=1.2), disc((bx + 53, 154, 15.5), (bx + 53, 154, 17), 1.7, "green", "b1"), disc((bx + 53, 147, 15.5), (bx + 53, 147, 17), 1.7, "navy", "b2")]
    return show(P, c.marks(2.0), (.32, 0, -1), (34, 128, 0), 2.55, (640, 480), {"track": V(70, 217, 5), "motor": V(bx + 10, 206, 11), "hand": V(bx + 57, 150, 14), "sling": S(.45, 1), "strap": (S(.985, 1) + hook[("leg", 1)]) / 2, "bar": V(bx + 14, by, 21), "strapb": (S(.02, 1) + hook[("back", 1)]) / 2}, ss=3.5)
def wheelchair(c, yaw, foot=True, obj="wc", arm_off=None):
    """Origin: the floor under the middle of the seat. Faces +z before yaw."""
    R = YAW(yaw); c = np.asarray(c, float); X = lambda *p: c + R @ V(*p); P = [box(X(0, 49, 0), (43, 5, 42), "dark", obj + "s", R, 1.5), box(X(0, 72, -22), (42, 42, 3.5), "dark", obj + "b", R, 1.2)]
    for s, n in ((1, "L"), (-1, "R")):
        P += [ring(X(s * 28, 30, -14), 28.5, 1.6, R @ V(1, 0, 0), "dark", obj + "w" + n), ring(X(s * 31, 30, -14), 25.5, .7, R @ V(1, 0, 0), "steel", obj + "r" + n), disc(X(s * 26.5, 30, -14), X(s * 30, 30, -14), 3.4, "steel", obj + "h" + n)]
        P += [bar(X(s * 28, 30, -14), X(s * 28, 30 + 27 * np.sin(a), -14 + 27 * np.cos(a)), .35, "steel", obj + "k" + n, 6) for a in np.linspace(0, 2 * np.pi, 13)[:-1]]
        P += [bar(X(s * 22, 45, 21), X(s * 22, 45, -22), 1.2, "steel", obj + "f" + n), bar(X(s * 22, 45, -22), X(s * 22, 94, -24), 1.2, "steel", obj + "f" + n), tube([X(s * 22, 94, -24), X(s * 22, 95, -36)], 1.8, "dark", obj + "g" + n), bar(X(s * 22, 45, 20), X(s * 22, 12, 22), 1.1, "steel", obj + "f" + n), wheel(X(s * 22, 8, 22), 8, 3, obj + "c" + n, R @ V(1, 0, 0))]
        if arm_off != n: P += [bar(X(s * 23.5, 72, -20), X(s * 23.5, 72, 6), 1.1, "steel", obj + "a" + n), box(X(s * 23.5, 74, -6), (6, 3, 30), "dark", obj + "p" + n, R, 1), bar(X(s * 23.5, 72, 5), X(s * 23.5, 46, 5), 1.1, "steel", obj + "a" + n)]
        ft = X(s * 36, 12, 24) if foot else X(s * 11, 12, 40); P += [bar(X(s * 22, 44, 21), ft + V(0, 4, 0), 1.0, "steel", obj + "l" + n), box(ft, (15, 1.5, 17) if not foot else (17, 1.5, 15), "dark", obj + "t" + n, R, .5)]
    return P
@scene
def chairset():
    """Bed edge and wheelchair from above: the chair at about 45 degrees on the stronger side."""
    T_ = 50; c = who("oldM", "skin3", outfit="client"); seat(c, (30, T_ + 10, 0), 90, lean=0, thigh=-2, feet=(84, 8.2, 0), gap=9); h = c.h; h.neck(nod=-4)
    for d, s in (("L", 1), ("R", -1)): grab(c, d, V(28, T_ + 1, -s * 34), (.85, 0, -s * .5), (0, -1, 0), elbow=(-.5, .2, -s), curl=.1, off=1.8, back=7)
    P = c.parts() + bed(T_, 205, 92, -105, x=-2) + [pillow((0, T_ + 5, -82), (60, 11, 36), "pillow")] + wheelchair((94, 0, 70), 135, True, arm_off="L")
    return show(P, c.marks(1.4), (-.28, -1, 0), (46, 40, 10), 2.9, (640, 480), {"head": h.at("head") + V(0, 16, 0), "bed": V(-20, T_, 50), "chair": V(92, 50, 70), "front": V(124, 40, 40), "feet": V(96, 8, 0), "brake": V(106, 56, 46), "foot": V(130, 12, 60), "strong": V(40, 100, 30)}, up=(-1, 0, 0), heavy=2.4, light=1.2)
@scene
def sitstand():
    c = who("oldF", "skin3", outfit="client"); h = c.h; h.stand(YAW(-90) @ rot((1, 0, 0), 22)); h.place("root", (30, 78, 0)); h.spine(flex=-8)
    for d, s in (("L", 1), ("R", -1)): h.leg(d, V(2, 17.5, s * 9), knee=(-1, 0, s * .1), toes=(-1, 0, s * .12), sole=(0, -1, 0))
    h.neck(nod=-10); ch = h.at("spine02"); hb = V(-26, ch[1] + 6, 0)
    for d, s in (("L", 1), ("R", -1)): h.arm(d, hb + V(8.5, -3, s * 17), elbow=(.2, -1, s * .5), fingers=(-1, .25, 0), palm=(-.1, -.5, -s * .9)); h.fingers(d, curl=.62, thumb=(.6, .5), spread=-3)
    P = c.parts(); q = h.q["body"]; wa = h.at("spine03"); a = np.linspace(0, 2 * np.pi, 41)[:-1]; R = h.R["spine03"]
    belt = surface(lambda u, v: wa + R @ V(19.5 * np.cos(2 * np.pi * u), -7 + 15 * v, 1.2 + 15.5 * np.sin(2 * np.pi * u)), 49, 5, "orange", "belt", crease=3); P.append(belt)
    for s in (1, -1): P.append(tube([wa + R @ V(s * 19.5, 2, 4), hb + V(-2, 5, s * 24)], 1.5, "orange", "st" + str(s), flat=((0, 0, 1), .5)))
    for s in (1, -1): P += [bar(hb + V(-22, 8, s * 17), hb + V(12, -2, s * 17), 1.7, "navy", "handle" + str(s)), bar((-62, 10, s * 24), (52, 10, s * 30), 2.6, "navy", "base" + str(s)), wheel((-62, 6, s * 24), 6, 4, "wh" + str(s), (0, 0, 1)), wheel((52, 6, s * 30), 5, 4, "wi" + str(s), (0, 0, 1)), disc((-16.5, 45, s * 10), (-21, 45, s * 10), 8.5, "dark", "shin" + str(s))]
    P += [bar(hb + V(-22, 8, -24), hb + V(-22, 8, 24), 2.2, "navy", "arm"), tube(curve3([(-56, 12, 0), (-58, 80, 0), (-56, 128, 0), hb + V(-22, 8, 0)]), 3.2, "navy", "mast"), bar((-62, 10, -24), (-62, 10, 24), 2.6, "navy", "base1"), bar((-57, 45, 0), (-22, 45, 0), 2, "navy", "mast"), box((6, 8, 0), (42, 3.5, 44), "dark", "plate", r=1), box((-66, 98, 0), (10, 22, 16), "white", "batt", r=1.5)]
    P += [box((78, 46, 0), (56, 13, 86), "mattress", "bed", r=3), box((80, 36, 0), (52, 6, 80), "steel", "bedf"), bar((100, 34, 36), (100, 0, 36), 2, "steel", "bedl"), bar((60, 34, 36), (60, 0, 36), 2, "steel", "bedl")]
    return show(P, c.marks(1.8), (.25, 0, -1), (18, 84, 0), 2.75, (560, 510), {"hands": hb + V(3, 2, 19), "belt": wa + R @ V(-18, 2, 8), "shin": V(-18, 45, 12), "wheel": V(-62, 6, 27), "feet": V(0, 12, 16), "mast": V(-57, 80, 2)}, ss=3.5)
STEP = 18.5; RUN = 34.
def steps(n, x0, up): 
    P = []
    for i in range(n): P.append(box((x0 + i * RUN + 100, i * STEP + STEP / 2 - STEP, 0), (200, STEP, 90), "ecru", f"step{i}"))
    return P
@scene
def stairup(): return stairs(True)
@scene
def stairdown(): return stairs(False)
def stairs(up):
    """One person, side view. The cane is in the near (right) hand, so the weak leg is the far (left) one."""
    c = who("oldM", "skin1", outfit="client"); h = c.h; y = 90 if up else -90; R = YAW(y); f = R @ V(0, 0, 1); near, far = ("R", "L") if up else ("L", "R"); P = steps(5, -40, up); gr = lambda i: i * STEP
    # stair i has its top at i*STEP - and runs from -40+i*RUN; the person is between stairs 1 and 2
    cx = lambda i: -40 + i * RUN + RUN * .5
    if up: hip, weak, strong, cane = V(cx(1) + 18, 93 + gr(1), 0), (cx(1) - 2, gr(1)), (cx(2) - 3, gr(2)), (cx(1) + 13, gr(1))
    else: hip, weak, strong, cane = V(cx(2) - 17, 88 + gr(1), 0), (cx(1) - 2, gr(1)), (cx(2) + 3, gr(2)), (cx(1) - 13, gr(1))
    h.stand(R @ rot((1, 0, 0), 9 if up else 5)); h.place("root", hip); h.neck(nod=8 if up else 14)
    for d, (x, g), z in ((far, weak, -9), (near, strong, 9)): h.leg(d, V(x - f[0] * 4, g + 8.6, z), knee=f + V(0, .1, 0), toes=f, sole=(0, -1, 0))
    ch = V(cane[0], cane[1] + (97 if up else 90), 27); s = h.at("upperarm01." + near)
    h.arm(near, ch + V(-f[0] * 8, 3.5, 0), elbow=(-f[0], -.4, .3), fingers=f + V(0, -.25, 0), palm=(0, -1, .0)); h.fingers(near, curl=.62, thumb=(.6, .4), spread=-3)
    rail = lambda x: (x + 40) / RUN * STEP + (80 if up else 84); rx = h.at("upperarm01." + far)[0] + f[0] * (34 if up else 22); rp = V(rx, rail(rx), -30); sl = unit(V(RUN, STEP, 0)) * f[0]
    h.arm(far, rp - sl * 8 + V(0, 3.6, 0), elbow=(-f[0], -1, -.3), fingers=sl, palm=unit(V(-sl[1] * -1, -abs(sl[0]), 0)) if f[0] > 0 else unit(V(-abs(sl[1]), -abs(sl[0]), 0)) ); h.fingers(far, curl=.6, thumb=(.6, .4), spread=-3)
    P += c.parts() + [bar((-75, rail(-75), -30), (140, rail(140), -30), 2.1, "tan", "rail"), bar((-30, 0, -30), (-30, rail(-30), -30), 1.3, "steel", "post"), bar((98, gr(4), -30), (98, rail(98), -30), 1.3, "steel", "post2")]
    P += [tube(curve3([ch + V(-f[0] * 9, -1, 0), ch + V(-f[0] * 7, 1, 0), ch + V(0, 1, 0), ch + V(f[0] * 3, -2, 0), ch + V(f[0] * 3, -12, 0), V(ch[0] + f[0] * 3, cane[1] + 3, 27)], 6), 1.25, "dark", "cane"), disc((ch[0] + f[0] * 3, cane[1], 27), (ch[0] + f[0] * 3, cane[1] + 3, 27), 2, "dark", "cane")]
    return show(P, c.marks(1.8), (-.16, 0, -1) if up else (.16, 0, -1), (cx(1) + 22, 100, 0), 2.15, (440, 440), {"weak": h.at("foot." + far) + V(f[0] * 8, 0, 0), "strong": h.at("foot." + near) + V(f[0] * 8, 0, 4), "cane": V(ch[0] + f[0] * 3, cane[1] + 30, 27), "rail": rp + sl * 22}, heavy=2.4, light=1.2, ss=3.5)
# ======== one client, one or two hands
def caregiver(kind, skin, at, yaw, flex=20, **k):
    p = who(kind, skin, **k); p.h.stand(YAW(yaw), (at[0], 0, at[1])); p.h.spine(flex=flex); return p
@scene
def rom():
    """Hip and knee flexion: one hand under the knee, one under the heel. The caregiver stands on the far side."""
    T3 = 78; c = supine(who("oldM", "skin1", outfit="client"), T3, -10, x=6); c.shoes = False; h = c.h; hp = h.at("upperleg01.L"); kn = hp + V(0, 33, 28); an = kn + V(0, -5, 42); L1 = np.linalg.norm(h.head["lowerleg01.L"] - h.head["upperleg01.L"]); L2 = np.linalg.norm(h.head["foot.L"] - h.head["lowerleg01.L"])
    u = unit((0, .72, .69)); kn = hp + u * L1; an = kn + unit((0, -.16, .98)) * L2; h.leg("L", an, knee=(0, 1, 0), toes=(0, .95, .3), sole=(0, -.3, .95))
    n = caregiver("nurseF", "skin4", (60, kn[2] + 10), -90, 22); g = n.h; g.neck(nod=-6, turn=-8)
    grab(n, "R", kn + V(-3.5, -8.4, 1), (-1, .02, .1), (0, 1, .1), elbow=(.4, -1, -.3), curl=.28, off=1.8, back=9); grab(n, "L", h.at("foot.L") + V(-3, -6.2, 3), (-1, .05, 0), (0, 1, -.1), elbow=(.4, -1, .3), curl=.32, off=1.8, back=9)
    P = c.parts() + n.parts() + bed(T3, 205, 92, -108) + [pillow(h.at("head") + V(0, -8, -5), (56, 11, 34), "pillow")]
    return show(P, c.marks(1.6) + n.marks(1.8), (1, -.34, 0), (0, 106, 6), 3.0, (760, 440), {"knee": kn + V(-9, -8, 3), "heel": h.at("foot.L") + V(-9, -6, 4), "kneetop": kn + V(0, 10, 0), "foot": h.at("foot.L") + V(0, 16, 4)})
def rollR(a): return rot((0, 0, 1), a) @ SUPINE
@scene
def mouth():
    """Unconscious client on the side, face turned down, suction tip in the lower cheek, basin under the chin."""
    c = rolled(who("oldF", "skin3", outfit="gown", closed=True, mood="open"), 78, 60, 0, hip=18, nod=4); h = c.h; h.neck(nod=4, turn=-16, side=6); hd = h.at("head"); mo = h.P["head"] + h.R["head"] @ (h.head["oris05"] - h.head["head"])
    h.arm("R", h.at("upperarm01.R") + V(-16, -4, 30), elbow=(-.6, -1, 0), fingers=(0, 0, 1), palm=(0, -1, 0)); h.arm("L", h.at("upperarm01.L") + V(-14, 8, 46), elbow=(0, 1, .4), fingers=(0, 0, 1), palm=(0, -1, 0))
    n = who("nurseM", "skin2", gloves=True, mood=None, style=None, outfit=None); g = n.h; g.stand(YAW(90), (-62, 0, mo[2] + 14)); g.spine(flex=26); tip = mo + V(.2, -.9, .3); grip = mo + V(-17, 9, 10)
    g.arm("R", grip + V(-6, 4.5, 6), elbow=(-.3, -1, .5), fingers=unit((.75, -.45, -.6)), palm=unit((-.35, -.9, .1))); g.fingers("R", curl=(.38, .42, .5, .55), thumb=(.8, .35), spread=-2)
    a, _ = hands(n, "R", gloves=True, start=1.0); P = c.parts() + a + [box((0, TOP - 7, 0), (92, 14, 205), "sheet", "bed")]
    hold = (g.P["finger2-3.R"] + g.P["finger1-3.R"]) / 2 + V(.6, -.8, -.4); d = unit(hold - tip); P += [tube(curve3([tip, tip + d * 4 + V(0, .8, 0), hold, hold + d * 9, hold + d * 16 + V(0, -1, 0)]), [.42 + .5 * min(1, i / 30) for i in range(len(curve3([tip, tip, hold, hold, hold])))], "clear", "suction")]
    P += [tube(curve3([hold + d * 15 + V(0, -1, 0), hold + d * 22 + V(0, -5, 4), hold + d * 24 + V(0, -16, 12), hold + d * 26 + V(0, -30, 24)]), .75, "clear", "tubing")]
    P += [pillow((-4, TOP + 6.2, hd[2] - 5), (54, 12, 40), "pillow"), box((mo[0] - 12, TOP + 12.2, hd[2] + 1), (30, .8, 30), "gown", "towel")]; b0 = V(mo[0] - 8, TOP + 13, mo[2] + 1)
    def basin(u, v): a = 2 * np.pi * u; r = 6.5 + 2.2 * v; return b0 + V(np.cos(a) * r * .75 + 1.2 * np.cos(2 * a), v * 4.6, np.sin(a) * r * 1.45)
    P += [tube([basin(u, 1) for u in np.linspace(0, 1, 41)[:-1]], .55, "basin", "basin2", closed=True), surface(basin, 49, 6, "basin", "basin", crease=2), surface(lambda u, v: b0 + V(0, .4, 0) + (basin(u, 0) - b0) * v, 49, 4, "basin", "basin", crease=2)]
    return show(P, c.marks(2.6), (.80, -.62, 0), mo + V(0, 3, 0), 8.2, (600, 400), {"mouth": mo, "tip": tip, "basin": b0 + V(-6, 4, 4), "towel": V(mo[0] - 25, TOP + 13, hd[2] - 8), "cheek": mo + V(0, 5, -6)}, soft=4)
# ---- turned a little or all the way (3.7 and 4.39)
def tiltfig(a):
    c = who("oldM", "skin2", outfit="gown")
    if a == 0: supine(c, TOP, -20)
    else: rolled(c, a, -20, 0, hip=13 if a < 50 else 18, bend=28 if a < 50 else 50, nod=8)
    h = c.h; h.fk()
    if a: h.arm("R", h.at("upperarm01.R") + V(-22, 0, 18), elbow=(-.2, -1, .4), fingers=(-.4, .1, .9), palm=(0, 1, 0)); h.arm("L", h.at("upperarm01.L") + V(-20, -10, 26) if a > 50 else h.at("spine03") + V(-2, 15, 12), elbow=(0, 1, .4), fingers=(-.7, -.4, .5), palm=(.2, -.8, -.3))
    hd = h.at("head"); P = c.parts() + [box((0, TOP - 8, 2.5), (92, 16, 205), "mattress", "bed", r=3), pillow(V(hd[0] * .6, TOP + 5, hd[2] - 8), (56, 11, 34), "pillow")]
    if 0 < a < 50: P.append(pillow(h.at("spine03") + V(17, -3.5, -8), (26, 13, 78), "wedge", rot((0, 0, 1), 38), "sling"))
    return show(P, c.marks(1.5), (0, -.62, -1), (0, TOP + 6, -20), 2.0, (296, 262), {"hip": h.at("root")}, heavy=2.2, light=1.1, ss=4)
@scene
def tilt0(): return tiltfig(0)
@scene
def tilt30(): return tiltfig(32)
@scene
def tilt90(): return tiltfig(88)
@scene
def hipslice():
    """The outline of the body cut across at the hips, from the model itself."""
    h = who("oldM", "skin2").h; h.stand(); v = h.skin(); q = h.q["body"]; y = h.head["upperleg01.L"][1] + 1.0; e = np.concatenate([np.stack([q[:, i], q[:, (i + 1) % 4]], 1) for i in range(4)]); a, b = v[e[:, 0]], v[e[:, 1]]; m = (a[:, 1] - y) * (b[:, 1] - y) < 0; f = ((y - a[m, 1]) / (b[m, 1] - a[m, 1]))[:, None]; p = a[m] + (b[m] - a[m]) * f; p = p[np.abs(p[:, 0]) < 24]
    an = np.arctan2(p[:, 2] - p[:, 2].mean(), p[:, 0]); H = []
    for t in np.linspace(-np.pi, np.pi, 60, endpoint=False):
        k = np.abs((an - t + np.pi) % (2 * np.pi) - np.pi) < .12
        if k.any(): r = np.hypot(p[k, 0], p[k, 2] - p[:, 2].mean()).max(); H.append((r * np.cos(t), -r * np.sin(t)))
    H = np.array(H); s = " ".join(f"{x:.2f},{z:.2f}" for x, z in H); return s, {"sacrum": (0, 9), "trochL": (h.head["upperleg01.L"][0] + 5, 0), "w": (np.abs(H[:, 0]).max(), H[:, 1].max()), "top": (0, H[:, 1].min())}
@scene
def occupied():
    """Occupied bed from the foot: client on the side facing the raised rail, used linen rolled against the back, clean roll beside it."""
    c = rolled(who("oldF", "skin4", outfit="gown"), -82, -18, 18, hip=18, nod=10); h = c.h; h.arm("L", h.at("upperarm01.L") + V(20, -2, 14), elbow=(.2, -1, .4), fingers=(.4, .1, .9), palm=(0, 1, 0)); h.arm("R", V(44, TOP + 20, h.at("upperarm01.R")[2] + 10), elbow=(0, 1, .4), fingers=(.5, -.5, .4), palm=(.5, -.6, 0)); hd = h.at("head"); Z = 0; al = (0, 0, 1)
    P = c.parts() + [box((0, TOP - 8, 2.5), (92, 16, 205), "mattress", "bed", r=3), pillow(V(hd[0] * .7, TOP + 5, hd[2] - 8), (50, 11, 34), "pillow")]
    P += [roll((-1.5, TOP + 6.2, Z), 1.6, 5.6, 2.6, [(4, TOP + .6), (20, TOP + .6), (45.5, TOP + .6)], al, 168, "tan", "used", 1, .9, -90), roll((-14.5, TOP + 5.6, Z), 1.6, 5.0, 2.6, [(-19, TOP + .6), (-30, TOP + .6), (-45.5, TOP + .6)], al, 168, "ltgreen", "clean", -1, .9, -90)]
    for z in (-70, -10): P += [bar((48.5, TOP - 14, z), (48.5, TOP + 34, z), 1.3, "steel", "rail")]
    P += [bar((48.5, TOP + 34, -72), (48.5, TOP + 34, -8), 1.6, "steel", "rail"), bar((48.5, TOP + 17, -72), (48.5, TOP + 17, -8), 1.1, "steel", "rail")]
    return show(P, c.marks(1.8), (0, -.72, -1), (0, TOP + 12, -20), 2.6, (420, 350), {"used": V(-1, TOP + 12, 50), "clean": V(-15, TOP + 10.5, 66), "rail": V(48.5, TOP + 34, -12), "client": h.at("upperarm01.R") + V(0, 6, 0), "flat": V(-34, TOP + 1, 60)}, heavy=2.4, light=1.2, ss=3.5)
# ---- heels, legs
def lowerleg(p, kind):
    T3 = 0; h = p.h; h.stand(SUPINE); h.place("root", (0, 10.5, -70)); return h
@scene
def heel_ok(): return heels(True)
@scene
def heel_bad(): return heels(False)
def heels(ok):
    c = who("oldF", "skin3", outfit="gown"); c.hem = .40; h = c.h; h.stand(SUPINE); h.place("root", (0, 10.5, -60)); h.fk()
    an = V(-9, 17.5, 16) if ok else V(-9, 10.8, 18); h.leg("R", an, knee=(0, 1, 0), toes=(-.05, 1, .12), sole=(0, -.1, 1)); h.leg("L", an + V(18, 0, 0), knee=(0, 1, 0), toes=(.05, 1, .12), sole=(0, -.1, 1)); kn = h.at("lowerleg01.R")
    P = c.parts() + [box((0, -7, 0), (92, 14, 160), "mattress", "bed", r=2)]
    P.append(pillow((0, 6.6, (kn[2] + an[2]) / 2 - 3), (60, 14.5 if ok else 13, 36), "pillow", rot((1, 0, 0), -2)) if ok else pillow((0, 3.4, an[2] - 5.5), (60, 6.6, 12), "pillow"))
    heel = h.at("foot.R") + V(0, -6, 4); return show(P, [], (1, -.06, 0), (0, 10, -10), 5.2, (450, 250), {"heel": heel, "gap": V(-9, 5, heel[2] + 1), "calf": V(-9, 12, (kn[2] + an[2]) / 2), "ankle": V(-9, 7.5, an[2] - 4), "knee": kn + V(0, 6, 0)}, heavy=2.6)
@scene
def hipleg():
    """Lying on the back, from above: the client's left leg is shorter and turned out."""
    c = supine(who("oldF", "skin1", outfit="gown"), TOP, 0); c.hem = .40; h = c.h; hp = h.at("upperleg01.L"); an = h.at("foot.R"); a = V(13, an[1] + 1, an[2] - 6.5); o = unit((.80, .60, .10)); h.leg("L", a, knee=unit((.85, .6, 0)), toes=unit((.86, .50, .12)), sole=(0, 0, 1)); h.leg("R", h.at("foot.R"), knee=(0, 1, 0), toes=(-.10, 1, .10), sole=(0, 0, 1))
    P = c.parts() + [box((0, TOP - 8, 2), (92, 16, 230), "sheet", "bed", r=3)]; hr, hl = h.at("foot.R") + V(0, 0, 5.5), h.at("foot.L") + V(0, 0, 5.5)
    return show(P, [], (0, -1, 0), (0, TOP, 52), 4.1, (380, 400), {"usual": h.at("lowerleg01.R") + V(0, 6, 0), "out": h.at("foot.L") + V(12, 5, 4), "knee": h.at("lowerleg01.L") + V(3, 5, 0), "hr": hr, "hl": hl}, up=(0, 0, -1), heavy=2.6)
# ======== breathing, airway, emergencies
@scene
def ear():
    """The ear with a clip on the lobe, side view."""
    c = who("man", "skin3", outfit="client", style=None, mood=None); h = c.h; h.stand(); P = h.skin(); c.P = P; ps = skinparts(h, P, "skin3", "head", crease=.22); V0 = P[:13380]; r = h.rest[:13380]; k = h.k
    top = r[:, 1].max(); s = (r[:, 0] > 6.9 * k) & (r[:, 1] > top - 18 * k) & (r[:, 1] < top - 8 * k); lobe = V0[s][np.argmin(V0[s][:, 1])]; c0 = lobe + V(.1, .75, .25)
    hr = [q for q in hair(h, P, "hair4", "clear", "hair")]; cl = [box(c0 + V(1.0, -.1, -.1), (.9, 1.5, 2.0), "white", "clip", r=.3), box(c0 + V(-1.0, -.1, -.1), (.9, 1.5, 2.0), "white", "clip1", r=.3), box(c0 + V(.2, -.5, -1.7), (2.6, 1.6, 1.3), "navy", "clip2", r=.4), disc(c0 + V(1.4, -.05, .25), c0 + V(1.6, -.05, .25), .42, "red", "light"), tube(curve3([c0 + V(.2, -1, -1.9), c0 + V(.6, -3.2, -2.5), c0 + V(1.2, -6, -2.2), c0 + V(2, -13, -2.8)]), .28, "navy", "cable")]
    e = V0[s].mean(0); return show(ps + hr + cl, [], (-1, 0, -.35), e + V(0, -.8, 1.2), 30, (440, 400), {"clip": c0 + V(1.5, 0, .9), "lobe": c0 + V(.3, .95, .9), "upper": V(e[0], V0[s][:, 1].max() - .9, e[2] - .6)}, soft=4, ss=2.5, valley=1.1)
@scene
def nebmask():
    c = seat(who("oldM", "skin3", outfit="gown", mood="calm"), (0, 60, 0), 90, lean=24, thigh=0); h = c.h; h.neck(nod=16); H = h.R["head"]; k = h.k; at = lambda x, y, z: h.P["head"] + H @ (V(x, y, z) - h.head["head"]); r = h.rest[:13380]; hd = r[r[:, 1] > r[:, 1].max() - 23 * k]
    eye = h.head["eye.L"]; mid = (h.head["oris05"][1] + h.head["oris01"][1]) / 2; yt, yb = eye[1] - 1.3 * k, mid - 4.6 * k
    def rim(a):
        x, y = 3.9 * k * np.sin(a), (yt + yb) / 2 + (yt - yb) / 2 * np.cos(a); x *= .62 + .38 * (1 - np.cos(a)) / 2 if np.cos(a) > 0 else 1; d = (hd[:, 0] - x) ** 2 + (hd[:, 1] - y) ** 2 + (hd[:, 2] < h.head["head"][2]) * 99; return V(x, y, hd[np.argsort(d)[:5], 2].mean() + .15)
    ap = V(0, mid + .4 * k, rim(0)[2] + 5.4 * k)
    def mask(u, v): a = 2 * np.pi * u; b = rim(a); q = b * (1 - v) + ap * v; q = q + V(0, 0, 1) * 1.7 * k * np.sin(np.pi * min(1, v * 1.02)) ; c_ = (q - ap) * V(1, 1, 0); return at(*(ap * V(1, 1, 0) + V(0, 0, q[2]) + c_ * (1 + .12 * np.sin(np.pi * v)) if v < .999 else q))
    P = c.parts() + [surface(mask, 61, 14, "clear", "mask", crease=4), tube([at(*rim(a)) for a in np.linspace(0, 2 * np.pi, 41)[:-1]], .38, "clear", "maskrim", closed=True)]
    for s in (1, -1): P.append(tube(curve3([at(*(rim(s * 1.45) * .96 + ap * .04)), at(s * 6.6 * k, mid + 1.6 * k, rim(s * 1.45)[2] - 1.6 * k), at(s * 7.6 * k, mid + 2.0 * k, rim(s * 1.45)[2] - 4.6 * k), at(s * 8.5 * k, mid + 2.6 * k, h.head["head"][2] + 1.0 * k), at(s * 6.6 * k, mid + 4.4 * k, h.head["head"][2] - 7 * k), at(0, mid + 5 * k, h.head["head"][2] - 10.2 * k)]), .42, "green", "strap"))
    p0 = at(*ap); dn = V(0, -1, 0); P += [tube([p0 - V(1, 0, 0) * .5, p0 + V(1.4, -1.5, 0), p0 + V(1.4, -4, 0)], 1.5, "clear", "elbow"), tube([p0 + V(1.4, -4, 0), p0 + V(1.4, -5, 0), p0 + V(1.4, -10, 0), p0 + V(1.4, -12.5, 0)], [2.3, 2.9, 2.9, 1.5], "white", "cup"), disc(p0 + V(1.4, -8.2, 0), p0 + V(1.4, -10.2, 0), 2.94, "gel", "cup"), disc(p0 + V(1.4, -5, 0), p0 + V(1.4, -6, 0), 3.25, "steel", "cuplid")]
    q = p0 + V(1.4, -13.4, 0); P += [tube(curve3([q, q + V(0, -8, 0), q + V(5, -18, 5), q + V(16, -27, 14), q + V(34, -28, 16)]), .65, "clear", "tube"), box((-21, 98, 0), (9, 76, 50), "pillow", "backrest", rot((0, 0, 1), 24), 3)]
    return show(P, c.marks(2.4), (.10, 0, -1), p0 + V(-8, -8, 0), 8.4, (440, 420), {"mask": at(*(rim(2.2) * .6 + ap * .4)), "strap": at(7.6 * k, mid + 2.2 * k, r[:, 2].mean() + 5 * k), "cup": p0 + V(4, -7, 2), "mist": p0 + V(5, 3, 0), "tube": q + V(1.5, -17, 0)}, soft=4)
def bend_over(p, at, yaw, flex):
    p.h.stand(YAW(yaw), (at[0], 0, at[1])); p.h.spine(flex=flex); return p
@scene
def backblow():
    """Back blows: the person leans well forward over the rescuer's arm; the heel of the other hand strikes between the shoulder blades."""
    c = who("oldM", "skin1", outfit="client", mood="open"); h = c.h; h.stand(YAW(-90) @ rot((1, 0, 0), 52)); h.place("root", (0, 88, 0)); h.spine(flex=22); h.neck(nod=-2)
    for d, s in (("L", 1), ("R", -1)): h.leg(d, V(-4 + (3 if d == "L" else -5), 8.4, s * 10), knee=(-1, 0, 0), toes=(-1, 0, s * .12), sole=(0, -1, 0)); h.arm(d, V(h.at("upperarm01." + d)[0] - 4, 52, s * 15), elbow=(1, 0, s * .4), fingers=(-.1, -1, 0), palm=(.2, 0, -s)); h.fingers(d, curl=.22, spread=-3)
    n = who("nurseM", "skin4", outfit="staff"); g = n.h; g.stand(YAW(-102), (25, 0, 17)); g.spine(flex=36, twist=-6); g.neck(nod=10)
    for d, a in (("L", (24, 8.6, 30)), ("R", (40, 8.6, 6))): g.leg(d, V(*a), knee=(-1, 0, 0), toes=(-1, 0, -.1), sole=(0, -1, 0))
    R = h.R["spine02"]; bk = h.P["spine01"] + R @ V(0, 0, -8.6); out = R @ V(0, 0, -1); up = R @ V(0, 1, 0)
    grab(n, "R", bk - out * 3.2, unit(up * .75 + V(0, 0, -.25) + out * .35), -out, elbow=(.5, .9, -.5), curl=.10, thumb=.1, back=2.2, off=2.0)
    ch = h.P["spine03"] + h.R["spine03"] @ V(0, 3, 12.5) + V(0, 0, 4); grab(n, "L", ch, (-.35, .05, -1), unit(out), elbow=(.4, -1, .5), curl=.2, off=2.2, back=8)
    P = c.parts() + n.parts(); t_ = h.P["head"] + h.R["head"] @ (h.head["oris05"] - h.head["head"])
    return show(P, c.marks(2) + n.marks(2), (0, 0, -1), (-4, 83, 0), 2.9, (560, 560), {"hit": bk + out * 3, "chest": (g.at("wrist.L") + g.at("lowerarm01.L")) / 2, "mouth": t_, "head": h.at("head")}, ss=3.2)
def thrust(kind, skin, kneel):
    c = who(kind, skin, outfit="child" if kneel else "client", mood="open"); h = c.h; h.stand(YAW(-90)); h.spine(flex=10); h.neck(nod=4)
    hh = h.rest[:13380, 1].max(); 
    for d, s in (("L", 1), ("R", -1)): h.arm(d, h.at("neck01") + V(-7.5, -4, s * 8) * (hh / 170), elbow=(-.5, -1, s * .9), fingers=(.15, .55, -s * .8), palm=(1, .1, -s * .2)); h.fingers(d, curl=.28, spread=-3, thumb=.1)
    R = h.R["spine05"]; nav = h.P["spine04"] + R @ V(0, 1.5 * hh / 170, 13.2 * hh / 170); n = who("nurseM" if not kneel else "nurseF", "skin4" if not kneel else "skin3", outfit="staff"); g = n.h
    if not kneel:
        g.stand(YAW(-90), (27, 0, -2)); g.spine(flex=20); g.neck(nod=4)
        for d, a in (("L", (27, 8.6, 16)), ("R", (40, 8.6, -20))): g.leg(d, V(*a), knee=(-1, 0, 0), toes=(-1, 0, .1), sole=(0, -1, 0))
    else:
        g.stand(YAW(-90)); g.place("root", (30, 52, 0)); g.spine(flex=16); g.neck(nod=14); L2 = np.linalg.norm(g.head["foot.L"] - g.head["lowerleg01.L"])
        g.leg("L", V(17, 8.6, 17), knee=(-1, .5, .3), toes=(-1, 0, .1), sole=(0, -1, 0)); g.leg("R", V(33 + L2 - 3, 9, -10), knee=(-.4, -1, 0), toes=(.2, -1, 0), sole=(1, .2, 0))
    g.arm("R", nav + V(-1.8, 0, -6.0), elbow=(.3, -.3, -1), fingers=(-.12, 0, 1), palm=(1, 0, .1)); g.fingers("R", curl=.92, thumb=(.7, .6))
    g.arm("L", nav + V(-6.2, -.5, 8.2), elbow=(.3, -.5, 1), fingers=(-.15, .1, -1), palm=(1, 0, -.1)); g.fingers("L", curl=.42, thumb=(.4, .3), spread=-3)
    P = c.parts() + n.parts(); w, sc, cy = (300, 3.0 * .72, 88) if not kneel else (300, 2.16 * 1.22, 70)
    return show(P, c.marks(1.8) + n.marks(1.8), (.62, 0, -.78), (10, cy, 6), sc, (300, 420), {"fist": nav + V(-6, 0, 6), "arrow": nav + V(-9, 0, 6)}, ss=3.6, heavy=2.5, light=1.2)
@scene
def thrust_adult(): return thrust("woman", "skin2", False)
@scene
def thrust_child(): return thrust("child", "skin1", True)
@scene
def cprbed():
    """Compressions in a bed, from the side: shoulders over the hands, arms straight, a board under the back."""
    T3 = 56; c = supine(who("oldM", "skin1", outfit="shorts", closed=True), T3 - .5, 22); h = c.h; h.neck(nod=-6); ch = h.P["spine01"] + V(0, 11.6, 4); n = who("nurseM", "skin4", outfit="staff"); g = n.h; g.stand(YAW(-90), (46, 0, ch[2])); g.spine(flex=44); g.neck(nod=-6); z = ch[2]
    for d, s in (("L", 1), ("R", -1)): g.shoulder(d, 0, 16)
    g.place("spine01", V(ch[0] + 17, T3 + 86, z)); hp = g.at("root")
    for d, s in (("L", 1), ("R", -1)): g.leg(d, V(50, 8.6, z + s * 14), knee=(-1, .1, 0), toes=(-1, 0, s * .1), sole=(0, -1, 0))
    g.arm("L", ch + V(4.5, 2.6, 2.5), elbow=(.4, 0, 1), fingers=(-1, .0, -.25), palm=(0, -1, 0)); g.fingers("L", curl=.05, spread=0); g.arm("R", ch + V(5.0, 5.4, -2.5), elbow=(.4, 0, -1), fingers=(-1, -.05, .25), palm=(0, -1, 0)); g.fingers("R", f2=(16, 40, 20), f3=(16, 40, 20), f4=(16, 40, 20), f5=(16, 40, 20), thumb=.2)
    hd = h.at("head"); P = c.parts() + n.parts() + [box((0, T3 + 1.4, z + 4), (60, 2.6, 62), "orange", "board", r=.6), pillow((0, T3 + 2, hd[2] - 6), (40, 3, 26), "pl", reg="sheet")] + bed(T3, 205, 92, -108)
    return show(P, c.marks(1.6), (1, -.10, 0), (0, 100, z + 12), 3.05, (520, 440), {"hands": ch + V(0, 3, 0), "board": V(-30, T3 + 1.4, z + 32), "mat": V(-46, T3 - 8, z + 52), "arm": (g.at("lowerarm01.L") + g.at("wrist.L")) / 2, "sh": g.at("upperarm01.L"), "chest": ch + V(-6, 1, 22)}, ss=3.2)
def lying_head(tilt, **k):
    c = who("woman", "skin2", outfit="client", closed=True, mood="open"); h = c.h; h.stand(SUPINE); h.place("root", (0, 10.5, 70)); h.neck(nod=-tilt); return c
def sprayer():
    """Nasal spray: the tip at the origin, pointing up; finger rests along x."""
    return [tube([(0, -3.6, 0), (0, -1.2, 0), (0, 0, 0)], [1.0, .75, .5], "white", "noz"), disc((0, -4.4, 0), (0, -3.6, 0), 1.3, "white", "noz"), box((0, -4.7, 0), (5.6, .8, 2.0), "white", "rest", r=.35), disc((0, -7.4, 0), (0, -5.0, 0), 1.15, "white", "body"), disc((0, -8.8, 0), (0, -7.4, 0), .8, "red", "plunger")]
def move(ps, R, t): return [Part(p.v @ R.T + t, p.t, list(p.reg), p.obj, p.n @ R.T, p.crease, p.shade) for p in ps]
def sprayhand(skin="skin2"):
    """The device and the hand that holds it, in the device's own frame: thumb under the plunger, first two fingers over the rests."""
    n = who("nurseM", skin, gloves=True, mood=None, style=None, outfit=None); g = n.h; g.stand(); w = V(-20, 130, 34); g.arm("R", w, elbow=(-.6, -1, 0), fingers=(0, 1, 0), palm=(0, 0, 1))
    g.fingers("R", f2=(24, 58, 24), f3=(24, 62, 26), f4=(80, 92, 40), f5=(84, 96, 44), spread=9, f1=(34, 30, 34)); a, _ = hands(n, "R", gloves=True, start=1.45)
    tip = lambda i: g.P[f"finger{i}-3.R"] * .5 + .5 * (g.P[f"finger{i}-3.R"] + g.R[f"finger{i}-3.R"] @ (g.tail[f"finger{i}-3.R"] - g.head[f"finger{i}-3.R"])); m = (tip(2) + tip(3)) / 2; th = tip(1)
    d = unit(m + V(0, .6, -.6) - th); s = unit((tip(3) - tip(2)) - d * ((tip(3) - tip(2)) @ d)); Fr = np.stack([s, d, np.cross(s, d)], 1); o = th + d * (8.8 + .75); return sprayer() + move(a, Fr.T, -Fr.T @ o)
NALV = (.9, -.15, -.55)
@scene
def nal1():
    ps = sprayhand(); return show(ps, [], NALV, (0, -6, 0), 14, (290, 300), {"plunger": (0, -8.6, 1), "rest": (2.6, -4.6, 1), "noz": (0, -1, .6)}, soft=3)
def nalhead(ps_, out):
    c = who("woman", "skin3", outfit="client", closed=True, mood=None); h = c.h; h.stand(SUPINE); h.place("root", (0, 12, 70)); h.neck(nod=-26); H = h.R["head"]; k = h.k; f = h.rest[:13380]; top = f[:, 1].max(); nose = f[(f[:, 1] > top - 17 * k) & (f[:, 1] < top - 10 * k)]; nt = nose[np.argmax(nose[:, 2])]
    nos = h.P["head"] + H @ (V(-.75 * k, nt[1] - 1.1 * k, nt[2] - 1.5 * k) - h.head["head"]); d = unit(H @ V(0, 1, -.42)); s = unit(np.cross(d, H @ V(1, 0, 0))); X = H @ V(1, 0, 0); X = unit(X - d * (X @ d)); Fr = np.stack([X, d, np.cross(X, d)], 1)
    P = c.parts() + move(ps_, Fr, nos - d * out) + [box((0, -8, 0), (120, 16, 260), "sheet", "bed"), pillow(h.at("neck02") + V(0, -10.5, 4), (46, 8, 22), "roll")]; return show(P, c.marks(2.0), (1, -.12, 0), nos + V(0, -4, 6), 8.6, (290, 300), {"nose": nos, "plunger": nos - d * (8.8 + out), "push": nos - d * (13 + out)}, soft=3.5)
@scene
def nal2(): return nalhead(sprayhand(), 1.2)
@scene
def nal3(): return nalhead(sprayhand(), -1.2)
# ---- birth: the uterus (20.11)
@scene
def fundus():
    """After a birth, from the side: one hand just above the pubic bone, the other at the top of the uterus."""
    c = who("woman", "skin3", outfit="belly", mood=None); h = c.h; supine(c, 1.5, 0, arms=False)
    for d, s in (("L", 1), ("R", -1)): h.arm(d, h.at("upperarm01." + d) + V(s * 9, -2, -50), elbow=(s, 0, 0), fingers=(0, 0, -1), palm=(0, 1, 0)); hp = h.at("upperleg01." + d); h.leg(d, hp + V(s * 2, -9.5, 44), knee=(0, 1, 0), toes=(0, -.1, 1), sole=(0, -1, 0))
    rz = h.at("root")[2]; V0 = h.skin()[:13380]; ht = lambda z: V0[(np.abs(V0[:, 2] - z) < 1.5) & (np.abs(V0[:, 0]) < 3), 1].max(); zp, zf = rz + 3.5, rz - 17.5; pub, fun = V(0, ht(zp), zp), V(0, ht(zf), zf)
    n = who("nurseF", "skin4", gloves=True, mood=None, outfit="staff", style=None); g = n.h; g.stand(YAW(-90), (48, -72, rz - 6)); g.spine(flex=34)
    grab(n, "L", pub + V(0, .6, -1.5), (-.96, -.12, -.1), unit((0, -.75, -.62)), elbow=(.6, .5, 1), curl=.10, thumb=.1, back=5.5, off=1.8); grab(n, "R", fun + V(0, 1.2, 0), (-.92, -.2, .25), unit((0, -.85, .5)), elbow=(.6, .5, -1), curl=.24, thumb=.2, back=5.5, off=1.8)
    a, _ = hands(n, "LR", gloves=True, start=.6); P = c.parts() + a + [box((0, -7, 0), (90, 14, 220), "mattress", "bed", r=2)]
    return show(P, [], (1, -.22, 0), (0, 19, rz - 5), 6.0, (560, 330), {"pub": pub, "fun": fun, "uter": V(0, 10, rz - 6), "low": g.at("wrist.L") + V(-3, 2, 0), "up": g.at("wrist.R") + V(-3, 2, 0), "ub": V(0, 3, rz - 6)}, soft=4)
# ---- skin, patches, pads
@scene
def patchback():
    c = who("man", "skin3", outfit="shorts", mood=None); h = c.h; h.stand(); arms_down(h, 16, 0); P = c.parts(); q = h.q["body"]; s = h.at("spine01"); ps = []
    for x, f, o, k in ((-9, "ecru", "new", 1), (9, "skin2", "old", 0)):
        at = drape(c.P, q[(h.rest[q].mean(1)[:, 2] < h.head["spine02"][2]) & (np.abs(h.rest[q].mean(1)[:, 0]) < 17)], V(s[0] + x, s[1] + 3.5, s[2] - 10), (0, .1, -1), (0, 1, 0), 8, 8); ps.append(patch(at, 6.4, 6.4, f, o, 1.2, .1))
        if k: n0 = at(0, 0)[0]
        else: o0 = at(0, 0)[0]
    return show(P + ps, [], (0, 0, 1), s + V(0, -1, 0), 4.3, (206, 190), {"new": n0, "old": o0}, ss=4, heavy=2.4, light=1.2)
@scene
def patchpress():
    c = who("man", "skin3", outfit="shorts", mood=None); h = c.h; h.stand(); arms_down(h, 16, 0); P = c.parts(); q = h.q["body"]; s = h.at("spine01"); at = drape(c.P, q[(h.rest[q].mean(1)[:, 2] < h.head["spine02"][2]) & (np.abs(h.rest[q].mean(1)[:, 0]) < 17)], V(s[0] - 9, s[1] + 3.5, s[2] - 10), (0, .1, -1), (0, 1, 0), 8, 8); P.append(patch(at, 6.4, 6.4, "ecru", "new", 1.2, .1))
    n = who("nurseF", "skin2", gloves=True, mood=None, style=None, outfit=None); g = n.h; g.stand(YAW(38), (-44, -8, -40)); p = at(0, 0)[0]; grab(n, "R", p + V(0, -.5, -.8), (.35, .9, .1), (0, .1, 1), elbow=(-.5, -1, -.3), curl=.06, thumb=.1, back=8, off=1.5); a, _ = hands(n, "R", gloves=True, start=.6)
    return show(P + a, [], (.25, 0, 1), p + V(1, -2, 0), 7.2, (206, 190), {"p": p}, ss=4, heavy=2.4, light=1.2)
def chestpad(lift):
    c = who("man", "skin4", outfit="shorts", mood=None, style=None); h = c.h; h.stand(SUPINE); h.place("root", (0, 10, 0)); arms_down(h, 18, 0); P = c.parts(); q = h.q["body"]; s = h.at("spine02"); rq = h.rest[q].mean(1); at = drape(c.P, q[(rq[:, 2] > h.head["spine02"][2]) & (np.abs(rq[:, 0]) < 20)], V(8, s[1] + 11, s[2] - 6), (.25, 1, 0), (0, 0, -1), 9, 13)
    w, l = 9, 13; hgt = (lambda y: 4.2 * np.clip((-y - 1.0) / 5.5, 0, 1) ** 1.7) if lift else (lambda y: y * 0); f = lambda e, r_: surface(lambda u, v: at((2 * u - 1) * w / 2 * (1 if abs(2 * v - 1) < .8 else 1 - (abs(2 * v - 1) - .8) * .5), (2 * v - 1) * l / 2, e)[0] + V(.25, 1, 0) * hgt(np.array((2 * v - 1) * l / 2)), 10, 40, r_, "pad" + r_, crease=1)
    P += [f(.25, "gel"), f(.75, "white")]; return c, P, at, hgt
@scene
def padflat():
    c, P, at, _ = chestpad(False); p = at(0, 0, .75)[0]; n = who("nurseM", "skin2", gloves=True, mood=None, style=None, outfit=None); g = n.h; g.stand(YAW(-90), (62, -62, p[2])); g.spine(flex=30); grab(n, "R", p + V(0, .1, .6), (-.95, -.05, .3), (-.1, -1, 0), elbow=(.8, .6, -.4), curl=.04, thumb=.05, back=7.5, off=1.45, spread=0)
    a, _ = hands(n, "R", gloves=True, start=.8); return show(P + a, [], (1, -.30, 0), p + V(0, 1, 0), 11, (448, 250), {"pad": at(0, 5, .8)[0], "edge": at(0, -6, .8)[0], "chest": p + V(0, -9, 0)}, soft=4)
@scene
def padgap():
    c, P, at, hg = chestpad(True); p = at(0, 0, .75)[0]; hairs = []
    rng = np.random.default_rng(4); hairs = [(np.array([at(x, y, u)[0] + V(0, 0, w) for u, w in ((-.2, 0), (.9, .25), (1.6, .8))]), "#1A1210", 1.6, 9) for x, y in zip(rng.uniform(-4, 4, 9), np.linspace(-6.4, -3.6, 9))]
    return show(P, hairs, (1, -.30, 0), p + V(0, 1, 0), 11, (448, 250), {"edge": at(0, -6.2, .8)[0] + V(0, 4.0, 0), "gap": at(-3, -5.6, 1.2)[0], "chest": p + V(0, -9, 0)}, soft=4)
@scene
def bodyfront():
    """Standing, palms forward: the body outline of 5.4 and 6.3."""
    c = who("man", "skin2", outfit="shorts"); h = c.h; h.stand(); legs_down(h, 10)
    for d, s in (("L", 1), ("R", -1)): sh = h.at("upperarm01." + d); h.arm(d, sh + V(s * 21, -47, 3), elbow=(s * .2, 0, -1), fingers=(s * .25, -1, .05), palm=(0, 0, 1)); h.fingers(d, curl=.12, spread=-2, thumb=0)
    P = c.parts(); [setattr(q, "shade", False) for q in P if "shirt" in [str(r) for r in q.reg]]; at = {"temporal": h.at("head") + V(6.6, 8, 5), "carotid": h.at("neck02") + V(3.0, 1.5, 5), "apical": h.at("spine01") + V(9, -2, 10), "brachial": h.at("lowerarm01.R") + V(2.4, .5, 3), "radial": h.at("wrist.R") + V(-1.6, 3, 2), "femoral": h.at("upperleg01.L") + V(-1, -3, 9), "popliteal": h.at("lowerleg01.R") + V(0, 0, 5), "tibial": h.at("foot.L") + V(-3.4, -1, 0), "pedis": h.at("foot.L") + V(1, -2.5, 10)}
    at.update(top=h.at("head") + V(0, 15, 0), face=h.at("head") + V(-3, 5, 9), chest=h.at("spine01") + V(4, 2, 10), belly=h.at("spine04") + V(0, 0, 10), arm=h.at("lowerarm01.L"), leg=h.at("lowerleg02.R") + V(0, 0, 5), brain=h.at("head") + V(3, 12, 6), neck=h.at("neck02") + V(-3, 0, 5)); return show(P, c.marks(1.8), (0, 0, -1), (0, 88, 0), 3.5, (460, 650), at, ss=3)
def facefront(mood):
    c = who("oldM", "skin3", mood=mood); h = c.h; h.stand(); P = c.parts(); k = h.k; m = (h.head["oris05"][1] + h.head["oris01"][1]) / 2 - h.head["head"][1]; hd = h.at("head")
    return show(P, c.marks(3.2), (0, 0, -1), hd + V(0, 3, 0), 12.5, (330, 350), {"low": hd + V(2.7 * k, m - 1.0 * k, 9), "high": hd + V(-2.9 * k, m + .9 * k, 9), "cheek": hd + V(4, m + 2, 9)}, soft=5)
@scene
def droop_rest(): return facefront("droop")
@scene
def droop_smile(): return facefront("droopsmile")
# ---- compression sleeve and stocking
def lowerlegs(p): return (p.h.rest[p.h.q["body"]].mean(1)[:, 1] < p.h.head["lowerleg01.L"][1] + 6) & (p.h.rest[p.h.q["body"]].mean(1)[:, 0] < 0)
def sleeve(kind):
    """The client's right lower leg from the front, with the sleeve too tight, right or too loose."""
    c = who("man", "skin3", outfit="bare", mood=None, style=None); h = c.h; h.stand(); legs_down(h, 10); P0 = h.skin(); kn, an = h.at("lowerleg01.R"), h.at("foot.R"); q = h.q["body"][lowerlegs(c)]; sel = np.unique(q); P0 = P0.copy(); a0, a1 = an * .80 + kn * .20, an * .13 + kn * .87; u_, ix = np.unique(q, return_inverse=True); vf, _q = subdivide(P0[u_], ix.reshape(q.shape)); f = girth(vf, slice(None), a0, a1, side=(0, 0, 1)); A = unit(a1 - a0); L = np.linalg.norm(a1 - a0)
    if kind == "tight":
        d = P0[sel] - a0; u = d @ A / L; ax = a0 + np.outer(d @ A, A); w = .5 * (np.tanh((u - .02) * 22) - np.tanh((u - .98) * 22)); bump = .10 * (np.exp(-((u + .05) / .05) ** 2) + np.exp(-((u - 1.05) / .05) ** 2)); P0[sel] = ax + (P0[sel] - ax) * (1 - .17 * w + bump)[:, None]
    u_, ix = np.unique(q, return_inverse=True); v, qq = subdivide(P0[u_], ix.reshape(q.shape)); leg = Part(v, tri(qq), "skin3", "leg", None, .8)
    gap = {"tight": lambda u: 0.45, "right": lambda u: .55, "loose": lambda u: 3.1}[kind]; k = .83 if kind == "tight" else 1.0; fl = lambda u, a: (1.5 * np.clip((u - .72) / .28, 0, 1) ** 1.5 * max(0, np.cos(a - .9)) if kind == "right" else 0)
    S = lambda u, w: f(u, 2 * np.pi * w - np.pi, gap(u) + fl(u, 2 * np.pi * w - np.pi) + .35 * abs(np.sin(u * 3 * np.pi)) ** .5, k); ps = [leg, surface(S, 70, 61, "clear", "sleeve", crease=.5)]; ps[-1].shade = False
    ps += [tube([f(u, a, gap(u) + fl(u, a) + .1, k) for a in np.linspace(-np.pi, np.pi, 61)[:-1]], .28, "clear", "sleeve", closed=True) for u in (0, .333, .667, 1)]; at = {"top": f(1, 0, 1), "bot": f(0, 0, 1), "side": f(.5, -1.5, 1)}
    if kind == "right":
        n = who("nurseF", "skin1", mood=None, style=None, outfit=None); g = n.h; g.stand(YAW(180), (2, -52, 46)); tip = f(.80, .8, 1.0); d = unit(V(-.30, -.94, -.10)); side = unit(f(.9, .8, 1) - (a0 + (a1 - a0) * .9)); pl = unit(-side - d * (-side @ d))
        for i in (1, 2): g.arm("R", tip - d * 17 if i == 1 else g.at("wrist.R") + tip - m_, elbow=(1, .3, .6), fingers=d, palm=pl); g.fingers("R", f2=(6, 8, 6), f3=(6, 8, 6), f4=(70, 88, 45), f5=(74, 90, 45), thumb=(.7, .6), spread=-4); m_ = sum(g.P[f"finger{j}-3.R"] + g.R[f"finger{j}-3.R"] @ (g.tail[f"finger{j}-3.R"] - g.head[f"finger{j}-3.R"]) for j in (2, 3)) / 2
        a, m = hands(n, "R", start=.7); ps += a; at["fingers"] = g.P["finger2-1.R"]; at.update({f"k{j}": g.P[f"finger{j}-1.R"] for j in (2, 3)}); at.update({f"t{j}": g.P[f"finger{j}-3.R"] + g.R[f"finger{j}-3.R"] @ (g.tail[f"finger{j}-3.R"] - g.head[f"finger{j}-3.R"]) for j in (2, 3)})
    else: m = []
    return show(ps, m, (.0, 0, -1), (kn + an) / 2 + V(1.5, 0, 0), 6.3, (290, 290), at, heavy=2.6, ss=3.2)
@scene
def sleeve_tight(): return sleeve("tight")
@scene
def sleeve_right(): return sleeve("right")
@scene
def sleeve_loose(): return sleeve("loose")
def stockleg(top, off=.25, fold=None):
    """The client's right leg, straight out to the side, with a stocking up to a height (share of knee height)."""
    c = who("oldF", "skin2", outfit="bare", mood=None, style=None); h = c.h; h.stand(rot((1, 0, 0), -90)); h.place("root", (0, 40, 0)); legs_down(h, 8); P0 = h.skin(); r = h.rest; q = h.q["body"]; rq = r[q].mean(1); ky = h.head["lowerleg01.L"][1]; q = q[(rq[:, 1] < ky + 14) & (rq[:, 0] < 0)]
    u_, ix = np.unique(q, return_inverse=True); qq = ix.reshape(q.shape); v, q2 = subdivide(P0[u_], qq); ps = [Part(v, tri(q2), "skin2", "leg", None, .6)]; return c, P0, u_, qq, ky, ps
def stocking(P0, rest, u_, qq, lo, hi, off, reg, obj, sm=26):
    from body import _smooth
    v = _smooth(P0[u_], qq, sm); v, q2 = subdivide(v, qq); r, _ = subdivide(rest[u_], qq); n = normals(v, tri(q2)); v = v + n * off; v, t, (n, r) = clip(v, tri(q2), hi - r[:, 1], n, r)
    if lo > 0: v, t, (n, r) = clip(v, t, r[:, 1] - lo, n, r)
    return Part(v, t, reg, obj, n, .8)
LEGV = (1, -.28, 0)
@scene
def stock3():
    """Foot in: the stocking is over the foot and heel, the leg part still folded back; two hands hold the fold."""
    c, P0, u_, qq, ky, ps = stockleg(0); h = c.h; ah = h.head["foot.R"][1]; ps += [stocking(P0, h.rest, u_, qq, 0, ah + 1.5, .55, "stock", "st"), stocking(P0, h.rest, u_, qq, ah * .45, ah + 2.2, 1.15, "stockin", "fold")]
    an = h.at("foot.R"); n = who("nurseM", "skin4", mood=None, style=None, outfit=None); g = n.h; g.stand(YAW(180), (an[0], -62, an[2] + 52)); g.spine(flex=20)
    for d, s in (("L", -1), ("R", 1)): pass
    grab(n, "R", an + V(-5.2, 2, 1), (-.1, .25, -.95), (1, 0, 0), elbow=(-.6, -1, 0), curl=.30, thumb=.35, back=7, off=1.2); a, m = hands(n, "R", start=.8)
    return show(ps + a, m, LEGV, an + V(0, 5, -5), 5.6, (440, 170), {"heel": an + V(-3, -5, 2), "fold": an + V(-4, 5, -2)}, ss=3.2)
@scene
def stock4():
    c, P0, u_, qq, ky, ps = stockleg(0); h = c.h; hi = ky * .80; ps += [stocking(P0, h.rest, u_, qq, 0, hi, .45, "stock", "st"), stocking(P0, h.rest, u_, qq, hi - 2.6, hi, .75, "stock", "st")]; an, kn = h.at("foot.R"), h.at("lowerleg01.R"); e = an + (kn - an) * .74; n = who("nurseM", "skin4", mood=None, style=None, outfit=None); g = n.h; g.stand(YAW(-90), (an[0] + 44, -62, e[2] + 4)); g.spine(flex=34)
    for d, z in (("L", -8), ("R", 8)): grab(n, d, e + V(0, 6.2, z), (-.92, -.40, 0), (-.30, -1, 0), elbow=(.4, .8, -z), curl=.34, thumb=.35, back=6, off=1.4)
    a, m = hands(n, "LR", start=.1)
    return show(ps + a, m, LEGV, an * .55 + kn * .45 + V(0, 4, 4), 5.0, (440, 170), {"heel": an + V(-3, -5, 2), "up": e + V(0, 12, 6), "up2": e + V(0, 12, -12)}, ss=3.2)
def handin(): 
    n = who("nurseM", "skin4", mood=None, style=None, outfit=None); g = n.h; g.stand(YAW(0), (-6, -27, -45)); w = V(-12, 110, 6); g.arm("R", w, elbow=(-.3, -1, 0), fingers=(0, -.10, 1), palm=(.2, -1, 0)); g.fingers("R", curl=(.40, .42, .46, .5), thumb=(.75, .35), spread=-3); a, m = hands(n, "R", start=.7); return g, w, a, m
def legtube(pts, r, reg, obj): return tube(curve3(pts, 10), np.interp(np.linspace(0, 1, (len(pts) - 1) * 10 + 1), np.linspace(0, 1, len(r)), r), reg, obj, 26, dome=True)
@scene
def stock1():
    """The hand is inside the stocking and pinches the heel; the stocking is drawn see-through."""
    g, w, a, m = handin(); hl = w + V(0, -5.5, 15.5); s1 = show(a, m, (1, -.05, 0), w + V(0, 0, 4), 5.6, (440, 170), {"heel": hl + V(0, -1.4, 1), "pinch": hl})
    st = [legtube([w + V(0, 0, -24), w + V(0, 0, -8), w + V(0, 0, 6), w + V(0, -1, 14)], [6.6, 6.2, 5.8, 6.0], "stock", "s"), legtube([w + V(0, -1, 13), w + V(0, -4, 17), w + V(0, 3, 22), w + V(0, 12, 27), w + V(0, 17, 30)], [6.0, 6.2, 5.0, 4.4, 3.8], "stock", "s")]
    s2 = show(st, [], (1, -.05, 0), w + V(0, 2.2, 4), 5.6, (440, 170), {}); return s1[0] + '<g opacity="0.62">' + s2[0] + "</g>", s1[1]
@scene
def stock2():
    """The leg part is pulled back over itself as far as the heel; the foot part stays inside."""
    g, w, a, m = handin(); st = [legtube([w + V(0, -1, 10), w + V(0, -4, 16), w + V(0, 3, 22), w + V(0, 12, 27), w + V(0, 17, 30)], [5.9, 6.2, 5.0, 4.4, 3.8], "stock", "s"), tube(curve3([w + V(0, -.6, 3), w + V(0, -1, 9), w + V(0, -2.5, 14), w + V(0, 1, 19.5)], 10), np.interp(np.linspace(0, 1, 31), [0, .5, 1], [6.6, 7.0, 6.2]), "stockin", "cuff", 26, dome=False), ring(w + V(0, -.6, 3), 6.4, .55, (0, .05, 1), "stockin", "cuff")]
    return show(a + st, m, (1, -.05, 0), w + V(0, 0, 4), 5.6, (440, 170), {"cuff": w + V(0, 5, 6), "foot": w + V(0, 10, 26), "heel": w + V(0, -9, 16)})
# ---- getting up after abdominal surgery (17.20)
def mattress(T_, hob=0): return [box((0, T_ - 7, 10), (92, 14, 205), "mattress", "bed", r=3), box((0, T_ - 17, 10), (86, 6, 200), "steel", "bedf")]
GV = (1, -.20, .0)
def getup(k):
    T_ = 60; c = who("woman", "skin2", outfit="client"); c.shoes = False; h = c.h; P = mattress(T_)
    if k == 1:
        supine(c, T_, 4, x=-8, arms=False)
        for d, s in (("L", 1), ("R", -1)): hp = h.at("upperleg01." + d); h.leg(d, hp + V(s * 1, -3, 40), knee=(0, 1, 0), toes=(0, -.1, 1), sole=(0, -1, 0)); 
        b = h.at("spine04") + V(0, 13.5, 4); P.append(pillow(b + V(0, 3.0, 0), (34, 9, 24), "splint", reg="yellow"))
        for d, s in (("L", 1), ("R", -1)): h.arm(d, b + V(s * 9, 7.6, -3), elbow=(s, -.3, 0), fingers=(-s, -.05, .25), palm=(0, -1, 0)); h.fingers(d, curl=.15, spread=-3)
    if k == 2:
        rolled(c, 84, 4, -14, hip=18, bend=62, nod=6, top=T_); b = h.at("spine04") + V(-14, -1, 4); P.append(pillow(b, (9, 30, 24), "splint", reg="yellow"))
        h.arm("L", b + V(-6, 3, -2), elbow=(.2, 1, 0), fingers=(-.3, -.6, .7), palm=(1, -.3, 0)); h.fingers("L", curl=.2, spread=-3); h.arm("R", h.at("upperarm01.R") + V(-24, 1, -16), elbow=(-.8, 0, .6), fingers=(.1, 0, -1), palm=(0, -1, 0)); h.fingers("R", curl=.15)
    if k == 3:
        h.stand(rot((1, 0, 0), -36) @ YAW(-90)); h.place("root", (-30, T_ + 12, 18)); h.spine(side=-10)
        for d, s in (("L", 1), ("R", -1)): hp = h.at("upperleg01." + d); kn = hp + V(-36, 1, 9 + 3 * s); h.leg(d, kn + V(-6, -35, 8), knee=(-1, .5, .2), toes=(-1, -.1, .15), sole=(0, -1, 0))
        sr, sl = h.at("upperarm01.R"), h.at("upperarm01.L"); h.arm("R", V(sr[0] - 10, T_ + 5, sr[2] - 8), elbow=(.6, 0, -1), fingers=(-.7, -.1, -.5), palm=(0, -1, 0)); h.fingers("R", curl=.1, spread=2); h.arm("L", V(sl[0] - 18, T_ + 5, 0), elbow=(.4, .3, 1), fingers=(-.3, -.1, -.9), palm=(0, -1, 0)); h.fingers("L", curl=.1, spread=2)
    hd = h.at("head"); P = c.parts() + P
    if k < 3: P.append(pillow(V(hd[0], T_ + 4.5, hd[2] - 5), (48, 10, 32), "pillow"))
    else: P.append(pillow((-6, T_ + 5, -78), (56, 11, 34), "pillow"))
    return show(P, c.marks(1.6), GV, (0, T_ + 22, 4), 1.50, (296, 210), {"head": hd + V(0, 12, 0), "feet": h.at("foot.L"), "hand": h.at("wrist.R")}, ss=4.5, heavy=2.1, light=1.1)
@scene
def getup1(): return getup(1)
@scene
def getup2(): return getup(2)
@scene
def getup3(): return getup(3)
# ---- bleeding that collects under the client (17.9)
def bleed(show_it):
    c = who("oldM", "skin1", outfit="belly", mood=None); h = c.h; supine(c, 3, 0, arms=False); 
    for d, s in (("L", 1), ("R", -1)): h.arm(d, h.at("spine02") + V(s * 10, 13, 0), elbow=(s, 0, .4), fingers=(-s, 0, -.2), palm=(0, -1, 0))
    P = c.parts(); q = h.q["body"]; rq = h.rest[q].mean(1); z0 = h.at("spine04")[2] + 1; V0 = c.P[:13380]; y0 = V0[np.abs(V0[:, 2] - z0) < 3][:, 1].max(); at = drape(c.P, q[(rq[:, 2] > 0) & (np.abs(rq[:, 0]) < 14)], V(0, y0, z0), (0, 1, 0), (0, 0, -1), 14, 15); P += [patch(at, 11, 15, "white", "dressing", 1.2, 1.3)]
    f = girth(c.P, np.unique(q[(np.abs(rq[:, 0]) < 22) & (rq[:, 1] > h.head["upperleg01.L"][1] - 4)]), V(0, 11, z0 - 16), V(0, 11, z0 + 16), side=(0, 1, 0), m=30); an = {"dressing": at(0, 0, 1.4)[0]}; sg = np.sign((f(.5, 1.0) - f(.5, -1.0))[0]); lft = -1 if sg > 0 else 1        # the side nearest the viewer (-x)
    if show_it:
        w = lambda u: 1.6 + 2.2 * u ** 2; P.append(surface(lambda u, v: f(.5 + (2 * v - 1) * w(u) / 32 + .02 * np.sin(5 * u), lft * (.16 + u * 2.0), .35), 30, 7, "blood", "trail", crease=3)); xe = f(.5, lft * 2.1)[0]
        P.append(surface(lambda u, v: V(xe + 6 - (22 * u - 4) , .55, z0 + (2 * v - 1) * 17 * np.sqrt(max(0, 1 - (2 * u - 1) ** 2)) * (1 + .12 * np.sin(6 * u + 3 * v))), 30, 16, "blood", "pool", crease=3)); n = who("nurseF", "skin4", gloves=True, mood=None, style=None, outfit=None); g = n.h; g.stand(YAW(90), (-66, -98, z0 + 52)); g.spine(flex=26)
        grab(n, "L", V(xe + 1, 2.2, z0 + 9), (.78, -.03, -.62), (0, 1, 0), elbow=(-.4, 0, 1), curl=.05, thumb=.1, back=7, off=1.0); a, _ = hands(n, "L", gloves=True, start=.55); P += a; an["glove"] = g.at("wrist.L") + V(0, 3, 0); an["trail"] = f(.5, lft * 1.15, .5); an["pool"] = V(xe - 12, .6, z0 - 6)
    P += [box((0, -7, 0), (110, 14, 240), "sheet", "bed")]
    return show(P, [], (1, -.42, 0), (-4, 15, z0 + 4), 4.7, (440, 250), an, soft=4)
@scene
def bleed1(): return bleed(False)
@scene
def bleed2(): return bleed(True)
# ---- mitred corner (4.34)
def corner(k):
    """One corner of the mattress. Top at y=0; the side faces +x at x=0, the foot faces +z at z=0."""
    TH, D, Q = 16., 30., 40.; e = .35
    def poly(pts, reg="sheet", obj="sheet"): p = np.array(pts, float); n = len(p); return Part(p, [(0, i, i + 1) for i in range(1, n - 1)] , reg, obj, None, .2, False)
    P = [box((-60, -TH / 2, -75), (120, TH, 150), "mattress", "mat", r=1.0), box((-60, -TH - 5, -75), (116, 8, 146), "steel", "frame")]
    P.append(poly([(-120, e, -150), (0, e, -150), (0, e, 0), (-120, e, 0)])); P.append(poly([(-120, e, e), (e, e, e), (e, -TH, e), (-120, -TH, e)], obj="foot")); X = e
    if k == 1: P.append(poly([(X, e, -150), (X, -D, -150), (X + 2, -D, -Q), (X + 5, -D - 1, 7), (X, e, 0)], obj="side"))
    else:
        P.append(poly([(X, e, -150), (X, -D, -150), (X + 1, -D, -Q), (X, e, -Q)], obj="side"))
        if k in (2, 3): P.append(poly([(0, 1.0, 0), (0, 1.0, -Q), (-Q * .86, 1.6, -Q * .95)], "ecru", "flap"))
        if k == 2: P.append(poly([(X, e, 0), (X, e, -Q), (X + 1, -TH * .6, -Q * .60), (X + 2, -D, -2)], "ecru", "hang"))
        if k == 3: P.append(poly([(X, e, 0), (X, e, -Q), (X, -TH * .55, -Q * .62), (X, -TH, -Q * .34), (X, -TH, 0)], "ecru", "hang"))
        if k == 4: P.append(poly([(X, e, 0), (X, e, -Q), (X, -TH, -Q), (X, -TH, -Q * .42)], "ecru", "flap")); P.append(poly([(X - .1, e, 0), (X - .1, -TH, -Q * .42), (X - .1, -TH, 0)], "sheet", "under"));
    if k == 4: P = [p for p in P if p.obj != "side"] + [poly([(X, e, -150), (X, -TH, -150), (X, -TH, -Q), (X, e, -Q)], obj="side")]
    return show(P, [], (-.72, -.55, -.62), (-9, -10, -22), 2.9, (296, 230), {"lift": (-Q * .86, 1.6, -Q * .95), "e1": (X + 1, -D, -Q), "hang": (X + 1, -TH * .8, -6), "fold": (X, -TH * .5, -Q * .25), "corner": (0, 1, 0)}, ss=4, shade=.10)
@scene
def corner1(): return corner(1)
@scene
def corner2(): return corner(2)
@scene
def corner3(): return corner(3)
@scene
def corner4(): return corner(4)
# ---- the pelvis cut down the middle (9.35 and 12.30)
def midcut(v, q, x0=.15):
    """The outline of the body where the plane x = x0 cuts it: a closed list of (z, y)."""
    from collections import defaultdict
    g = defaultdict(list)
    for f in q:
        p = v[f]; s = []
        for i in range(4):
            a, b = p[i], p[(i + 1) % 4]
            if (a[0] - x0) * (b[0] - x0) < 0: s.append(tuple(np.round(a + (b - a) * (x0 - a[0]) / (b[0] - a[0]), 3)[[2, 1]]))
        if len(s) == 2: g[s[0]].append(s[1]); g[s[1]].append(s[0])
    best = []; used = set()
    for s in list(g):
        if s in used: continue
        c = [s]; used.add(s)
        while True:
            n = [k for k in g[c[-1]] if k not in used]
            if not n: break
            c.append(n[0]); used.add(n[0])
        if len(c) > len(best): best = c
    return np.array(best)
@scene
def pelvis():
    """Client on the back, head to the left, knees bent. The near half is taken away, and the organs are drawn on the cut in their usual places."""
    c = who("woman", "skin2", outfit="bare", mood=None, style=None); h = c.h; supine(c, 0, 0, arms=False); hp = h.at("upperleg01.L"); h.leg("L", hp + V(3, -7.5, 34), knee=(0, 1, 0), toes=(0, -.1, 1), sole=(0, -1, 0)); arms_away = [h.arm(d, h.at("upperarm01." + d) + V(s * 30, -4, -40), elbow=(s, 0, 0), fingers=(0, 0, -1), palm=(0, 1, 0)) for d, s in (("L", 1), ("R", -1))]
    v = h.skin(); q = h.q["body"]; cut = midcut(v, q); rz = h.at("root")[2]; far = []
    qt = q[v[q].mean(1)[:, 0] > .1]; u, ix = np.unique(qt, return_inverse=True); vv, qq = subdivide(v[u], ix.reshape(qt.shape)); far = [Part(vv, tri(qq), "skin2", "body", None, .8)]
    cam = Cam((1, 0, 0), (0, 20.5, rz + 4), 11.0, (540, 330), (0, 1, 0), 3.0); bg = draw(far + [box((20, 3.5, rz), (40, 13, 200), "mattress", "bed", r=1)], cam, heavy=2.2, light=1.2)
    X = lambda z, y: cam.xy(V(0, y, rz + z)); P = lambda pts, close=False: _smooth_path([X(*k) for k in pts], close)
    cp = [X(z - rz, y) for z, y in cut if -34 < z - rz < 40]; s = bg + '<path d="M' + " L".join(f"{a:.1f},{b:.1f}" for a, b in cp) + ' Z" fill="#F3D9C6" stroke="#7A4A2C" stroke-width="2.6" stroke-linejoin="round"/>'
    def org(d, fill, st, sw=2.2): return f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
    def pipe(pts, w, fill, st): d = P(pts); return org(d, "none", st, w * 11 + 4) + org(d, "none", fill, w * 11)
    s += pipe([(-13.6, 19.6), (-11, 17.2), (-8, 15.0), (-4.5, 13.6)], 1.9, "#F6F0E2", "#A79775") + pipe([(-4.2, 13.3), (-1.6, 13.0), (.6, 13.5)], .8, "#F6F0E2", "#A79775")
    s += pipe([(8.4, 15.4), (6.0, 16.1), (4.0, 15.9), (.5, 15.6), (-3.5, 15.9), (-7, 17.4), (-10.5, 20.6), (-12.5, 24)], 1.5, "#E9CDB0", "#8B5E3C")
    s += pipe([(9.4, 20.6), (6, 19.8), (2, 18.5), (-1.2, 17.9)], .75, "#F2B8B2", "#A4504A")
    s += org(P([(-.1, 18.7), (-1.4, 18.3), (-3.2, 19.4), (-6.2, 21.0), (-8.6, 23.6), (-7.6, 25.9), (-4.9, 25.4), (-2.6, 22.6), (-.8, 20.5)], True), "#E79C95", "#A4504A")
    s += pipe([(3.0, 22.4), (6, 22.6), (9.3, 22.9)], .28, "#F3E3B3", "#8A6D1B") + org(P([(3.4, 22.2), (1.6, 21.3), (-.9, 22.2), (-2.1, 24.3), (-.6, 25.9), (1.6, 25.3), (3.0, 23.8)], True), "#F3DE8E", "#8A6D1B")
    s += org(P([(1.8, 27.2), (3.6, 27.1), (5.6, 25.4), (5.6, 24.2), (4.2, 24.0), (2.4, 25.3)], True), "#F6F0E2", "#A79775")
    at = {k: V(0, y, rz + z) for k, (z, y) in {"pubic": (3.8, 25.7), "bladder": (.7, 23.6), "urethra": (6, 22.6), "uterus": (-5.6, 23.2), "vagina": (5, 19.5), "top": (-1.0, 17.9), "open": (9.6, 20.7), "rectum": (-6, 17.0), "sacrum": (-10, 16.4), "d1": (8.2, 26.8), "d2": (10.6, 21.5), "d3": (8.4, 13.2), "d4": (6.6, 10.6), "thigh": (20, 24)}.items()}
    return s, {k: cam.xy(v_) for k, v_ in at.items()}
def _smooth_path(p, close):
    """A smooth line through points (Catmull-Rom)."""
    p = [np.asarray(k, float) for k in p]; n = len(p); g = (lambda i: p[i % n]) if close else (lambda i: p[min(max(i, 0), n - 1)]); d = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    for i in range(n if close else n - 1): a, b, c, e = g(i - 1), g(i), g(i + 1), g(i + 2); c1, c2 = b + (c - a) / 6, c - (e - b) / 6; d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {c[0]:.1f},{c[1]:.1f}"
    return d + (" Z" if close else "")
if __name__ == "__main__":
    for n in (sys.argv[1:] or list(ALL)):
        t = time.time(); s, _ = part(n, ALL[n], True); print(f"{n}: {len(s)//1024} KB, {time.time()-t:.0f} s", flush=True)
