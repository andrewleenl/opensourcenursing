"""Text charts for Chapters 10 and 11 (group g10 of the December 20, 2026 figure review).
They keep only the teaching points of the old drawings and the text beside them. Run: python charts_g10.py
"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from charts import *

INK = "#1b2733"

def row(x, y, w, h, head, sub, fill=PALE, edge=NAVY, n=None, good=None, hsize=19, size=17):
    """A one-line or two-line panel: bold heading, optional line under it, optional badge or mark."""
    p = [rect(x, y, w, h, fill, edge)]; tx = x + 20
    if n is not None: p.append(badge(x + 34, y + h / 2, n, edge)); tx = x + 64
    if good is not None: p.append(mark(x + 34, y + h / 2, good)); tx = x + 64
    hc = edge if edge in (RED, GREEN, AMBER) else NAVY
    if sub:
        p += [text(tx, y + h / 2 - 5, head, hsize, hc, "start", True), text(tx, y + h / 2 + 21, sub, size, INK, "start")]
    else:
        p.append(text(tx, y + h / 2 + 7, head, hsize, hc, "start", True))
    return p

def c10_why():
    p = [title("Why is this client constipated? Start with the medication list")]
    p += [rect(30, 66, 900, 250, AMBT, AMBER), badge(64, 100, 1, AMBER), text(98, 107, "Medications come first", 21, AMBER, "start", True)]
    for y, h in [(150, "Opioids"), (218, "Iron tablets"), (254, "Anticholinergic drugs"), (290, "Some antidepressants")]:
        p += [f'<circle cx="64" cy="{y - 6}" r="5" fill="{AMBER}"/>', text(80, y, h, 18, INK, "start", True)]
    p.append(text(80, 176, "very common; the effect does not wear off", 17, INK, "start"))
    p += [rect(486, 120, 420, 152, "#FFFFFF", AMBER), text(696, 160, "A client on a regular opioid", 18, AMBER, bold=True),
          text(696, 188, "needs a bowel plan from day 1.", 18, AMBER, bold=True),
          text(696, 228, "Ask the prescriber if there is none.", 17, INK)]
    p += [rect(30, 334, 900, 240, PALE, NAVY), badge(64, 368, 2, NAVY), text(98, 375, "Then look at the rest", 21, NAVY, "start", True)]
    rest = ["Too little fluid", "Too little fibre", "Less movement", "No privacy or time", "Pregnancy", "Poor position on the toilet"]
    for i, s in enumerate(rest):
        x = 56 + (i % 2) * 444; y = 400 + (i // 2) * 52
        p += [rect(x, y, 420, 42, "#FFFFFF", NAVY, 8, 1.5), text(x + 20, y + 28, s, 18, INK, "start")]
    p += bar(592, "Most clients have more than one cause.", NAVY, PALE)
    save("cns10/cns10_why_chart.svg", W, 656, "Causes of constipation",
         "Why is this client constipated? Start with the medication list. 1, medications come first: opioids, which are very common, and their effect does not wear off; iron tablets; anticholinergic drugs; some antidepressants. A client on a regular opioid needs a bowel plan from day 1. Ask the prescriber if there is none. 2, then look at the rest: too little fluid, too little fibre, less movement, no privacy or time, pregnancy, and a poor position on the toilet. Most clients have more than one cause.", p)

def c10_label():
    p = [title("Read the active ingredient, not the front of the box")]
    p += [rect(30, 66, 300, 330, PALE, NAVY), text(180, 104, "Front of the box", 20, NAVY, bold=True), text(180, 130, "(example)", 17, GREY),
          rect(60, 152, 240, 110, "#FFFFFF", NAVY, 8, 1.5), text(180, 196, "LAXATIVE ENEMA", 19, NAVY, bold=True), text(180, 226, "Ready to use. Single dose.", 17, INK),
          text(180, 300, "It does not say which", 17, INK), text(180, 324, "kind of laxative it is.", 17, INK)]
    p += [f'<line x1="338" y1="230" x2="370" y2="230" stroke="{NAVY}" stroke-width="3" marker-end="url(#a{NAVY[1:]})"/>']
    p += [rect(378, 66, 552, 330, "#FFFFFF", NAVY), text(400, 102, "Drug Facts panel on the back (example)", 20, NAVY, "start", True),
          rect(396, 118, 516, 92, TINT, RED), text(414, 148, "Active ingredients", 18, RED, "start", True),
          text(414, 174, "Sodium phosphate, monobasic", 17, INK, "start"), text(414, 198, "Sodium phosphate, dibasic", 17, INK, "start"),
          text(414, 242, "Warnings", 18, NAVY, "start", True)]
    p += bullets(420, 272, ["Kidney disease, heart problems or dehydration: do not use", "Children under 2 years: do not use", "More than one enema in 24 hours can be harmful", "No fluid out after 30 minutes: get medical help"], 17, 30)
    p += [rect(30, 414, 900, 60, TINT, RED), text(W / 2, 451, "\u201cPhosphate\u201d in the active ingredients? Check the kidneys, the heart and the last enema given.", 17.5, RED, bold=True),
          text(W / 2, 504, "Example only. Real labels differ: read the one in your hand.", 17, GREY)]
    save("cns10/cns10_phosphate_label_chart.svg", W, 524, "Reading an enema label",
         "Read the active ingredient, not the front of the box. The front of an example box says only laxative enema, ready to use, single dose: it does not say which kind of laxative it is. The Drug Facts panel on the back lists the active ingredients: sodium phosphate, monobasic, and sodium phosphate, dibasic. Warnings: kidney disease, heart problems or dehydration, do not use; children under 2 years, do not use; more than one enema in 24 hours can be harmful; no fluid out after 30 minutes, get medical help. If phosphate is in the active ingredients, check the kidneys, the heart and the last enema given. Example only. Real labels differ: read the one in your hand.", p)

def c10_spout():
    p = [title("Why an ileostomy has a spout")]
    p += card(30, 66, 444, 160, "With a spout", ["The bowel stands out above the skin.", "Liquid stool falls into the pouch,", "and not onto the skin."], good=True, fill=OK, edge=GREEN, size=18)
    p += card(486, 66, 444, 160, "Flat with the skin", ["Stool runs under the barrier", "and burns the skin.", "Expect leaks."], good=False, fill=TINT, edge=RED, size=18)
    p += [rect(30, 244, 900, 96, PALE, NAVY), text(W / 2, 282, "Chart how far the stoma stands out.", 19, NAVY, bold=True),
          text(W / 2, 314, "Report a stoma that sinks, or one that grows much longer.", 18, INK)]
    save("cns10/cns10_spout_chart.svg", W, 360, "Why an ileostomy has a spout",
         "With a spout: the bowel stands out above the skin, and liquid stool falls into the pouch, and not onto the skin. Flat with the skin: stool runs under the barrier and burns the skin. Expect leaks. Chart how far the stoma stands out. Report a stoma that sinks, or one that grows much longer.", p)

def c10_enema_set():
    p = [title("A disposable set for a large-volume enema")]
    rows = [("Bag", "Has a scale in mL. Used once and thrown out. Holds the warm solution, the amount ordered."),
            ("Tubing", "Run fluid through it first, to clear the air."),
            ("Clamp", "Stays closed until the tip is in place."),
            ("Tip", "Smooth. Lubricate its whole length.")]
    y = 66
    for i, (h, s) in enumerate(rows):
        p += [rect(30, y, 900, 62, PALE, NAVY), badge(62, y + 31, i + 1), text(96, y + 38, h, 19, NAVY, "start", True), text(200, y + 38, s, 17, INK, "start")]; y += 72
    p += [rect(30, y + 4, 900, 76, PALE, NAVY), text(W / 2, y + 36, "Height is pressure", 19, NAVY, bold=True),
          text(W / 2, y + 64, "Start at hip level. Go no higher than 30 cm above the hip, unless a high enema is ordered.", 17, INK)]
    save("cns10/cns10_enema_set_chart.svg", W, y + 100, "Parts of a large-volume enema set",
         "A disposable set for a large-volume enema, in four parts. 1, bag: it has a scale in millilitres, is used once and thrown out, and holds the warm solution, the amount ordered. 2, tubing: run fluid through it first, to clear the air. 3, clamp: it stays closed until the tip is in place. 4, tip: smooth; lubricate its whole length. Height is pressure: start at hip level, and go no higher than 30 cm above the hip, unless a high enema is ordered.", p)

def c10_enema():
    p = [title("Large-volume enema: low and slow")]
    p += card(30, 66, 444, 186, "Before you start", [], fill=PALE, edge=NAVY)
    p += bullets(56, 146, ["Client on the left side, knees bent,", "Solution lukewarm: about 40 \u00b0C,"], 17, 60)
    p += [text(70, 172, "covered by a drape", 17, INK, "start"), text(70, 232, "measured with a thermometer", 17, INK, "start")]
    p += card(486, 66, 444, 186, "The tip", [], fill=PALE, edge=NAVY)
    p += bullets(512, 146, ["Insert 7.5 to 10 cm in an adult,", "Never more than 10 cm"], 17, 60)
    p += [text(526, 172, "aimed toward the navel", 17, INK, "start")]
    rows = [("Hip level", "Start the bag here", NAVY, PALE), ("Up to 30 cm above the hip", "Raise the bag slowly", NAVY, PALE), ("46 cm above the hip", "The limit, even for a high enema", RED, TINT)]
    p.append(text(W / 2, 286, "Height is pressure", 20, NAVY, bold=True))
    for i, (h, s, c, f) in enumerate(rows):
        x = 30 + i * 306; p += [rect(x, 304, 288, 96, f, c), text(x + 144, 342, h, 18, c, bold=True), text(x + 144, 372, s, 17, INK)]
    p += [rect(30, 418, 900, 76, TINT, RED), text(W / 2, 450, "Cramps? Clamp and wait.", 18, RED, bold=True),
          text(W / 2, 476, "Resistance, bleeding or severe pain? Stop.", 18, RED, bold=True),
          text(W / 2, 526, "Heights and depths are from teaching texts, not trials. Agency policy and the product label come first.", 16.5, GREY)]
    save("cns10/cns10_enema_chart.svg", W, 548, "Giving a large-volume enema",
         "Large-volume enema: low and slow. Before you start: the client on the left side, knees bent, covered by a drape; the solution lukewarm, about 40 degrees Celsius, measured with a thermometer. The tip: insert 7.5 to 10 cm in an adult, aimed toward the navel, never more than 10 cm. Height is pressure: start the bag at hip level; raise it slowly, up to 30 cm above the hip; 46 cm above the hip is the limit, even for a high enema. Cramps? Clamp and wait. Resistance, bleeding or severe pain? Stop. Heights and depths are from teaching texts, not trials. Agency policy and the product label come first.", p)

def c10_colours():
    p = [title("Read the colour of the stoma")]
    rows = [("#D9534A", "Pink to red, moist, shiny", "Healthy", "Chart it. A little bleeding when wiped is normal.", GREEN, OK),
            ("#E9C3BC", "Pale", "Not enough blood?", "Report now. Check vital signs and look for bleeding.", RED, TINT),
            ("#6A1F45", "Dusky: dark red, purple or blue", "Losing its blood supply", "Report now. Do not wait for the next check.", RED, TINT),
            ("#2E2B2A", "Brown, grey or black", "Tissue may be dying", "Emergency. Call the surgeon now and stay with the client.", RED, TINT)]
    y = 66
    for sw, h, m, a, c, f in rows:
        p += [rect(30, y, 900, 92, f, c), f'<rect x="48" y="{y + 18}" width="56" height="56" rx="8" fill="{sw}" stroke="#555" stroke-width="1"/>',
              text(124, y + 38, h, 19, c, "start", True), text(124, y + 68, m + ("" if m.endswith("?") else ".") + " " + a, 17, INK, "start")]
        y += 104
    p += [text(W / 2, y + 22, "On any skin tone, the stoma itself should look like the healthy lining of the mouth.", 17, INK),
          text(W / 2, y + 48, "Use a good light. The squares show colour only, not what a stoma looks like.", 17, GREY)]
    save("cns10/cns10_colours_chart.svg", W, y + 70, "Stoma colour",
         "Read the colour of the stoma. Pink to red, moist and shiny: healthy. Chart it; a little bleeding when wiped is normal. Pale: not enough blood? Report now; check vital signs and look for bleeding. Dusky, meaning dark red, purple or blue: losing its blood supply. Report now; do not wait for the next check. Brown, grey or black: tissue may be dying. Emergency: call the surgeon now and stay with the client. On any skin tone, the stoma itself should look like the healthy lining of the mouth. Use a good light. The squares show colour only, not what a stoma looks like.", p)

def c10_sizing():
    p = [title("Cut the opening to fit the stoma")]
    cols = [("Too big", ["Bare skin shows.", "Stool sits on it", "and burns it."], False, RED, TINT),
            ("Right", ["1 to 2 mm of skin", "shows all the way", "round."], True, GREEN, OK),
            ("Too small", ["The edge rubs, cuts", "or squeezes the", "stoma."], False, RED, TINT)]
    for i, (h, ls, g, c, f) in enumerate(cols): p += card(30 + i * 306, 66, 288, 186, h, ls, good=g, fill=f, edge=c, size=18)
    p += [rect(30, 270, 900, 96, PALE, NAVY), text(W / 2, 308, "Measure at every change for the first 6 to 8 weeks.", 18, NAVY, bold=True),
          text(W / 2, 340, "The stoma shrinks, so last week's template is too large.", 18, INK)]
    save("cns10/cns10_sizing_chart.svg", W, 386, "Sizing the barrier opening",
         "Cut the opening to fit the stoma. Too big: bare skin shows, and stool sits on it and burns it. Right: 1 to 2 mm of skin shows all the way round. Too small: the edge rubs, cuts or squeezes the stoma. Measure at every change for the first 6 to 8 weeks. The stoma shrinks, so last week's template is too large.", p)

def c11_strip():
    p = [title("Read the strip beside its own chart")]
    rows = [("Same container", "Use the chart on the bottle that the strip came from.", NAVY, PALE),
            ("Close, not touching", "Hold the wet strip beside the chart. It must not touch it.", NAVY, PALE),
            ("Pads in line", "Line up each pad with its row on the chart, in good light.", NAVY, PALE),
            ("Each pad at its own time", "Too early can look negative. Too late can look positive.", RED, TINT)]
    y = 66
    for i, (h, s, c, f) in enumerate(rows): p += row(30, y, 900, 76, h, s, f, c, n=i + 1); y += 88
    p += bar(y + 4, "Gloves on. The colours on one product's chart do not apply to another.", NAVY, PALE)
    save("cns11/cns11_strip_chart_chart.svg", W, y + 70, "Reading a urine test strip",
         "Read the strip beside its own chart. 1, same container: use the chart on the bottle that the strip came from. 2, close, not touching: hold the wet strip beside the chart; it must not touch it. 3, pads in line: line up each pad with its row on the chart, in good light. 4, each pad at its own time: too early can look negative, too late can look positive. Gloves on. The colours on one product's chart do not apply to another.", p)

def c11_midstream():
    p = [title("Midstream: skip the start, catch the middle")]
    cols = [("Start", ["The first part goes in", "the toilet. It washes", "germs out of the", "urethra."], NAVY, PALE),
            ("Middle", ["Without stopping, move", "the cup into the stream.", "Fill it about half. Take", "it away while urine", "still flows."], GREEN, OK),
            ("End", ["The rest goes in the", "toilet. Then put the lid", "on without touching", "the inside."], NAVY, PALE)]
    for i, (h, ls, c, f) in enumerate(cols): p += card(30 + i * 306, 66, 288, 204, h, ls, n=i + 1, fill=f, edge=c, size=18)
    p += bar(288, "Do not stop and start the flow. The cup moves, not the stream.", NAVY, PALE)
    save("cns11/cns11_midstream_chart.svg", W, 358, "Midstream urine collection",
         "Midstream: skip the start, catch the middle. 1, start: the first part goes in the toilet; it washes germs out of the urethra. 2, middle: without stopping, move the cup into the stream; fill it about half, and take it away while urine still flows. 3, end: the rest goes in the toilet; then put the lid on without touching the inside. Do not stop and start the flow. The cup moves, not the stream.", p)

def c11_24h():
    p = [title("24 hours: throw away the first, keep the last")]
    cols = [("0700, day 1", ["Empty the bladder.", "Throw this one away.", "Write the start time."], NAVY, PALE, 1),
            ("All day and night", ["Save every drop in", "the container. Keep it", "cold."], GREEN, OK, 2),
            ("0700, day 2", ["Empty the bladder.", "Save this one.", "Write the end time."], GREEN, OK, 3)]
    for i, (h, ls, c, f, g) in enumerate(cols):
        x = 30 + i * 306; p += card(x, 66, 288, 180, h, ls, n=g, fill=f, edge=c, size=18)
        if i < 2: p.append(f'<line x1="{x + 290}" y1="159" x2="{x + 304}" y2="159" stroke="{NAVY}" stroke-width="3" marker-end="url(#a{NAVY[1:]})"/>')
    p += card(30, 272, 444, 150, "Missed one, or spilled one?", ["Tell the laboratory. Most often,", "start again with a new container."], fill=PALE, edge=NAVY, size=18)
    p += card(486, 272, 444, 150, "Liquid or powder in the jug?", ["Leave it there. It may burn.", "Never void straight into the jug."], fill=AMBT, edge=AMBER, size=18)
    p.append(text(W / 2, 452, "The times are an example. The end is exactly 24 hours after the start.", 17, GREY))
    save("cns11/cns11_24h_chart.svg", W, 474, "24-hour urine collection",
         "24 hours: throw away the first, keep the last. 0700 on day 1: empty the bladder, throw this one away, and write the start time. All day and night: save every drop in the container, and keep it cold. 0700 on day 2: empty the bladder, save this one, and write the end time. Missed one, or spilled one? Tell the laboratory. Most often, start again with a new container. Liquid or powder in the jug? Leave it there; it may burn. Never void straight into the jug. The times are an example. The end is exactly 24 hours after the start.", p)

def c11_levine():
    p = [title("The Levine technique")]
    cols = [("Clean and moisten", ["Rinse the wound with", "sterile saline. Moisten", "the swab tip with", "sterile saline."]),
            ("Press", ["Press into the clean,", "red wound bed, hard", "enough to bring up a", "little fluid. Warn the", "client: it may hurt."]),
            ("Turn", ["Turn the swab on the", "spot, over 1 cm\u00b2. Do", "not sweep it in a", "zigzag across the", "wound."])]
    for i, (h, ls) in enumerate(cols): p += card(30 + i * 306, 66, 288, 204, h, ls, n=i + 1, size=18)
    p += bar(288, "Straight into the transport medium. Label it with the exact site, such as \u201cleft heel, outer edge\u201d.", GREEN, OK, 50, 17.5)
    save("cns11/cns11_levine_chart.svg", W, 358, "The Levine technique",
         "The Levine technique. 1, clean and moisten: rinse the wound with sterile saline, and moisten the swab tip with sterile saline. 2, press: press into the clean, red wound bed, hard enough to bring up a little fluid. Warn the client: it may hurt. 3, turn: turn the swab on the spot, over 1 square centimetre. Do not sweep it in a zigzag across the wound. Then straight into the transport medium. Label it with the exact site, such as left heel, outer edge.", p)

def c11_port():
    p = [title("Take the specimen from the port, never from the bag")]
    rows = [("Clamp below the port", "Only if no urine is near the port. Look again in a few minutes.", NAVY, PALE),
            ("Scrub the port with alcohol", "Let it dry.", NAVY, PALE),
            ("Draw urine with a sterile syringe", "Keep the catheter and tubing connected.", NAVY, PALE),
            ("Empty it into a sterile cup", "Then scrub the port again.", NAVY, PALE),
            ("OPEN THE CLAMP", "Watch urine flow into the bag.", RED, TINT)]
    y = 66
    for i, (h, s, c, f) in enumerate(rows): p += row(30, y, 900, 72, h, s, f, c, n=i + 1); y += 82
    p += [rect(30, y + 4, 900, 60, TINT, RED), text(W / 2, y + 41, "Urine in the bag is old: germs grow in it. Never open the system.", 18, RED, bold=True)]
    save("cns11/cns11_port_chart.svg", W, y + 84, "Urine from a catheter sampling port",
         "Take the specimen from the port, never from the bag. 1, clamp below the port, only if no urine is near the port, and look again in a few minutes. 2, scrub the port with alcohol and let it dry. 3, draw urine with a sterile syringe; keep the catheter and tubing connected. 4, empty it into a sterile cup, then scrub the port again. 5, open the clamp, and watch urine flow into the bag. Urine in the bag is old: germs grow in it. Never open the system.", p)

def c11_woundmap():
    p = [title("Clean the wound first. Then swab the cleanest tissue.")]
    p += card(30, 66, 900, 104, "Yes: clean, red, living tissue", ["Press and turn the swab over 1 cm\u00b2 of it."], good=True, fill=OK, edge=GREEN, size=18)
    nos = [("Black, dead tissue (eschar)", ""), ("Yellow slough", ""), ("Pus on the surface", ""), ("The skin around the wound", "")]
    for i, (h, s) in enumerate(nos):
        x = 30 + (i % 2) * 456; y = 186 + (i // 2) * 80
        p += row(x, y, 444, 68, h, s, TINT, RED, good=False, hsize=18)
    p += [text(W / 2, 378, "Pus and dead tissue show what lives on the surface,", 18, INK),
          text(W / 2, 404, "not what is causing the infection.", 18, INK)]
    save("cns11/cns11_woundmap_chart.svg", W, 428, "Where to swab a wound",
         "Clean the wound first. Then swab the cleanest tissue. Yes: clean, red, living tissue; press and turn the swab over 1 square centimetre of it. No: black, dead tissue, called eschar; yellow slough; pus on the surface; the skin around the wound. Pus and dead tissue show what lives on the surface, not what is causing the infection.", p)

ALL = [c10_why, c10_label, c10_enema_set, c10_spout, c10_enema, c10_colours, c10_sizing, c11_strip, c11_midstream, c11_24h, c11_levine, c11_port, c11_woundmap]
if __name__ == "__main__":
    want = sys.argv[1:]
    for f in ALL:
        if not want or f.__name__ in want: f()
