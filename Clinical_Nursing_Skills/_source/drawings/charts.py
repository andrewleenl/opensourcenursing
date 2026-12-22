"""Clean text charts that replace drawings Andrew marked "Fix" or "Replace with a photo" in his review of December 20, 2026
(SVG_REVIEW.md). They hold the same teaching points as the drawings, in the style of the charts he kept: no drawn people,
hands or faces. Run: python charts.py  (or  python charts.py 3  for one chapter). Files are named cnsNN_<name>_chart.svg.
"""
import sys
from svgkit import NAVY, RED, GREEN, GREY, PALE, TINT, text, rect, save

OK, AMBER, AMBT, W = "#E7F2EC", "#8A5A00", "#FDF3DC", 960

def title(s, y=40): return text(W / 2, y, s, 24, bold=True)

def badge(x, y, n, c=NAVY):
    return f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' + text(x, y + 6.5, str(n), 19, "#FFFFFF", bold=True)

def mark(x, y, good):
    """A tick in a green circle, or a cross in a red one."""
    c = GREEN if good else RED
    g = f'<path d="M{x-8},{y} l6,6 l11,-12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' if good else \
        f'<path d="M{x-7},{y-7} l14,14 M{x+7},{y-7} l-14,14" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
    return f'<circle cx="{x}" cy="{y}" r="16" fill="{c}"/>' + g

def card(x, y, w, h, head, lines, n=None, good=None, fill=PALE, edge=NAVY, size=17, hsize=20):
    """A panel with a heading and short lines of text. n: a number badge; good: a tick (True) or cross (False)."""
    p = [rect(x, y, w, h, fill, edge)]
    hx = x + 20
    if n is not None: p.append(badge(x + 34, y + 34, n, edge if edge != NAVY else NAVY)); hx = x + 62
    if good is not None: p.append(mark(x + 34, y + 34, good)); hx = x + 62
    p.append(text(hx, y + 41, head, hsize, edge if edge in (RED, GREEN) else NAVY, "start", True))
    yy = y + 78
    for ln in lines:
        p.append(text(x + 20, yy, ln, size, "#1b2733", "start")); yy += round(size * 1.38)
    return p

def bar(y, s, c=GREEN, f=OK, h=50, size=18):
    return [rect(30, y, 900, h, f, c), text(W / 2, y + h / 2 + 6.5, s, size, c, bold=True)]

def bullets(x, y, items, size=17, gap=None, c="#1b2733"):
    gap = gap or round(size * 1.45); p = []
    for i, s in enumerate(items):
        p += [f'<circle cx="{x}" cy="{y + i * gap - 5.5}" r="4" fill="{NAVY}"/>', text(x + 14, y + i * gap, s, size, c, "start")]
    return p

def ch1():
    p = [title("Where to put a soft-touch call pad")]
    cols = [("Under a hand", ["Rest the hand on the pad.", "Light pressure is enough."]),
            ("Beside the cheek", ["Lay the pad on the pillow.", "The client turns the head", "to press it."]),
            ("By an elbow", ["For a client who cannot", "use the hands. A hand, an", "elbow or a cheek will do."])]
    for i, (h, ls) in enumerate(cols): p += card(30 + i * 306, 70, 288, 160, h, ls, n=i + 1)
    p += bar(252, "Watch the client use it before you leave.")
    save("cns01/cns01_call_pad_chart.svg", W, 322, "Where to put a soft-touch call pad",
         "Three panels. 1, under a hand: rest the hand on the pad; light pressure is enough. 2, beside the cheek: lay the pad on the pillow, and the client turns the head to press it. 3, by an elbow: for a client who cannot use the hands, a hand, an elbow or a cheek will do. A bar reads: watch the client use it before you leave.", p)

def ch2():
    # 2.4 areas most often missed
    p = [title("Areas most often missed in hand hygiene")]
    areas = [("Fingertips and nails", "Rub them in the palm of the other hand."), ("Between the fingers", "Lace the fingers and rub back and forth."),
             ("The thumbs, from base to tip", "Close the other hand around each thumb and turn."), ("The backs of the hands", "Rub each one with the other palm.")]
    for i, (h, s) in enumerate(areas):
        y = 70 + i * 86
        p += [rect(30, y, 900, 72, TINT, RED), badge(70, y + 36, i + 1, RED), text(104, y + 32, h, 20, RED, "start", True), text(104, y + 58, s, 17, "#1b2733", "start")]
    p += bar(426, "Give these areas extra attention, on both hands, every time.", NAVY, PALE)
    save("cns02/cns02_missed_chart.svg", W, 496, "Areas most often missed in hand hygiene",
         "Four rows. 1, fingertips and nails: rub them in the palm of the other hand. 2, between the fingers: lace the fingers and rub back and forth. 3, the thumbs, from base to tip: close the other hand around each thumb and turn. 4, the backs of the hands: rub each one with the other palm. Give these areas extra attention, on both hands, every time.", p)

    # 2.5 movements of a hand rub
    p = [title("Cover the whole hand, and rub until dry")]
    steps = [("Palm to palm", ["Rub the palms together."]), ("Fingertips in the palm", ["Rub the fingertips and nails", "in the other palm."]),
             ("Each thumb, base to tip", ["Close the other hand", "around the thumb, and turn."]), ("Back of each hand", ["Rub it with the other palm."]),
             ("Between the fingers", ["Lace the fingers, and rub", "back and forth."]), ("Keep rubbing until dry", ["At least 15 seconds.", "Dry hands are the end point."])]
    for i, (h, ls) in enumerate(steps):
        x, y = 30 + i % 3 * 306, 70 + i // 3 * 152
        p += card(x, y, 288, 138, h, ls, n=i + 1, fill=OK if i == 5 else PALE, edge=GREEN if i == 5 else NAVY, hsize=19)
    p += bar(382, "Do steps 2 to 5 for both hands.", NAVY, PALE)
    save("cns02/cns02_rub_chart.svg", W, 452, "Hand rub: the movements",
         "Six numbered panels. 1, palm to palm. 2, fingertips in the palm: rub the fingertips and nails in the other palm. 3, each thumb, base to tip: close the other hand around the thumb and turn. 4, back of each hand: rub it with the other palm. 5, between the fingers: lace the fingers and rub back and forth. 6, keep rubbing until dry, at least 15 seconds; dry hands are the end point. Do steps 2 to 5 for both hands.", p)

    # 2.8 staff sink
    p = [title("A hand washing sink for staff: what to look for")]
    left = ["Hands-free taps: elbow, knee, foot or sensor", "Soap within reach", "Paper towels from a dispenser", "Waste bin with a foot pedal"]
    right = ["A deep bowl, with nothing stored in it", "No cupboard below the sink", "Used for hand washing only"]
    for i, s in enumerate(left): p += [mark(58, 92 + i * 58, True), text(86, 99 + i * 58, s, 18, "#1b2733", "start")]
    for i, s in enumerate(right): p += [mark(510, 92 + i * 58, True), text(538, 99 + i * 58, s, 18, "#1b2733", "start")]
    p += bar(320, "Hand rub hangs somewhere else, so that nobody mixes the two up.", RED, TINT)
    save("cns02/cns02_sink_chart.svg", W, 390, "A hand washing sink for staff",
         "A checklist. Hands-free taps that work with an elbow, knee, foot or sensor. Soap within reach. Paper towels from a dispenser. A waste bin with a foot pedal. A deep bowl with nothing stored in it. No cupboard below the sink. Used for hand washing only. Hand rub hangs somewhere else, so that nobody mixes the two up.", p)

    # 2.19 N95 seal check
    p = [title("User seal check: every time you put on an N95")]
    p += card(30, 70, 444, 156, "Breathe out gently", ["Pass: pressure builds a little", "inside the respirator, and no", "air escapes at the edges."], n=1)
    p += card(486, 70, 444, 156, "Breathe in", ["Pass: the facepiece pulls in", "a little, and no air comes in", "at the edges."], n=2)
    p += [text(W / 2, 266, "If it leaks", 20, NAVY, bold=True)]
    p += card(30, 284, 444, 122, "At the nose", ["Mould the nose piece again."], fill="#FFFFFF")
    p += card(486, 284, 444, 122, "At the edges", ["Move the straps, and put the", "respirator on again."], fill="#FFFFFF")
    p += bar(426, "Still leaking? Do not go in. Change the respirator, or get help.", RED, TINT)
    p += [text(W / 2, 506, "Follow the manufacturer's method for your model.", 16, GREY)]
    save("cns02/cns02_seal_chart.svg", W, 522, "N95 respirator seal check",
         "Two numbered panels. 1, breathe out gently: pass if pressure builds a little inside the respirator and no air escapes at the edges. 2, breathe in: pass if the facepiece pulls in a little and no air comes in at the edges. If it leaks at the nose, mould the nose piece again. If it leaks at the edges, move the straps and put the respirator on again. Still leaking? Do not go in: change the respirator, or get help. Follow the manufacturer's method for your model.", p)

def ch3():
    # 3.1 the load close to the body
    p = [title("Keep the load close: the same load, two backs")]
    p += card(30, 70, 444, 220, "Close and low", [], good=True, fill=OK, edge=GREEN)
    p += bullets(56, 148, ["The load is close to the body", "Feet apart, knees bent", "Back in line"], 18, 40)
    p += card(486, 70, 444, 220, "Far and bent over", [], good=False, fill=TINT, edge=RED)
    p += bullets(512, 148, ["The load is far from the body", "Bending forward, legs straight", "The same load strains the back more"], 18, 40)
    p += bar(312, "Raise the bed to working height, move your feet, and get close.", NAVY, PALE)
    save("cns03/cns03_load_chart.svg", W, 382, "Keep the load close",
         "Two panels. Close and low, with a tick: the load is close to the body, the feet are apart, the knees are bent, and the back is in line. Far and bent over, with a cross: the load is far from the body, the nurse bends forward with straight legs, and the same load strains the back more. Raise the bed to working height, move your feet, and get close.", p)

    # 3.4 head-of-bed angles
    import math
    p = [title("Head-of-bed angles")]
    cols = [("Supine", 0, "Bed flat"), ("Semi-Fowler's", 30, "About 30 degrees"), ("Fowler's", 45, "About 45 degrees"), ("High Fowler's", 90, "Upright, up to 90 degrees")]
    for i, (h, a, s) in enumerate(cols):
        x = 30 + i * 228; p += [rect(x, 70, 216, 230, PALE, NAVY), text(x + 108, 108, h, 20, NAVY, bold=True)]
        cx, cy = x + 150, 226; r = math.radians(a); ex, ey = cx - 92 * math.cos(r), cy - 92 * math.sin(r)
        p += [f'<line x1="{cx-110}" y1="{cy}" x2="{cx+50}" y2="{cy}" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/>',
              f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>',
              text(x + 108, 278, s, 16, "#1b2733")]
        if a: p.append(text(cx + 30, cy - 20, f"{a}°", 20, GREEN, bold=True))
    p += bar(322, "Bend the knees of the bed a little before you raise the head, so that the client does not slide down.", NAVY, PALE, size=16.5)
    save("cns03/cns03_fowler_chart.svg", W, 392, "Head-of-bed angles",
         "Four panels, each with a gauge that shows the angle of the head of the bed. Supine: bed flat. Semi-Fowler's: about 30 degrees. Fowler's: about 45 degrees. High Fowler's: upright, up to 90 degrees. Bend the knees of the bed a little before you raise the head, so that the client does not slide down.", p)

    # 3.3 three aids
    p = [title("Three aids, and the client each one is for")]
    cols = [("Total lift", ["The sling carries all of", "the client's weight.", "", "For a client who cannot", "stand or bear weight."]),
            ("Sit-to-stand lift", ["Hand grips, a knee pad, a foot", "plate and a belt sling.", "", "For a client who can bear", "some weight and hold on with", "at least one hand."]),
            ("Wheelchair", ["For travel.", "", "Before any transfer: brakes", "on, footrests swung away."])]
    for i, (h, ls) in enumerate(cols): p += card(30 + i * 306, 70, 288, 236, h, ls)
    p += bar(326, "Know where the lifts, slings and slider sheets are kept before you need them.", NAVY, PALE, size=17)
    save("cns03/cns03_aids_chart.svg", W, 396, "Three aids and the client each one is for",
         "Three panels. Total lift: the sling carries all of the client's weight; for a client who cannot stand or bear weight. Sit-to-stand lift: hand grips, a knee pad, a foot plate and a belt sling; for a client who can bear some weight and hold on with at least one hand. Wheelchair: for travel; before any transfer, brakes on and footrests swung away. Know where the lifts, slings and slider sheets are kept before you need them.", p)

    # 3.7 the 30-degree tilt
    p = [title("Tilt about 30 degrees: off the tailbone, and off the hip bone")]
    cols = [(False, "Flat on the back", 0, ["Weight on the tailbone", "(sacrum)."]),
            (True, "Tilted about 30 degrees", 30, ["A pillow or wedge behind", "the back. Weight on the", "buttock. The tailbone and", "both hip bones are free."]),
            (False, "Flat on the side", 90, ["Weight on one hip bone", "(trochanter)."])]
    for i, (good, h, a, ls) in enumerate(cols):
        x = 30 + i * 306
        p += card(x, 70, 288, 290, h, [], good=good, fill=OK if good else TINT, edge=GREEN if good else RED, hsize=19)
        cx, cy = x + 144, 196   # a gauge: the bed is the flat line, the long line is the client's back
        import math
        r = math.radians(a); ex, ey = cx - 62 * math.cos(r), cy - 62 * math.sin(r)
        p += [f'<line x1="{cx-96}" y1="{cy}" x2="{cx+96}" y2="{cy}" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/>',
              f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>',
              text(cx + 60, cy - 14, f"{a}°", 22, GREEN if good else RED, bold=True), text(cx, cy + 26, "bed", 15, GREY)]
        yy = 262
        for ln in ls: p.append(text(x + 20, yy, ln, 17, "#1b2733", "start")); yy += 23
    p += [text(W / 2, 400, "The angle is between the client's back and the bed.", 16, GREY)]
    save("cns03/cns03_tilt_chart.svg", W, 420, "The 30-degree tilt",
         "Three panels, each with a gauge that shows the angle between the client's back and the bed. Flat on the back, 0 degrees: weight on the tailbone, the sacrum. Tilted about 30 degrees, with a pillow or wedge behind the back: weight on the buttock, and the tailbone and both hip bones are free; this one has a tick. Flat on the side, 90 degrees: weight on one hip bone, the trochanter.", p)

    # 3.9 pressure sites
    p = [title("Where the bones press: check these at every turn")]
    cols = [("On the back", ["Back of the head", "Shoulder", "Elbow", "Sacrum (tailbone)", "Heel"]),
            ("On the side", ["Ear", "Shoulder", "Hip bone", "Knee", "Ankle"]),
            ("Sitting", ["Shoulder blades", "Sacrum (tailbone)", "Sitting bones", "Heels"])]
    for i, (h, ls) in enumerate(cols):
        x = 30 + i * 306; p += [rect(x, 70, 288, 262, PALE, NAVY), text(x + 20, 111, h, 20, NAVY, "start", True)]
        p += bullets(x + 26, 154, ls, 18, 42)
    p += bar(352, "Check these sites at every turn.", NAVY, PALE)
    save("cns03/cns03_pressure_chart.svg", W, 422, "Common sites of pressure injuries",
         "Three lists. On the back: back of the head, shoulder, elbow, sacrum, heel. On the side: ear, shoulder, hip bone, knee, ankle. Sitting: shoulder blades, sacrum, sitting bones, heels. Check these sites at every turn.", p)

    # 3.10 two slippery layers
    p = [title("Two slippery layers do the work")]
    p += [f'<line x1="700" y1="80" x2="180" y2="80" stroke="{GREEN}" stroke-width="5" marker-end="url(#a{GREEN[1:]})"/>', text(440, 70, "Slide toward the head of the bed", 17, GREEN, bold=True)]
    p += [text(90, 200, "head", 16, GREY), text(90, 220, "of bed", 16, GREY), f'<line x1="140" y1="104" x2="140" y2="330" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>']
    layers = [("Client", "#F4E3D3", "#8A6A50", "", 58), ("Top slider sheet", "#CFE0F1", NAVY, "You hold this one. It moves with the client.", 46),
              ("Bottom slider sheet", "#F6E2B8", AMBER, "It stays still.", 46), ("Mattress and bed sheet", "#E4E7EB", GREY, "", 58)]
    y = 104
    for i, (h, f, c, s, hh) in enumerate(layers):
        p += [rect(160, y, 560, hh, f, c, 8), text(178, y + hh / 2 + 6.5, h, 18, c, "start", True)]
        if s: p.append(text(380, y + hh / 2 + 6.5, s, 16, "#1b2733", "start"))
        y += hh + (16 if i == 1 else 6)
    p += [rect(740, 168, 190, 100, OK, GREEN), text(835, 200, "The slippery", 16, GREEN, bold=True), text(835, 222, "sides face", 16, GREEN, bold=True), text(835, 244, "each other.", 16, GREEN, bold=True)]
    p += bar(350, "Slide. Do not lift.", GREEN, OK)
    save("cns03/cns03_slider_chart.svg", W, 420, "A pair of slider sheets",
         "Layers, from the top: the client; the top slider sheet, which you hold and which moves with the client; the bottom slider sheet, which stays still; the mattress and the bed sheet. The slippery sides of the two slider sheets face each other. An arrow points toward the head of the bed: slide, do not lift.", p)

    # 3.12 placing the sheets
    p = [title("Putting the two slider sheets in: roll, tuck, roll back")]
    steps = [("Roll and tuck", ["The client rolls away.", "Tuck both sheets, rolled", "together, close to the", "back."]),
             ("Roll back", ["The client rolls back over", "the tucked part. Unroll", "both sheets on the other", "side."]),
             ("Ready to slide", ["Both sheets lie flat, from", "the head to below the hips.", "The slippery sides face", "each other."])]
    for i, (h, ls) in enumerate(steps): p += card(30 + i * 306, 70, 288, 190, h, ls, n=i + 1)
    p += [f'<line x1="{318+i*306}" y1="165" x2="{334+i*306}" y2="165" stroke="{NAVY}" stroke-width="4" marker-end="url(#a{NAVY[1:]})"/>' for i in range(2)]
    save("cns03/cns03_place_chart.svg", W, 280, "Placing a pair of slider sheets",
         "Three numbered steps. 1, roll and tuck: the client rolls away; tuck both sheets, rolled together, close to the back. 2, roll back: the client rolls back over the tucked part; unroll both sheets on the other side. 3, ready to slide: both sheets lie flat, from the head to below the hips, with the slippery sides facing each other.", p)

    # 3.13 logroll roles
    p = [title("Logroll: who holds what")]
    rows = [("Leader, at the head", "Holds the head and neck in line. Gives every command.", RED, TINT),
            ("At the chest", "Reaches over to the far shoulder and the far hip.", NAVY, PALE),
            ("At the hips", "Reaches over to the far waist and the far knee. Arms cross with person 2.", NAVY, PALE),
            ("Fourth person", "The legs, the lines, or the skin check and the clean sheet.", GREY, "#FFFFFF")]
    for i, (h, s, c, f) in enumerate(rows):
        y = 68 + i * 84
        p += [rect(30, y, 900, 72, f, c), badge(70, y + 36, i + 1, c), text(104, y + 44, h, 20, c, "start", True), text(330, y + 44, s, 17, "#1b2733", "start")]
    p += bar(414, "The client rolls toward persons 2 and 3, as one unit, on the leader's command.", GREEN, OK)
    save("cns03/cns03_logroll_chart.svg", W, 484, "Team positions for a logroll",
         "Four rows. 1, leader, at the head: holds the head and neck in line and gives every command. 2, at the chest: reaches over to the far shoulder and the far hip. 3, at the hips: reaches over to the far waist and the far knee; arms cross with person 2. 4, a fourth person: the legs, the lines, or the skin check and the clean sheet. The client rolls toward persons 2 and 3, as one unit, on the leader's command.", p)

    # 3.28 fitting crutches and a cane
    p = [title("Fit the aid with the client standing tall, in their usual shoes")]
    p += card(30, 70, 540, 230, "Underarm crutches", [])
    p += bullets(56, 148, ["2 to 3 finger widths (about 5 cm) below the armpit", "Handgrip at the wrist crease", "Elbow slightly bent, 15 to 30 degrees",
                           "Tips 5 cm out from the shoes and 15 cm ahead"], 17, 36)
    p += card(586, 70, 344, 230, "Cane", [])
    p += bullets(612, 148, ["In the hand opposite the weak leg", "Handle at the wrist crease"], 17, 36)
    p += bar(322, "Weight goes through the hands, never through the armpits.", RED, TINT)
    save("cns03/cns03_fit_chart.svg", W, 392, "Fitting crutches and a cane",
         "Two panels. Underarm crutches: 2 to 3 finger widths, about 5 centimetres, below the armpit; handgrip at the wrist crease; elbow slightly bent, 15 to 30 degrees; tips about 5 centimetres out from the shoes and 15 centimetres ahead. Cane: in the hand opposite the weak leg; handle at the wrist crease. Weight goes through the hands, never through the armpits.", p)

def steps_chart(path, head, items, foot=None, last_red=False, name="", desc=""):
    """A numbered list, one row per step. items: text of each row."""
    p = [title(head)]; y = 70
    for i, s in enumerate(items):
        red = last_red and i == len(items) - 1
        p += [rect(30, y, 900, 50, TINT if red else PALE, RED if red else NAVY), badge(62, y + 25, i + 1, RED if red else NAVY), text(96, y + 31, s, 18, RED if red else "#1b2733", "start", red)]
        y += 60
    if foot: p += bar(y + 6, foot); y += 62
    save(path, W, y + 14, name, desc, p)

def ch4():
    # 4.2 bed bath order
    steps_chart("cns04/cns04_bath_order_chart.svg", "Bed bath: wash from clean to less clean", [
        "Eyes (water only), face, ears and neck", "Arms, underarms and hands", "Chest, and under the breasts", "Abdomen, and any skin folds",
        "Legs and feet, and between the toes", "Back, with the client on their side", "Genital area, then buttocks and anal area LAST"],
        "Fresh water, cloth and towel before step 7, and any time the water is cool, soapy or soiled", True, "Bed bath order",
        "Seven steps, from clean to less clean. 1, eyes with water only, face, ears and neck. 2, arms, underarms and hands. 3, chest, and under the breasts. 4, abdomen, and any skin folds. 5, legs and feet, and between the toes. 6, back, with the client on their side. 7, last, the genital area, then the buttocks and anal area. Use fresh water, cloth and towel before step 7, and any time the water is cool, soapy or soiled.")
    # 4.8 brushing
    p = [title("Brush where the tooth meets the gum")]
    p += card(30, 66, 900, 68, "Bristles point toward the gum line, at about 45 degrees", [], fill=OK, edge=GREEN)
    y = 150
    for i, s in enumerate(["Outside: small, gentle strokes, 1 or 2 teeth at a time", "Inside: upper and lower teeth", "Chewing surfaces: back and forth", "Tongue: gently, from back to front", "Rinse or suction, then moisturize the lips"]):
        p += [rect(30, y, 900, 50, PALE, NAVY), badge(62, y + 25, i + 1), text(96, y + 31, s, 18, "#1b2733", "start")]; y += 60
    save("cns04/cns04_brush_chart.svg", W, y + 10, "Brushing the teeth",
         "Bristles point toward the gum line, at about 45 degrees. Then five steps: 1, outside surfaces with small, gentle strokes, 1 or 2 teeth at a time. 2, inside surfaces, upper and lower teeth. 3, chewing surfaces, back and forth. 4, the tongue, gently, from back to front. 5, rinse or suction, then moisturize the lips.", p)
    # 4.13 mouth care, unconscious client
    p = [title("Unconscious client: on the side, so that fluid runs out")]
    p += card(30, 66, 444, 300, "Set up first", [], good=True, fill=OK, edge=GREEN)
    p += bullets(56, 146, ["Suction on and tested", "Side-lying, face tilted down", "Head of bed raised, if allowed", "Towel and basin under the cheek and chin", "Suction tip in the lower cheek"], 17, 40)
    p += card(486, 66, 444, 300, "While you clean", [], fill=PALE, edge=NAVY)
    p += bullets(512, 146, ["Small amounts of water only", "Brush, then suction"], 17, 40)
    p += [rect(30, 384, 900, 96, TINT, RED), text(W / 2, 418, "Stop for coughing, gurgling or a drop in oxygen saturation.", 18, RED, bold=True),
          text(W / 2, 446, "Suction, then call for help. Never put fingers in the mouth.", 18, RED, bold=True)]
    save("cns04/cns04_mouth_unconscious_chart.svg", W, 500, "Mouth care for an unconscious client",
         "Set up first: suction on and tested; the client side-lying with the face tilted down; head of bed raised, if allowed; a towel and basin under the cheek and chin; the suction tip in the lower cheek. While you clean: small amounts of water only; brush, then suction. Stop for coughing, gurgling or a drop in oxygen saturation. Suction, then call for help. Never put fingers in the mouth.", p)
    # 4.27 eye care
    p = [title("Wipe each eye once, from the inner corner to the outer corner")]
    for i, (h, a) in enumerate([("Right eye", "Cloth section 1"), ("Left eye", "Cloth section 2")]):
        x = 30 + i * 456
        p += [rect(x, 66, 444, 150, PALE, NAVY), text(x + 222, 100, h, 20, NAVY, bold=True),
              text(x + 40, 150, "inner corner", 17, "#1b2733", "start"), text(x + 404, 150, "outer corner", 17, "#1b2733", "end"),
              f'<line x1="{x + 150}" y1="144" x2="{x + 290}" y2="144" stroke="{GREEN}" stroke-width="5" marker-end="url(#a{GREEN[1:]})"/>',
              text(x + 222, 194, a, 17, GREEN, bold=True)]
    p += bar(236, "Water only, no soap. Use a clean section of cloth for every stroke.", NAVY, PALE)
    save("cns04/cns04_eye_wipe_chart.svg", W, 304, "Cleaning the eyes",
         "For each eye, one wipe from the inner corner to the outer corner: the right eye with cloth section 1, the left eye with cloth section 2. Water only, no soap. Use a clean section of cloth for every stroke.", p)

def ch5():
    # 5.7 pulse deficit
    p = [title("The same heartbeats, counted in two places")]
    p += card(30, 66, 444, 150, "Heard at the apex", ["Every beat: 10 beats"], fill=PALE, edge=NAVY)
    p += card(486, 66, 444, 150, "Felt at the wrist", ["Only 8 waves arrive"], fill=AMBT, edge=AMBER)
    p += [text(W / 2, 250, "Beats that come too early reach the wrist as no wave: the heart had not refilled.", 18, "#1b2733")]
    p += [rect(30, 274, 900, 96, PALE, NAVY), text(W / 2, 312, "Apical rate 104 − radial rate 88 = pulse deficit of 16 beats per minute", 20, NAVY, bold=True),
          text(W / 2, 346, "Both counted for the same 60 seconds", 18, NAVY)]
    save("cns05/cns05_deficit_chart.svg", W, 390, "Pulse deficit",
         "Heard at the apex: every beat, 10 beats. Felt at the wrist: only 8 waves arrive. Beats that come too early reach the wrist as no wave, because the heart had not refilled. Apical rate 104 minus radial rate 88 equals a pulse deficit of 16 beats per minute, both counted for the same 60 seconds.", p)
    # 5.10 cuff fit
    p = [title("Choosing and placing the cuff")]
    p += card(30, 66, 900, 196, "Where the cuff goes", [], fill=PALE, edge=NAVY)
    p += bullets(56, 142, ["Bladder width: about 40% of the arm circumference", "Bladder length: 80 to 100% of the arm circumference", "Centre of the bladder over the brachial artery", "Lower edge 3 cm above the elbow crease"], 17, 30)
    for i, (h, s, c, f) in enumerate([("Too small", "reads too HIGH", RED, TINT), ("Right size", "reads true", GREEN, OK), ("Too large", "reads too LOW", RED, TINT)]):
        x = 30 + i * 306; p += [rect(x, 280, 288, 96, f, c), text(x + 144, 318, h, 20, c, bold=True), text(x + 144, 350, s, 18, c)]
    p += [text(W / 2, 410, "Measure the circumference halfway up the upper arm. Choose the cuff by the arm,", 17, "#1b2733"),
          text(W / 2, 434, "not by the client's age or the cuff on the trolley.", 17, "#1b2733")]
    save("cns05/cns05_cuff_fit_chart.svg", W, 454, "Cuff size and placement",
         "Where the cuff goes: bladder width about 40% of the arm circumference; bladder length 80 to 100% of the arm circumference; centre of the bladder over the brachial artery; lower edge 3 cm above the elbow crease. A cuff that is too small reads too high; the right size reads true; too large reads too low. Measure the circumference halfway up the upper arm. Choose the cuff by the arm, not by the client's age or the cuff on the trolley.", p)
    # 5.11 position
    p = [title("Position for a blood pressure")]
    p += card(30, 66, 444, 250, "Before", [], fill=PALE, edge=NAVY)
    p += bullets(56, 146, ["No caffeine, tobacco or exercise in the", "Quiet room. No talking by either of you", "Rest first, up to 5 minutes"], 17, 52)
    p.append(text(70, 170, "last 30 minutes", 17, "#1b2733", "start"))
    p += card(486, 66, 444, 250, "During", [], fill=PALE, edge=NAVY)
    p += bullets(512, 146, ["Back supported", "Legs uncrossed, feet flat on the floor", "Bare arm, right cuff size", "Arm resting on a support"], 17, 36)
    p += bar(334, "Heart level = the middle of the cuff", RED, TINT)
    save("cns05/cns05_bp_position_chart.svg", W, 404, "Position for a blood pressure",
         "Before: no caffeine, tobacco or exercise in the last 30 minutes; a quiet room, with no talking by either of you; rest first, up to 5 minutes. During: back supported; legs uncrossed, feet flat on the floor; bare arm, right cuff size; arm resting on a support. Heart level is the middle of the cuff.", p)
    # 5.12 two-step method
    p = [title("The two-step method (example numbers)")]
    p += card(30, 66, 444, 210, "Step 1: feel", [], n=1)
    p += bullets(56, 146, ["Pulse gone at 146", "Add 30: the peak is 176", "Let the cuff down.", "Wait at least 1 minute."], 17, 32)
    p += card(486, 66, 444, 210, "Step 2: listen", [], n=2)
    p += bullets(512, 146, ["Pump to 176, let down 2 mmHg per beat", "148: first tapping = systolic", "Silence from 130 to 110: the auscultatory gap", "84: silence = diastolic"], 17, 32)
    p += [rect(30, 294, 900, 76, TINT, RED), text(W / 2, 326, "Pump only to 125 and you start in the gap:", 18, RED, bold=True), text(W / 2, 352, "the first sound you hear is at 110, not 148.", 18, RED, bold=True)]
    save("cns05/cns05_two_step_chart.svg", W, 390, "The two-step method",
         "Step 1, feel: the pulse is gone at 146; add 30, so the peak is 176; let the cuff down and wait at least 1 minute. Step 2, listen: pump to 176 and let down 2 mmHg per beat; 148, first tapping, is the systolic; silence from 130 to 110 is the auscultatory gap; 84, silence, is the diastolic. Pump only to 125 and you start in the gap: the first sound you hear is at 110, not 148.", p)
    # 5.14 orthostatic
    p = [title("Orthostatic vital signs: when to measure")]
    for i, (h, s) in enumerate([("Lie flat 5 minutes", "Measure BP + pulse"), ("Stand up", ""), ("After 1 minute", "BP + pulse"), ("After 3 minutes", "BP + pulse")]):
        x = 30 + i * 228; p += [rect(x, 70, 210, 100, OK if s else PALE, GREEN if s else NAVY), text(x + 105, 108, h, 19, GREEN if s else NAVY, bold=True)]
        if s: p.append(text(x + 105, 140, s, 17, "#1b2733"))
        if i < 3: p.append(f'<line x1="{x + 212}" y1="120" x2="{x + 226}" y2="120" stroke="{NAVY}" stroke-width="3" marker-end="url(#a{NAVY[1:]})"/>')
    p += [rect(30, 190, 444, 120, PALE, NAVY), text(252, 222, "Orthostatic hypotension:", 18, NAVY, bold=True), text(252, 248, "within 3 minutes of standing, systolic", 17, "#1b2733"),
          text(252, 270, "falls 20 mmHg or more, or diastolic", 17, "#1b2733"), text(252, 292, "falls 10 mmHg or more", 17, "#1b2733")]
    p += [rect(486, 190, 444, 120, TINT, RED), text(708, 222, "Faint, grey, confused or unsteady?", 18, RED, bold=True), text(708, 250, "Sit or lay the client down now.", 17, RED),
          text(708, 274, "The test is over, and it counts", 17, RED), text(708, 296, "as a finding.", 17, RED)]
    save("cns05/cns05_ortho_chart.svg", W, 330, "Orthostatic vital signs",
         "The client lies flat for 5 minutes, then you measure the blood pressure and pulse. The client stands up, and you measure again after 1 minute and after 3 minutes. Orthostatic hypotension: within 3 minutes of standing, systolic falls 20 mmHg or more, or diastolic falls 10 mmHg or more. If the client is faint, grey, confused or unsteady, sit or lay them down now: the test is over, and it counts as a finding.", p)
    # 5.18 height and waist
    p = [title("Measuring height, and where the waist is")]
    p += card(30, 66, 900, 236, "Height", [], fill=PALE, edge=NAVY)
    p += bullets(56, 142, ["Shoes off, feet together, heels on the floor", "Head, upper back, buttocks and heels touch the rod", "Looking straight ahead, ears and eyes level", "Headpiece level, pressing the hair flat", "Breathe in and hold while you read the height"], 17, 32)
    p += card(30, 318, 900, 130, "Waist", [], fill=OK, edge=GREEN)
    p += [text(56, 400, "Halfway between the lowest rib and the top of the hip bone", 18, "#1b2733", "start")]
    save("cns05/cns05_height_chart.svg", W, 468, "Measuring height and waist",
         "Height: shoes off, feet together, heels on the floor; head, upper back, buttocks and heels touch the rod; looking straight ahead, ears and eyes level; headpiece level, pressing the hair flat; breathe in and hold while you read the height. Waist: halfway between the lowest rib and the top of the hip bone.", p)

def ch6():
    # 6.15 motor responses
    p = [title("Motor responses to pressure")]
    rows = [(5, "Localizes", "The hand comes up above the clavicle, to the place where you press", NAVY, PALE),
            (4, "Normal flexion", "The arm bends quickly, and the elbow moves away from the body", NAVY, PALE),
            (3, "Abnormal flexion", "The arm bends slowly across the chest; thumb tucked in; leg straightens", RED, TINT),
            (2, "Extension", "The elbow straightens, and the arm turns inward beside the body", RED, TINT)]
    y = 66
    for n, h, s, c, f in rows:
        p += [rect(30, y, 900, 62, f, c), badge(62, y + 31, n, c), text(96, y + 38, h, 19, c, "start", True), text(300, y + 38, s, 16.5, "#1b2733", "start")]; y += 72
    p += bar(y + 4, "Scores 3 and 2 are signs of serious brain injury. Report either one at once.", RED, TINT)
    save("cns06/cns06_motor_chart.svg", W, y + 70, "Motor responses",
         "Four motor responses to pressure, with their scores. 5, localizes: the hand comes up above the clavicle, to the place where you press. 4, normal flexion: the arm bends quickly, and the elbow moves away from the body. 3, abnormal flexion: the arm bends slowly across the chest, the thumb is tucked in, and the leg straightens. 2, extension: the elbow straightens, and the arm turns inward beside the body. Scores 3 and 2 are signs of serious brain injury: report either one at once.", p)
    # 6.16 pupils
    p = [title("Pupil size and reaction")]
    for i, mm in enumerate(range(2, 9)):
        x = 90 + i * 130; r = mm * 4
        p += [f'<circle cx="{x}" cy="{110}" r="{r}" fill="#111"/>', text(x, 176, f"{mm} mm", 17, NAVY, bold=True)]
    p.append(text(W / 2, 206, "Bigger than life size. Use the gauge on your penlight or chart to measure.", 16, GREY))
    p += card(30, 226, 444, 116, "Equal and round", ["Both shrink quickly to light: brisk"], good=True, fill=OK, edge=GREEN)
    p += card(486, 226, 444, 116, "Unequal", ["New? Report at once, even if awake"], good=False, fill=TINT, edge=RED)
    save("cns06/cns06_pupils_chart.svg", W, 362, "Pupil size and reaction",
         "A pupil gauge, from 2 mm to 8 mm, bigger than life size: use the gauge on your penlight or chart to measure. Equal and round: both shrink quickly to light, which is brisk. Unequal: if new, report at once, even if the client is awake.", p)
    # 6.21 foot pulses
    p = [title("Two pulses in the foot")]
    p += card(30, 66, 444, 150, "Posterior tibial", ["In the groove behind the", "inner ankle bone"], fill=PALE, edge=NAVY)
    p += card(486, 66, 444, 150, "Dorsalis pedis", ["Top of the foot, just to the outer", "side of the big toe's tendon"], fill=PALE, edge=NAVY)
    save("cns06/cns06_foot_pulses_chart.svg", W, 236, "Pulses in the foot",
         "Posterior tibial pulse: in the groove behind the inner ankle bone. Dorsalis pedis pulse: on the top of the foot, just to the outer side of the big toe's tendon.", p)

CH = {1: ch1, 2: ch2, 3: ch3, 4: ch4, 5: ch5, 6: ch6}
if __name__ == "__main__":
    for n in ([int(a) for a in sys.argv[1:]] or CH): CH[n]()
