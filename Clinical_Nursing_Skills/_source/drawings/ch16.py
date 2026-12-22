"""Original drawings for Chapter 16: python drawings\\ch16.py"""
from svgkit import *

OK, BLUE, AMBER, AMBT, WATER, GLASS = "#EAF3EE", "#2C6E9B", "#8A5A00", "#FFF6E0", "#BFDDF2", "#F4F9FD"
SKIN, SKIN_D, PINK, PINK_D, TONGUE = "#F6DDC8", "#8D5A3B", "#F2B8AE", "#8F3A31", "#D98880"
def line(x1, y1, x2, y2, c=NAVY, sw=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def path(d, fill="none", stroke=NAVY, sw=3, extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{extra}/>'
def circle(x, y, r, fill, stroke=NAVY, sw=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def ell(x, y, rx, ry, fill, stroke=NAVY, sw=3): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def title(s): return text(480, 38, s, 24, bold=True)
def num(x, y, n, c=NAVY): return circle(x, y, 18, c, c) + text(x, y + 7, str(n), 20, "#FFFFFF", bold=True)
def cross(x, y, c=RED): return line(x - 9, y - 9, x + 9, y + 9, c, 5) + line(x + 9, y - 9, x - 9, y + 9, c, 5)
def group(tr, parts): return f'<g transform="{tr}">' + "".join(parts) + "</g>"
def bub(x, y, r=6): return circle(x, y, r, "#FFFFFF", BLUE, 2)

# 1. splinted cough and huff
p = [title("Breathe, hold, support, then cough or huff")]
def person(x, lean=0, mouth="", pillow=False):
    g = [path("M-8,236 L110,236 L110,252 L-8,252 Z M104,236 L104,150", "#DDE7F1", NAVY, 3)]
    body = [path("M14,236 C6,180 14,130 40,118 C66,110 88,122 92,150 C98,184 96,214 94,236 Z", "#5B8DB8", NAVY, 3),
            ell(40, 78, 30, 35, SKIN, SKIN_D, 3), path("M18,58 C20,34 62,30 70,62 C72,78 68,92 64,96 C62,80 54,66 18,58 Z", "#3A2A20", "#3A2A20", 1),
            circle(24, 76, 3, "#3A2A20", "#3A2A20", 1), mouth]
    if pillow: body += [rect(-22, 160, 46, 64, "#FFFFFF", NAVY, 12, 3), path("M72,146 C56,190 30,200 -4,196", "none", SKIN_D, 18), path("M72,146 C56,190 30,200 -4,196", "none", SKIN, 13)]
    else: body += [path("M70,146 C66,184 54,206 24,212", "none", SKIN_D, 18), path("M70,146 C66,184 54,206 24,212", "none", SKIN, 13)]
    g += [group(f"rotate({-lean} 60 236)", body)]
    return group(f"translate({x} 96)", g)
m_shut = line(12, 92, 22, 92, SKIN_D, 3)
m_open = ell(16, 94, 6, 7, "#7A2A22", SKIN_D, 2)
cols = [(16, "Breathe in slowly", ["Sit up. Shoulders loose.", "Fill from the bottom", "of the ribs."]), (252, "Hold and support", ["Hold for about 3 seconds.", "Press a pillow firmly", "on the incision."]),
        (488, "Cough", ["Lean forward a little.", "Two or three short,", "sharp coughs."]), (724, "Or huff", ["Mouth open, long", "strong “haaa”, like", "fogging a mirror."])]
for i, (x, h, t) in enumerate(cols):
    p += [rect(x, 60, 220, 414, PALE), num(x + 28, 92, i + 1), text(x + 56, 99, h, 19, anchor="start", bold=True), text(x + 110, 392, t, 18)]
p += [person(78), person(314, pillow=True), person(556, 12, "", True), person(792, 8, "", True)]
# mouths, drawn last so that they sit on the faces
p += [arrow(36, 190, 78, 186, GREEN, 4), text(68, 222, "air in", 17, GREEN, bold=True)]
p += [path("M530,206 l-26,-8 M528,218 l-28,2 M532,230 l-24,12", "none", RED, 4), arrow(784, 218, 736, 226, GREEN, 4)]
save("cns16/cns16_cough.svg", 960, 490, "Splinted cough and huff", "Four panels of a seated person. 1, breathe in slowly: sit up, shoulders loose, fill from the bottom of the ribs. 2, hold for about 3 seconds and press a pillow firmly on the incision. 3, cough: lean forward a little, with two or three short, sharp coughs. 4, or huff: mouth open, a long strong breath out, like fogging a mirror.", p)

# 2. SpO2 targets
p = [title("Target SpO₂ for adults on oxygen: the guidelines differ")]
X = lambda v: 330 + (v - 86) * 42
p += [rect(X(96), 70, X(100) - X(96), 330, TINT, TINT, 0, 0)]
for v in range(86, 101, 2): p += [line(X(v), 70, X(v), 400, "#B9C4CF", 1), text(X(v), 426, f"{v}%", 17)]
p += [line(X(96), 62, X(96), 400, RED, 4, "10 7")]
rows = [(84, ["Alberta, 2026", "most adults"], 92, 96, NAVY), (164, ["BTS (UK), 2017", "most adults"], 94, 98, BLUE), (244, ["BMJ panel, 2018", "most acutely ill adults"], 90, 94, GREEN), (324, ["All three: at risk of", "carbon dioxide retention"], 88, 92, AMBER)]
for y, lab, a, b, c in rows:
    p += [text(306, y + 24, lab, 18, anchor="end", bold=True), rect(X(a), y, X(b) - X(a), 56, c, c, 8), text((X(a) + X(b)) / 2, y + 36, f"{a} to {b}%", 21, "#FFFFFF", bold=True)]
p += [rect(30, 446, 900, 60, TINT, RED), text(480, 471, "The BMJ panel: stop oxygen therapy at 96%. More oxygen than needed can harm.", 19, RED, bold=True), text(480, 495, "The order sets the target for your client. If there is no target, ask.", 18)]
save("cns16/cns16_targets.svg", 960, 522, "Target oxygen saturation for adults", "A chart with a scale from 86 to 100 percent. For most adults: Alberta 2026, 92 to 96 percent; British Thoracic Society 2017, 94 to 98 percent; BMJ panel 2018, 90 to 94 percent. All three give 88 to 92 percent for adults at risk of carbon dioxide retention. A red line at 96 percent marks the point where the BMJ panel says oxygen therapy should stop. The order sets the target. If there is no target, ask.", p)

# 3. reading the flow meter
p = [title("Read the flow meter at the middle of the ball")]
p += [rect(30, 60, 400, 400, PALE), rect(190, 84, 90, 300, "#FFFFFF", NAVY, 10, 4), path("M214,376 L208,92 M256,376 L262,92", "none", GREY, 2)]
for i, v in enumerate(range(0, 7)):
    y = 360 - v * 42
    p += [line(190, y, 206, y, NAVY, 3), text(180, y + 6, str(v), 19, anchor="end", bold=True)]
p += [circle(235, 360 - 3 * 42, 17, "#2B2B2B", "#000000", 2), line(190, 234, 400, 234, GREEN, 3, "8 6"), text(296, 224, "3 L/min", 20, GREEN, "start", True)]
p += [path("M218,384 h34 l-4,34 h-26 z", "#7FB096", GREEN, 3), rect(280, 336, 60, 34, "#7FB096", GREEN, 8, 3), text(340, 400, ["Turn slowly", "to set"], 16), text(110, 220, ["Litres", "per", "minute"], 17)]
for i, (h, t, c, f) in enumerate([("Eye level", "Look straight at the ball, not from above or below.", NAVY, PALE), ("Right gas", "Medical air meters look similar. Read the label on the meter and on the outlet.", RED, TINT), ("Trace it", "Follow the tubing from the outlet to the client. Feel the flow at the device.", GREEN, OK), ("On after the flow", "For a reservoir mask, fill the bag before it goes on the face.", NAVY, PALE)]):
    y = 60 + i * 102
    p += [rect(450, y, 480, 94, f, c), text(470, y + 30, h, 20, c, "start", True), text(470, y + 56, t, 17, NAVY, "start", wrap=50)]
save("cns16/cns16_flowmeter.svg", 960, 480, "Reading an oxygen flow meter", "A flow meter tube marked from 0 to 6 litres per minute. A dashed line through the middle of the ball reads 3 litres per minute. Four notes: read at eye level; read the label on the meter and the outlet, because medical air meters look similar; trace the tubing from the outlet to the client and feel the flow; for a reservoir mask, fill the bag before it goes on the face.", p)

# 4. peak flow zones
p = [title("Zones from the client's own best (example: 400 L/min)")]
for y, h, c, f, t, r, d in ((64, 92, GREEN, OK, "GREEN", "320 to 400", "80 to 100% of personal best: keep to the plan"), (156, 92, AMBER, AMBT, "YELLOW", "240 to 320", "60 to 80%: asthma is getting worse. Follow the yellow steps."), (248, 110, RED, TINT, "RED", "Below 240", "Below 60%: danger. Follow the red steps and get help now.")):
    p += [rect(30, y, 900, h, f, c, 0, 2), text(50, y + h / 2 + 7, t, 22, c, "start", True), text(250, y + h / 2 + 7, r, 22, c, "middle", True), text(350, y + h / 2 + 6, d, 18, NAVY, "start")]
p += [rect(30, 376, 440, 108, PALE), text(250, 404, "Work it out", 19, bold=True), text(250, 434, ["400 × 0.80 = 320 L/min", "400 × 0.60 = 240 L/min"], 19)]
p += [rect(490, 376, 440, 108, AMBT, AMBER), text(710, 404, "Plans differ", 19, AMBER, bold=True), text(710, 432, ["Some plans start the red zone below 50%.", "Use the numbers on the client's own plan."], 18)]
save("cns16/cns16_zones.svg", 960, 500, "Peak flow zones", "Three bands worked out for a personal best of 400 litres per minute. Green, 320 to 400, is 80 to 100 percent of personal best. Yellow, 240 to 320, is 60 to 80 percent: asthma is getting worse, follow the yellow steps. Red, below 240, is below 60 percent: danger, follow the red steps and get help now. Some plans start the red zone below 50 percent. Use the numbers on the client's own plan.", p)

# 5. oral suction: where the tip goes
p = [title("Oral suction: along the gums and cheeks, not the back of the throat")]
p += [rect(20, 60, 590, 420, "#FFFFFF", NAVY), ell(316, 270, 240, 182, "#C96F68", PINK_D, 4), ell(316, 272, 206, 152, "#7A2A2A", PINK_D, 3)]
p += [path("M150,196 Q316,96 482,196 Q440,206 412,206 Q316,150 220,206 Q190,206 150,196 Z", "#FFFFFF", GREY, 2), path("M168,372 Q316,440 464,372 Q440,356 420,354 Q316,398 212,354 Q190,356 168,372 Z", "#FFFFFF", GREY, 2)]
p += [path("M214,348 Q206,276 316,268 Q426,276 418,348 Q316,392 214,348 Z", TONGUE, PINK_D, 3), ell(316, 226, 66, 34, "#5A1D1D", PINK_D, 2), path("M306,186 h20 v26 q-10,14 -20,0 z", PINK, PINK_D, 2)]
p += [path("M140,270 Q150,352 214,388", "none", GREEN, 12), path("M492,270 Q482,352 418,388", "none", GREEN, 12)]
p += [cross(316, 226, "#FFFFFF"), path("M80,470 C110,420 120,370 144,330", "none", NAVY, 18), path("M80,470 C110,420 120,370 144,330", "none", "#9CC3E0", 11)]
p += [rect(630, 60, 310, 152, OK, GREEN), text(785, 90, "Green: suction here", 19, GREEN, bold=True), text(650, 120, ["Pocket between gum and cheek,", "both sides. Under the tongue.", "Keep the tip moving."], 18, anchor="start", lead=1.45)]
p += [rect(630, 226, 310, 118, TINT, RED), text(785, 256, "White X: stay away", 19, RED, bold=True), text(650, 286, ["The back of the throat makes", "the client gag and vomit."], 18, anchor="start", lead=1.45)]
p += [rect(630, 358, 310, 122, PALE), text(785, 388, "Each pass", 19, bold=True), text(650, 418, ["10 to 15 seconds at most", "Rest 30 seconds to 1 minute"], 18, anchor="start", lead=1.45)]
save("cns16/cns16_yank_where.svg", 960, 500, "Where to place an oral suction tip", "An open mouth from the front. Green lines follow the pocket between the gum and the cheek on both sides. A rigid suction tip enters at the corner of the mouth. A white cross marks the back of the throat, which makes the client gag. Each pass lasts 10 to 15 seconds at most, with 30 seconds to 1 minute of rest.", p)

# 6. nasopharyngeal suction
FACE = "M300,84 C218,86 176,128 170,178 C168,196 166,204 158,222 L112,276 C104,288 112,296 132,298 L138,312 C128,320 124,330 138,338 C126,344 126,356 140,362 C142,384 140,404 160,414 C190,424 216,420 236,430 L250,512 L470,512 C462,444 520,380 536,300 C552,186 470,82 300,84 Z"
p = [title("Nasopharyngeal suction: suction off going in, on coming out")]
p += [rect(20, 60, 590, 470, "#FFFFFF", NAVY), path(FACE, SKIN, SKIN_D, 4)]
p += [path("M138,292 C150,258 176,232 214,226 C280,218 340,226 372,262 C392,286 396,330 394,380 L392,510 L350,510 L356,384 C356,346 352,326 340,312 L318,302 C262,296 200,300 138,296 Z", PINK, PINK_D, 3)]
p += [path("M172,274 C210,264 270,262 312,270", "none", "#B4574C", 9), path("M184,250 C220,238 270,238 310,248", "none", "#B4574C", 9)]
p += [path("M142,318 C200,306 262,306 320,314 L342,352 C322,338 300,334 262,334 C220,334 180,338 150,344 Z", "#FFFFFF", PINK_D, 2), path("M150,352 C200,341 290,343 322,366 C340,388 338,414 322,428 C270,428 200,416 166,402 Z", TONGUE, PINK_D, 2)]
p += [path("M420,250 C452,240 470,268 458,296 C450,318 438,332 424,330 C418,312 428,300 420,284 Z", "#E7B995", SKIN_D, 3)]
p += [path("M44,290 L330,289 C366,290 376,310 376,350 L376,392", "none", GREEN, 7), circle(376, 394, 6, "#FFFFFF", GREEN, 4)]
p += [text(300, 176, "Straight back, not up", 18, GREEN, bold=True)]
p += [text(238, 388, "Tongue", 16, "#FFFFFF", bold=True), text(238, 327, "Hard palate", 15), line(382, 398, 470, 424, NAVY, 2), rect(468, 398, 134, 92, "#FFFFFF", NAVY, 6, 1.5), text(535, 420, ["Tip in the", "pharynx,", "above the", "voice box"], 16, bold=True), text(34, 274, "Catheter", 17, GREEN, "start", True)]
for i, (h, t, c, f) in enumerate([("In: port open", ["Lubricated. Along the floor of", "the nose. No force. About", "13 to 15 cm in most adults."], GREEN, OK), ("Out: port covered", ["Turn the catheter as you", "take it out. 10 seconds is a", "safe aim. Never over 15."], NAVY, PALE), ("Stop", ["SpO₂ falls, slow pulse,", "fresh blood, noisy breathing,", "or a client who says stop."], RED, TINT)]):
    y = 60 + i * 160
    p += [rect(630, y, 310, 150, f, c), text(785, y + 32, h, 20, c, bold=True), text(650, y + 64, t, 18, anchor="start", lead=1.4)]
save("cns16/cns16_np_path.svg", 960, 548, "Path of a nasopharyngeal suction catheter", "Side view of a head. The lubricated catheter goes straight back along the floor of the nose, above the hard palate, and curves down into the pharynx, about 13 to 15 centimetres in most adults. The tip stays above the voice box. Going in, the suction port is open. Coming out, cover the port and turn the catheter. Ten seconds is a safe aim, and never over 15. Stop if the oxygen saturation falls, the pulse slows, there is fresh blood or noisy breathing, or the client says stop.", p)

# 7. tracheostomy tube in place
p = [title("A cuffed tracheostomy tube in place")]
p += [rect(20, 60, 590, 470, "#FFFFFF", NAVY)]
p += [path("M60,70 C60,96 90,110 128,116 C170,122 176,150 178,190 C182,250 190,300 176,350 C160,400 120,420 70,438 L70,520 L560,520 L560,70 Z", SKIN, SKIN_D, 4)]
p += [path("M250,70 L262,150 C268,180 270,210 270,240 L270,520 L360,520 L360,240 C360,200 352,150 350,70 Z", PINK, PINK_D, 3)]                  # airway
p += [path("M386,70 C392,200 396,360 394,520 L430,520 C434,360 430,200 422,70 Z", "#E9C9B8", PINK_D, 2)]                                                # food pipe
p += [path("M262,158 L302,172 L262,184 Z M358,158 L318,172 L360,184 Z", "#FFFFFF", PINK_D, 2)]                                                              # vocal folds
for y in range(212, 250, 22): p += [line(262, y, 262, y + 10, BLUE, 6)]
for y in range(348, 510, 24): p += [line(262, y, 262, y + 11, BLUE, 6)]
p += [path("M140,290 L214,290 C276,290 316,306 316,364 L316,470", "none", NAVY, 44), path("M140,290 L214,290 C276,290 316,306 316,364 L316,470", "none", "#FFFFFF", 36), path("M128,290 L214,290 C274,290 316,306 316,364 L316,466", "none", GREEN, 24), path("M128,290 L214,290 C274,290 316,306 316,364 L316,466", "none", "#DDF0E6", 17)]
p += [path("M294,406 C262,408 270,448 294,450 Z M338,406 C368,408 362,448 338,450 Z", WATER, BLUE, 3), rect(168, 246, 13, 88, "#9CB7CF", NAVY, 5, 3), path("M182,312 C160,344 120,344 104,372", "none", BLUE, 4), ell(96, 392, 15, 24, WATER, BLUE, 3)]
L = [(500, 130, "Voice box", 330, 172), (500, 220, "Windpipe", 340, 228), (500, 300, "Outer cannula", 322, 330), (500, 372, "Inner cannula", 316, 384), (500, 440, "Inflated cuff", 356, 430)]
for x, y, s, a, b in L: p += [rect(446, y - 22, 150, 32, "#FFFFFF", NAVY, 6, 1.5), text(521, y, s, 17, bold=True), line(446, y - 6, a, b, NAVY, 2)]
p += [rect(30, 190, 118, 32, "#FFFFFF", NAVY, 6, 1.5), text(89, 212, "Neck flange", 17, bold=True), line(120, 222, 172, 250, NAVY, 2), rect(30, 432, 130, 50, "#FFFFFF", NAVY, 6, 1.5), text(95, 452, ["Pilot balloon", "shows cuff air"], 16, bold=True)]
for i, (h, t, c, f) in enumerate([("Inner cannula", ["Take it out to check and clean,", "at least every shift. It is the", "fastest fix for a plug."], GREEN, OK), ("Cuff", ["Keep the pressure low: ideally", "under 25, never over 30 cmH₂O.", "Deflate for a speaking valve."], BLUE, PALE), ("No air past the voice box", ["With the cuff up, the client", "cannot speak or smell. Give", "another way to call for help."], RED, TINT)]):
    y = 60 + i * 160
    p += [rect(630, y, 310, 150, f, c), text(785, y + 32, h, 20, c, bold=True), text(650, y + 64, t, 18, anchor="start", lead=1.4)]
save("cns16/cns16_trach_in.svg", 960, 548, "Cuffed tracheostomy tube in the windpipe", "Side view of the neck. A curved tube passes through the front of the neck into the windpipe, below the voice box. The neck flange rests on the skin. The inner cannula sits inside the outer cannula. An inflated cuff fills the space around the tube, and a pilot balloon outside shows that there is air in the cuff. Check and clean the inner cannula at least every shift. Keep the cuff pressure ideally under 25 and never over 30 centimetres of water. With the cuff up, the client cannot speak, so give another way to call for help.", p)

# 8. tracheostomy emergency
p = [title("Trouble breathing with a tracheostomy: first steps")]
S = [(RED, TINT, "Call for help now", "Rapid response or code, and say “airway, tracheostomy”."), (NAVY, PALE, "Look, listen and feel", "At the mouth and at the tracheostomy. Not breathing? Call a code and start resuscitation."),
     (NAVY, PALE, "Give high-flow oxygen", "To the face AND to the tracheostomy."), (GREEN, OK, "Take off and take out", "Remove any speaking valve or cap. Take out the inner cannula."),
     (GREEN, OK, "Pass a suction catheter", "It passes: the tube is open. Suction. It does not pass: the tube is blocked or out of place."), (AMBER, AMBT, "Still blocked: deflate the cuff", "Air may now pass around the tube to the mouth."),
     (RED, TINT, "Not better: the tube comes out", "A trained person removes it. Give oxygen to the face and the stoma.")]
for i, (c, f, h, t) in enumerate(S):
    y = 60 + i * 64
    p += [rect(30, y, 900, 56, f, c), num(62, y + 28, i + 1, c), text(96, y + 35, h, 20, c, "start", True), text(410, y + (35 if len(t) < 62 else 24), t, 17, NAVY, "start", wrap=62, lead=1.2)]
p += [rect(30, 514, 900, 60, "#FFFFFF", RED, 10, 3), text(480, 539, "After removal of the voice box (laryngectomy), the neck stoma is the ONLY airway.", 18, RED, bold=True), text(480, 563, "Give oxygen and rescue breaths at the stoma. A mask on the face does nothing.", 18)]
save("cns16/cns16_trach_emerg.svg", 960, 590, "First steps in a tracheostomy emergency", "Seven steps. 1, call for help now. 2, look, listen and feel at the mouth and at the tracheostomy; if the client is not breathing, call a code and start resuscitation. 3, give high-flow oxygen to the face and to the tracheostomy. 4, remove any speaking valve or cap, and take out the inner cannula. 5, pass a suction catheter: if it passes, the tube is open, so suction; if it does not, the tube is blocked or out of place. 6, if still blocked, deflate the cuff. 7, if not better, a trained person removes the tube and oxygen goes to the face and the stoma. After laryngectomy, the neck stoma is the only airway.", p)

# 9. shallow or deep
p = [title("Shallow first: stop at the end of the tube")]
def tube(x, deep):
    g = [rect(0, 60, 270, 340, "#FFFFFF", GREEN if not deep else RED, 10, 3)]
    g += [path("M84,90 L84,286 L44,372 L76,386 L135,312 L194,386 L226,372 L186,286 L186,90 Z", PINK, PINK_D, 3)]
    g += [path("M112,74 V226 M158,74 V226", "none", NAVY, 6), path("M108,170 C88,172 90,206 108,208 Z M162,170 C182,172 180,206 162,208 Z", WATER, BLUE, 3)]
    g += [path("M135,66 V" + ("300" if deep else "230"), "none", RED if deep else GREEN, 12), path("M135,66 V" + ("298" if deep else "228"), "none", "#FFFFFF", 5)]
    if deep: g += [path("M114,306 l-14,-10 M156,306 l14,-10 M135,320 v16", "none", RED, 4)]
    return group(f"translate({x} 0)", g)
p += [tube(30, False), tube(320, True), text(165, 432, "Shallow: use this first", 20, GREEN, bold=True), text(165, 458, ["To the measured length of the", "tracheostomy tube, no further"], 17), text(455, 432, "Deep: only if shallow fails", 20, RED, bold=True), text(455, 458, ["Until it touches, then back.", "It can injure the airway."], 17)]
p += [rect(612, 60, 320, 222, PALE), text(772, 90, "How wide? Half or less.", 20, bold=True), circle(700, 168, 52, "#FFFFFF", NAVY, 6), circle(700, 168, 24, "#9CC3E0", GREEN, 4), circle(846, 168, 52, "#FFFFFF", NAVY, 6), circle(846, 168, 42, "#E7A9A2", RED, 4), text(700, 252, "Air gets past", 17, GREEN, bold=True), text(846, 252, "Too big", 17, RED, bold=True)]
p += [rect(612, 298, 320, 188, OK, GREEN), text(772, 328, "Worked example", 20, GREEN, bold=True), text(772, 358, ["Tube inside diameter 8 mm", "Half is 4 mm", "1 Fr = about 0.33 mm, so", "4 mm is 12 Fr: use 12 Fr or less"], 18, lead=1.5)]
save("cns16/cns16_depth.svg", 960, 506, "Depth and size of a suction catheter", "Two drawings of a tracheostomy tube in the windpipe. Shallow, to use first: the catheter stops at the end of the tracheostomy tube. Deep, only if shallow suction fails: the catheter goes on until it touches the airway, which can injure it. Size: the catheter fills half or less of the inside of the tube, so air gets past. Worked example: a tube with an inside diameter of 8 millimetres; half is 4 millimetres; 1 French is about 0.33 millimetres, so 4 millimetres is 12 French: use 12 French or less.", p)

# 10. three chambers
p = [title("Inside a chest drainage unit (wet suction type)")]
p += [rect(40, 130, 880, 300, GLASS, NAVY, 12, 5), line(360, 130, 360, 430, NAVY, 5), line(640, 130, 640, 430, NAVY, 5)]
# suction control
p += [path("M44,240 H356 V418 Q356,426 346,426 H54 Q44,426 44,416 Z", WATER, "none", 0), path("M200,90 V372", "none", NAVY, 14), path("M200,92 V370", "none", "#FFFFFF", 7), bub(180, 360), bub(222, 344), bub(174, 318), bub(228, 300), bub(184, 276), line(300, 240, 300, 372, NAVY, 2), line(290, 240, 310, 240, NAVY, 3), line(290, 372, 310, 372, NAVY, 3), text(318, 312, "20", 18, anchor="middle", bold=True), text(322, 332, "cm", 16)]
p += [path("M80,130 V84 H30", "none", NAVY, 10), text(34, 70, "To the wall suction", 17, anchor="start", bold=True), text(212, 112, "Air", 16, anchor="start")]
# water seal
p += [path("M364,366 H636 V426 H364 Z", WATER, "none", 0), path("M640,170 H500 V392", "none", NAVY, 14), path("M638,170 H500 V390", "none", "#FFFFFF", 7), line(440, 366, 440, 392, RED, 3), line(430, 366, 450, 366, RED, 3), line(430, 392, 450, 392, RED, 3), text(420, 386, "2 cm", 18, RED, "end", True), arrow(530, 350, 530, 318, GREEN, 3), arrow(530, 350, 530, 382, GREEN, 3), text(546, 336, ["moves with", "breathing"], 16, GREEN, "start", True)]
# collection
p += [path("M644,345 H916 V416 Q916,426 906,426 H644 Z", "#E2B7A8", "none", 0), path("M820,60 V210", "none", NAVY, 14), path("M820,62 V208", "none", "#F3E0D8", 7), text(804, 92, "From the client", 17, anchor="end", bold=True)]
for i, y in enumerate((390, 360, 330, 300, 270)): p += [line(644, y, 664, y, NAVY, 2), text(672, y + 6, str((i + 1) * 100), 16, anchor="start")]
p += [line(720, 345, 900, 345, GREY, 2, "6 5"), text(790, 337, "0800: mark level, time", 16, GREY)]
for x, w, h, t, c, f in ((40, 310, "Suction control", ["Set by the water level or a dial,", "not by the wall gauge.", "Gentle bubbling is normal here."], NAVY, PALE), (364, 272, "Water seal", ["A one-way door: air out,", "none back in.", "Top up to the 2 cm line."], RED, TINT), (650, 270, "Collection", ["Look at amount, colour", "and change over time.", "Never empty. Replace."], GREEN, OK)):
    p += [rect(x, 446, w, 124, f, c), text(x + w / 2, 474, h, 20, c, bold=True), text(x + w / 2, 502, t, 17, lead=1.4)]
save("cns16/cns16_chambers.svg", 960, 586, "Three chambers of a chest drainage unit", "Three chambers side by side. Right, the collection chamber receives drainage from the client and is marked in millilitres; the nurse marks the level and time. Middle, the water seal holds water to the 2 centimetre line and works as a one-way door for air; the level moves with breathing. Left, the suction control chamber holds 20 centimetres of water; gentle bubbling is normal there, and the water level or a dial sets the suction, not the wall gauge.", p)

# 11. what the water seal tells you
p = [title("What the water seal tells you (turn suction off briefly if the order allows)")]
cards = [("Rises and falls", "with each breath", ["Normal. It is called tidaling.", "The tube is open and in the", "pleural space."], GREEN, OK, "tidal"), ("Bubbles now and then", "on a cough or breath out", ["Expected while a", "pneumothorax is leaving.", "Note it at each check."], AMBER, AMBT, "some"),
         ("Bubbles all the time", "", ["An air leak: in the system,", "at the site or in the lung.", "Check each connection.", "Report a new leak."], RED, TINT, "lots"), ("Does not move", "", ["A kink, a clot, a clamp, or", "a lung that is full again.", "Look at the client first,", "then at the tubing."], NAVY, PALE, "none")]
for i, (h, s, t, c, f, k) in enumerate(cards):
    x = 20 + i * 234
    p += [rect(x, 60, 222, 420, f, c), rect(x + 51, 80, 120, 170, GLASS, NAVY, 8, 3), path(f"M{x+53},180 H{x+169} V240 Q{x+169},248 {x+160},248 H{x+62} Q{x+53},248 {x+53},240 Z", WATER, "none", 0), path(f"M{x+111},80 V222", "none", NAVY, 12), path(f"M{x+111},82 V220", "none", "#FFFFFF", 6)]
    if k == "tidal": p += [arrow(x + 148, 172, x + 148, 128, GREEN, 4), arrow(x + 148, 172, x + 148, 214, GREEN, 4)]
    if k == "some": p += [bub(x + 128, 206), bub(x + 136, 190, 5)]
    if k == "lots": p += [bub(x + a, b, r) for a, b, r in ((126, 214, 7), (140, 200, 8), (128, 192, 6), (152, 212, 6), (148, 186, 6), (94, 210, 7), (80, 196, 8), (92, 186, 6), (70, 214, 6))]
    if k == "none": p += [line(x + 130, 180, x + 160, 180, RED, 5)]
    p += [text(x + 111, 284, h, 19, c, bold=True), text(x + 111, 308, s, 16, c, bold=True), text(x + 111, 346, t, 16, lead=1.5)]
p += [rect(20, 494, 924, 46, "#FFFFFF", RED, 10, 3), text(480, 524, "Trouble breathing with any of these? Help first, then find the cause.", 20, RED, bold=True)]
save("cns16/cns16_seal.svg", 960, 556, "Reading the water seal", "Four pictures of the water seal. Rises and falls with each breath: normal, called tidaling; the tube is open. Bubbles now and then, on a cough or a breath out: expected while a pneumothorax is leaving. Bubbles all the time: an air leak in the system, at the site or from the lung; check every connection and report a new leak. Does not move: a kink, a clot, a clamp, or a lung that is full again; look at the client first, then the tubing. If the client has trouble breathing with any of these, get help first.", p)

# 12. disconnected or out
p = [title("Two emergencies: know the first move")]
p += [rect(20, 60, 450, 430, PALE, NAVY), text(245, 92, "The tube comes off the drainage unit", 20, bold=True)]
p += [path("M110,130 h170 v170 q0,12 -12,12 h-146 q-12,0 -12,-12 z", GLASS, NAVY, 4), path("M113,190 h164 v110 q0,10 -10,10 h-144 q-10,0 -10,-10 z", WATER, "none", 0), path("M420,118 C340,108 210,104 196,150 V234", "none", NAVY, 18), path("M420,118 C340,108 210,104 196,150 V232", "none", "#FFFFFF", 11), line(300, 190, 300, 236, RED, 3), line(290, 190, 310, 190, RED, 3), line(290, 236, 310, 236, RED, 3), text(318, 210, ["2 to 5 cm", "under water"], 18, RED, "start", True), text(196, 290, "Sterile water", 17, bold=True)]
for i, s in enumerate(["Put the open end in sterile water.", "Call for help. Watch the breathing.", "Clean the ends. Connect a new unit."]): p += [num(52, 350 + i * 48, i + 1), text(82, 357 + i * 48, s, 18, anchor="start")]
p += [rect(490, 60, 450, 430, TINT, RED), text(715, 92, "The tube comes out of the chest", 20, RED, bold=True)]
p += [path("M540,120 C610,108 800,108 890,120 V316 C800,326 630,326 540,316 Z", SKIN, SKIN_D, 3), rect(630, 150, 170, 136, "#FFFFFF", GREY, 6, 3), ell(715, 218, 20, 8, "#B4574C", PINK_D, 2)]
p += [line(630, 150, 800, 150, BLUE, 14), line(630, 150, 630, 286, BLUE, 14), line(800, 150, 800, 286, BLUE, 14), line(640, 286, 790, 286, GREEN, 4, "10 8"), text(715, 310, "open edge", 17, GREEN, bold=True)]
for i, s in enumerate(["Cover the hole with a gloved hand.", "Call for help now.", "Dressing: three sides, or per policy."]): p += [num(522, 350 + i * 48, i + 1, RED), text(552, 357 + i * 48, s, 18, anchor="start")]
p += [rect(20, 504, 920, 46, "#FFFFFF", RED, 10, 3), text(480, 534, "Do not clamp the tube and walk away: trapped air can stop the heart.", 20, RED, bold=True)]
save("cns16/cns16_ct_emerg.svg", 960, 566, "Disconnected tube and tube pulled out", "Two panels. Left, the tube comes off the drainage unit: 1, put the open end in sterile water, 2 to 5 centimetres under the surface; 2, call for help and watch the breathing; 3, clean the ends and connect a new unit. Right, the tube comes out of the chest: 1, cover the hole with a gloved hand; 2, call for help now; 3, put on a dressing, taped on three sides or as the agency policy says. Do not clamp the tube and walk away: trapped air can stop the heart.", p)

# 13. sputum
p = [title("Sputum, not saliva")]
S = [("Wake up", ["Early morning is", "best, before food", "and drink"]), ("Rinse?", ["Culture: rinse", "with water.", "TB: no tap water"]), ("Breathe", ["Two or three slow,", "deep breaths"]), ("Cough", ["From deep in the", "chest, into the", "container"]), ("Close, label", ["Lid on at once.", "Label at the", "bedside. Send it."])]
for i, (h, t) in enumerate(S):
    x = 20 + i * 187
    p += [rect(x, 60, 176, 176, PALE), num(x + 88, 88, i + 1), text(x + 88, 136, h, 20, bold=True), text(x + 88, 166, t, 16, lead=1.35)]
    if i < 4: p += [arrow(x + 176, 148, x + 186, 148, NAVY, 3)]
def jar(x, y, liquid, blobs): return group(f"translate({x} {y})", [path("M0,24 h110 l-8,112 q-2,10 -12,10 h-70 q-10,0 -12,-10 z", GLASS, NAVY, 3), liquid, *blobs, rect(-6, 0, 122, 24, BLUE, NAVY, 5, 3)])
p += [rect(20, 252, 455, 210, OK, GREEN), jar(48, 280, path("M5,92 C30,84 70,96 105,88 L102,136 q-2,8 -12,8 h-70 q-10,0 -12,-8 z", "#C9B458", "#7A6A1E", 2), [ell(40, 112, 16, 8, "#A99335", "#7A6A1E", 1.5), ell(74, 120, 18, 8, "#A99335", "#7A6A1E", 1.5)]), text(188, 290, "Good: from the lungs", 20, GREEN, "start", True), text(188, 322, ["Thick. Clear, white, yellow,", "green, rusty or bloody.", "Came up with a deep cough.", "For TB, 5 to 10 mL."], 18, anchor="start", lead=1.45)]
p += [rect(485, 252, 455, 210, TINT, RED), jar(513, 280, path("M5,92 H105 L102,136 q-2,8 -12,8 h-70 q-10,0 -12,-8 z", "#E3F0FA", BLUE, 2), [bub(30, 92), bub(46, 90, 8), bub(64, 93), bub(80, 90, 7)]), text(653, 290, "Poor: from the mouth", 20, RED, "start", True), text(653, 322, ["Thin, clear and foamy.", "Spit or drool from the nose", "or mouth. The lab may", "reject it. Try again."], 18, anchor="start", lead=1.45)]
save("cns16/cns16_sputum.svg", 960, 480, "Collecting sputum", "Five steps: early morning, before food and drink; for a culture rinse the mouth with water, but for tuberculosis do not rinse with tap water; two or three slow deep breaths; a cough from deep in the chest into the container; close the lid at once, label at the bedside and send it. Below, a good sample is thick and may be clear, white, yellow, green, rusty or bloody, and came up with a deep cough; for tuberculosis, 5 to 10 millilitres. A poor sample is thin, clear and foamy spit, which the laboratory may reject.", p)

# 14. changing ties with two people
p = [title("Change the ties with two people")]
def neck(x): return group(f"translate({x} 0)", [path("M70,90 C80,130 78,160 60,196 C20,214 6,236 0,262 L0,300 H280 L280,262 C274,236 260,214 220,196 C202,160 200,130 210,90 Z", SKIN, SKIN_D, 3)])
p += [rect(20, 60, 300, 400, PALE), rect(330, 60, 300, 400, PALE), rect(640, 60, 300, 400, OK, GREEN)]
p += [neck(30), neck(340), neck(650)]
for x, old in ((30, True), (340, True), (650, False)):
    if old: p += [path(f"M{x+80},168 L{x+118},178 M{x+200},168 L{x+162},178", "none", GREY, 14)]
    if x != 30: p += [path(f"M{x+78},186 L{x+118},188 M{x+202},186 L{x+162},188", "none", GREEN, 14)]
    p += [rect(x + 112, 160, 56, 40, "#9CB7CF", NAVY, 8, 3), circle(x + 140, 180, 13, "#FFFFFF", NAVY, 3)]
p += [path("M84,262 C110,236 128,222 148,206 M246,262 C224,236 208,222 192,206", "none", SKIN_D, 22), path("M84,262 C110,236 128,222 148,206 M246,262 C224,236 208,222 192,206", "none", "#B98560", 16)]
p += [path("M556,236 L582,180", "none", RED, 4, ' stroke-dasharray="7 6"'), text(556, 262, "cut old last", 16, RED, bold=True)]
p += [path("M842,250 C850,220 852,200 846,178 M860,252 C868,222 868,200 862,176", "none", SKIN_D, 16), path("M842,250 C850,220 852,200 846,178 M860,252 C868,222 868,200 862,176", "none", "#B98560", 11)]
for x, n, h, t in ((20, 1, "One person holds", ["A gloved helper holds the", "flange still the whole time."]), (330, 2, "New on first", ["Fasten the new ties before", "the old ones come off."]), (640, 3, "Check the fit", ["One or two fingers fit under", "the ties. Use the number in", "your agency policy."])):
    p += [num(x + 30, 336, n, GREEN if n == 3 else NAVY), text(x + 60, 343, h, 19, anchor="start", bold=True), text(x + 20, 378, t, 18, anchor="start", lead=1.4)]
save("cns16/cns16_ties.svg", 960, 480, "Changing tracheostomy ties", "Three panels of a neck with a tracheostomy tube. 1, one person holds: a gloved helper holds the flange still the whole time. 2, new on first: fasten the new ties before the old ones come off, and cut the old ties last. 3, check the fit: one or two fingers fit under the ties; use the number in your agency policy.", p)
