"""Helpers shared by the scenes: people in common positions, and a short way to draw them."""
from body import *
from props import *
from part import part
YAW = lambda d: rot((0, 1, 0), d)
SUPINE = rot((1, 0, 0), -90)                       # on the back, head toward -z, face up
OLD_F, OLD_M, YF, YM = "caucasian-female-old", "caucasian-male-old", "asian-female-young", "african-male-young"
def who(kind, skin, **k):
    """A few regular people, so that the same faces come back through the book."""
    s, h, d = {"oldF": ({"caucasian-female-old": .6, "african-female-old": .4}, 160, dict(hairc="hair2")), "oldM": ({"caucasian-male-old": .5, "asian-male-old": .5}, 172, dict(hairc="hair2")),
               "woman": ({"asian-female-young": .5, "caucasian-female-young": .5}, 165, dict(hairc="hair1", style="bun")), "man": ({"african-male-young": .5, "caucasian-male-young": .5}, 177, dict(hairc="hair4")),
               "nurseF": ({"african-female-young": .6, "caucasian-female-young": .4}, 167, dict(hairc="hair4", style="bun", outfit="staff")), "nurseM": ({"asian-male-young": .5, "african-male-young": .5}, 176, dict(hairc="hair4", outfit="staff")),
               "child": ({"caucasian-female-child": .5, "caucasian-male-child": .5}, 118, dict(hairc="hair3", outfit="child"))}[kind]
    a = dict(d); a.update(k); return Person(s, h, skin, **a)
def rel(h, name): return h.P[name]
def legs_down(h, spread=9, fwd=0):
    for d, s in (("L", 1), ("R", -1)):
        hp = h.at("upperleg01." + d); L = np.linalg.norm(h.head["lowerleg01.L"] - h.head["upperleg01.L"]) + np.linalg.norm(h.head["foot.L"] - h.head["lowerleg01.L"]); R = h.root[0]
        h.leg(d, hp + R @ V(s * (spread - abs(h.head["upperleg01.L"][0])), -L * .995, fwd), knee=R @ V(0, 0, 1), toes=R @ V(s * .12, 0, 1), sole=R @ V(0, -1, 0))
def arms_down(h, out=14, fwd=4):
    R = h.root[0]
    for d, s in (("L", 1), ("R", -1)):
        sh = h.at("upperarm01." + d); L = np.linalg.norm(h.head["lowerarm01.L"] - h.head["upperarm01.L"]) + np.linalg.norm(h.head["wrist.L"] - h.head["lowerarm01.L"])
        h.arm(d, sh + R @ V(s * out, -L * .95, fwd), elbow=R @ V(s * .5, 0, -1), fingers=R @ V(0, -1, .1), palm=R @ V(-s, 0, 0)); h.fingers(d, curl=.18, thumb=.2, spread=-3)
def supine(p, top, hipz, x=0, knees=None, arms=True):
    h = p.h; h.stand(SUPINE); h.place("root", (x, top + 10.5, hipz)); legs_down(h, 8)
    if arms:
        for d, s in (("L", 1), ("R", -1)):
            sh = h.at("upperarm01." + d); h.arm(d, sh + V(s * 13, -2, 50), elbow=(s, -.3, 0), fingers=(0, -.05, 1), palm=(0, -1, 0)); h.fingers(d, curl=.15, spread=-3, thumb=.15)
    h.neck(nod=14); return p
def show(parts, marks, look, centre, scale, size, anchors={}, up=(0, 1, 0), heavy=2.6, light=1.4, ss=3.0, **k):
    c = Cam(look, centre, scale, size, up, ss); return draw(parts, c, marks=marks, heavy=heavy, light=light, **k), {n: c.xy(v) for n, v in anchors.items()}
def hands(p, sides="LR", start=.5, crease=.25, gloves=False, tag="hand", nail=True):
    """Only the forearms and hands of a person."""
    P = p.h.skin(); p.P = P; a = []; m = []
    for d in sides:
        a += skinparts(p.h, P, p.skin, tag + d, hide=arms_only(p.h, d, start), crease=crease, gloves=gloves)
        if nail and not gloves: m += nails(p.h, P, d, p.skin)
    return a, m
