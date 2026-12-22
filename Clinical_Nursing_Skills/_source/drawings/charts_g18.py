"""Text charts for chapters 18 and 19 (group g18): candidates that replace drawings marked "Fix" or "Replace with a photo".
They keep only the teaching points of the old drawings and the text beside them. Run: python charts_g18.py
"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from charts import *

INK = "#1b2733"
from svgkit import F, esc


def row2(y, a, b, n):
    """A numbered row: a bold lead-in, then plain text on the same line."""
    t = f'<text x="96" y="{y + 33}" {F} font-size="19" fill="{NAVY}"><tspan font-weight="700">{esc(a)}</tspan>' + (f'<tspan font-size="18" fill="{INK}"> {esc(b)}</tspan>' if b else "") + "</text>"
    return [rect(30, y, 900, 54, PALE, NAVY), badge(62, y + 27, n), t]


def c18_room():
    rows = [("Call bell where the hand rests,", "and the client has shown you how"),
            ("Bed low, brakes on.", "Raise it only while you give care"),
            ("Glasses, water, phone, hearing aids", "within reach"),
            ("The client's own walking aid", "within reach"),
            ("Own shoes that fit,", "with a back and a non-slip sole"),
            ("A light at night", "on the way to the toilet"),
            ("Clear, dry floor.", "No cords, tubes or spills")]
    p = [title("A room that is ready: fall precautions for everyone")]
    y = 70
    for i, (a, b) in enumerate(rows):
        p += row2(y, a, b, i + 1)
        y += 62
    p += bar(y + 4, "Check all seven each time you leave the room.", NAVY, PALE)
    y += 66
    save("cns18/cns18_room_chart.svg", W, y + 10, "Fall precautions for everyone",
         "Seven numbered rows. 1, call bell where the hand rests, and the client has shown you how. 2, bed low, brakes on; raise it only while you give care. "
         "3, glasses, water, phone and hearing aids within reach. 4, the client's own walking aid within reach. 5, own shoes that fit, with a back and a non-slip sole. "
         "6, a light at night on the way to the toilet. 7, clear, dry floor, with no cords, tubes or spills. Check all seven each time you leave the room.", p)


def c18_breathe():
    p = [title("Can this person breathe?")]
    p += card(30, 66, 444, 150, "On the back, head up", ["Face in view. A pillow under the head.", "Nothing on the chest."], good=True, fill=OK, edge=GREEN)
    p += card(486, 66, 444, 150, "Or on the side", ["If the client may vomit or is drowsy.", "The mouth points down."], good=True, fill=OK, edge=GREEN)
    bad = [("Never face down", ["The weight of the body and the belly", "press on the lungs."]),
           ("Never weight on the body", ["No hands, knees or straps on the", "chest, back or belly."]),
           ("Never across the neck", ["A belt rides up when a client", "slides down."]),
           ("Never over the face", ["No towel, pillow or hand on the", "mouth or nose."])]
    for i, (h, ls) in enumerate(bad):
        p += card(30 + i % 2 * 456, 232 + i // 2 * 166, 444, 150, h, ls, good=False, fill=TINT, edge=RED)
    p += bar(580, "Watch the face and the chest, not the straps.", NAVY, PALE)
    save("cns18/cns18_breathe_chart.svg", W, 646, "Positions that let a restrained client breathe",
         "Two safe positions, with ticks. On the back, head up: face in view, a pillow under the head, nothing on the chest. Or on the side: if the client may vomit or is drowsy; the mouth points down. "
         "Four dangers, with crosses. Never face down: the weight of the body and the belly press on the lungs. Never weight on the body: no hands, knees or straps on the chest, back or belly. "
         "Never across the neck: a belt rides up when a client slides down. Never over the face: no towel, pillow or hand on the mouth or nose. Watch the face and the chest, not the straps.", p)


def c18_seizure():
    p = [title("During a seizure: do four things, and avoid two")]
    do = [("Time it", ["Note the start and the end.", "Stay with the client."]),
          ("Protect the head", ["Something soft and flat.", "Clear the space. Glasses off."]),
          ("Turn to the side", ["As soon as you can, without", "force. Loosen the collar."]),
          ("Watch", ["Breathing, colour, which side", "started, and how long."])]
    for i, (h, ls) in enumerate(do):
        p += card(30 + i % 2 * 456, 66 + i // 2 * 152, 444, 138, h, ls, n=i + 1, fill=OK, edge=GREEN)
    p += card(30, 378, 444, 138, "Nothing in the mouth", ["No airway, spoon, fingers, pills", "or drink."], good=False, fill=TINT, edge=RED)
    p += card(486, 378, 444, 138, "Do not hold the client down", ["Holding on can injure the client,", "and you."], good=False, fill=TINT, edge=RED)
    save("cns18/cns18_seizure_chart.svg", W, 536, "Care during a seizure",
         "Four things to do, numbered. 1, time it: note the start and the end, and stay with the client. 2, protect the head: something soft and flat, clear the space, glasses off. "
         "3, turn to the side as soon as you can, without force, and loosen the collar. 4, watch: breathing, colour, which side started, and how long. "
         "Two things to avoid, with crosses. Nothing in the mouth: no airway, spoon, fingers, pills or drink. Do not hold the client down: holding on can injure the client, and you.", p)


def c18_stance():
    p = [title("Where to stand, and how")]
    p += [rect(30, 62, 900, 84, OK, GREEN),
          text(W / 2, 96, "At least 2 arm's lengths away, at an angle,", 21, GREEN, bold=True),
          text(W / 2, 126, "with a clear way to the door for both of you", 21, GREEN, bold=True)]
    rows = [("Both of you can reach the door.", "Never block it."), ("Stand at an angle,", "knees a little bent."),
            ("Hands open and in view.", "Do not point or fold your arms."), ("Normal eye contact. Do not stare.", "Some cultures look away in respect."),
            ("Do not touch without asking.", ""), ("One person talks.", "Others stay back and stay calm.")]
    y = 162
    for i, (a, b) in enumerate(rows):
        p += row2(y, a, b, i + 1)
        y += 62
    save("cns18/cns18_stance_chart.svg", W, y + 8, "Where to stand with an angry or frightened client",
         "At least 2 arm's lengths away, at an angle, with a clear way to the door for both of you. Six numbered rows. 1, both of you can reach the door; never block it. "
         "2, stand at an angle, knees a little bent. 3, hands open and in view; do not point or fold your arms. 4, normal eye contact; do not stare; some cultures look away in respect. "
         "5, do not touch without asking. 6, one person talks; others stay back and stay calm.", p)


def c19_chain():
    p = [title("One chain of survival, for every age and every setting")]
    links = [("Recognize", "and call"), ("High-quality", "CPR"), ("Defibrillation", "(AED)"),
             ("Advanced", "resuscitation"), ("Care after", "the arrest"), ("Recovery and", "survivorship")]
    bw, gap, y0 = 136, 16.8, 118
    p += [rect(30, 62, 3 * bw + 2 * gap, 40, OK, GREEN, r=8), text(30 + (3 * bw + 2 * gap) / 2, 89, "Yours: before anyone else arrives", 18, GREEN, bold=True)]
    p += [rect(30 + 3 * (bw + gap), 62, 3 * bw + 2 * gap, 40, PALE, NAVY, r=8), text(30 + 3 * (bw + gap) + (3 * bw + 2 * gap) / 2, 89, "The team and the hospital", 18, NAVY, bold=True)]
    for i, (a, b) in enumerate(links):
        x = 30 + i * (bw + gap); mine = i < 3; c = GREEN if mine else NAVY
        if i: p.append(f'<rect x="{x - gap - 8:.1f}" y="{y0 + 52}" width="{gap + 16:.1f}" height="16" rx="8" fill="#ffffff" stroke="{GREY}" stroke-width="3"/>')
        p += [rect(x, y0, bw, 120, OK if mine else PALE, c, r=18, sw=4), badge(x + bw / 2, y0 + 30, i + 1, c),
              text(x + bw / 2, y0 + 78, a, 17, c, bold=True), text(x + bw / 2, y0 + 101, b, 17, c, bold=True)]
    p += [rect(30, 262, 900, 76, PALE, NAVY),
          text(W / 2, 293, "Before the chain: prevention and preparedness.", 19, NAVY, bold=True),
          text(W / 2, 321, "See the decline, call early, and know where the cart is.", 18, INK)]
    save("cns19/cns19_chain_chart.svg", W, 352, "The single chain of survival",
         "Six linked boxes. 1, recognize and call. 2, high-quality CPR. 3, defibrillation with an AED. 4, advanced resuscitation. 5, care after the arrest. 6, recovery and survivorship. "
         "Links 1, 2 and 3 are marked: yours, before anyone else arrives. Links 4, 5 and 6 are marked: the team and the hospital. "
         "A bar below reads: before the chain, prevention and preparedness. See the decline, call early, and know where the cart is.", p)


def c19_aed_ready():
    p = [title("Five seconds, two checks: is the AED ready?")]
    p += card(30, 66, 444, 150, "Status light", ["It shows ready: a tick, a green", "light or OK. Learn the sign", "on your model."], n=1)
    p += card(486, 66, 444, 150, "Date on the pads", ["Sealed, and the date has not", "passed. Dried gel does not stick."], n=2)
    p += [rect(30, 232, 900, 64, "#FFFFFF", NAVY), text(54, 272, "Look too:", 19, NAVY, "start", True),
          text(160, 272, "battery in date, child pads there, cabinet not locked.", 18, INK, "start")]
    p += [rect(30, 312, 900, 76, TINT, RED), text(W / 2, 343, "A warning light, or a date that has passed?", 19, RED, bold=True),
          text(W / 2, 371, "Take the AED out of service, replace it, and report it.", 18, RED, bold=True)]
    save("cns19/cns19_aed_ready_chart.svg", W, 404, "Is the AED ready?",
         "Two numbered checks. 1, status light: it shows ready, with a tick, a green light or OK; learn the sign on your model. 2, date on the pads: sealed, and the date has not passed; dried gel does not stick. "
         "Look too: battery in date, child pads there, cabinet not locked. A warning light, or a date that has passed? Take the AED out of service, replace it, and report it.", p)


def c19_roles():
    p = [title("Who stands where: one job each, said out loud")]
    p += [rect(360, 150, 240, 260, "#FFFFFF", GREY, r=14, sw=3), text(480, 270, "Client", 22, GREY, bold=True), text(480, 298, "(head at the top)", 17, GREY)]
    p += card(330, 66, 300, 72, "", [], fill=PALE) + [text(480, 110, "Head: airway and breaths", 19, NAVY, bold=True)]
    def role(x, y, h, s, fill=PALE, edge=NAVY, w=300):
        return [rect(x, y, w, 92, fill, edge), text(x + w / 2, y + 38, h, 19, edge if edge != NAVY else NAVY, bold=True), text(x + w / 2, y + 68, s, 17, INK)]
    p += role(30, 160, "Compressor", "Changes every 2 minutes")
    p += role(30, 300, "Medications, IV", "Reads every order back")
    p += role(630, 160, "AED or defibrillator", "Also the next compressor")
    p += role(630, 300, "Recorder", "Says the time out loud")
    p += role(336, 424, "Team leader, at the foot", "Stands back, sees everything", OK, GREEN, 288)
    p += role(30, 424, "Family support", "One person, beside them", "#FFFFFF", w=288)
    p += role(642, 424, "Door and other clients", "Clear space, guide the team", "#FFFFFF", w=288)
    p += bar(536, "No job? Ask for one, or leave the room.", NAVY, PALE)
    save("cns19/cns19_roles_chart.svg", W, 600, "Roles at a code blue",
         "A plan of the room around the client, with the head at the top. At the head: airway and breaths. On the left: the compressor, who changes every 2 minutes, and medications and IV, who reads every order back. "
         "On the right: the AED or defibrillator, who is also the next compressor, and the recorder, who says the time out loud. At the foot: the team leader, who stands back and sees everything. "
         "Apart: family support, one person beside them; and one person for the door and the other clients, who clears space and guides the team. No job? Ask for one, or leave the room.", p)


def c19_position():
    p = [title("Position in anaphylaxis: lie down, and stay down")]
    cs = [("Most people: flat, legs raised", ["Blood goes back to the heart."], True),
          ("Hard to breathe: sit up", ["Legs straight out. Breathing comes", "first. Not on a chair."], False),
          ("Vomiting, or limp but breathing", ["On the side. It keeps the airway", "clear. Check the breathing."], False),
          ("Pregnant: on the left side", ["It takes the womb off the large", "blood vessels."], False)]
    for i, (h, ls, main) in enumerate(cs):
        p += card(30 + i % 2 * 456, 66 + i // 2 * 152, 444, 138, h, ls, fill=OK if main else PALE, edge=GREEN if main else NAVY, hsize=19)
    p += [rect(30, 380, 900, 78, TINT, RED),
          text(W / 2, 412, "Do not let the person stand, walk or sit up suddenly, even if they feel better.", 18, RED, bold=True),
          text(W / 2, 440, "The blood pressure can crash and the heart can stop. Move them lying down.", 17, INK)]
    save("cns19/cns19_position_chart.svg", W, 474, "Position in anaphylaxis",
         "Four panels. Most people: flat, with the legs raised; blood goes back to the heart. Hard to breathe: sit up with the legs straight out; breathing comes first; not on a chair. "
         "Vomiting, or limp but breathing: on the side; it keeps the airway clear; check the breathing. Pregnant: on the left side; it takes the womb off the large blood vessels. "
         "Do not let the person stand, walk or sit up suddenly, even if they feel better. The blood pressure can crash and the heart can stop. Move them lying down.", p)


def c19_fifteen():
    p = [title("What 15 grams of fast sugar looks like")]
    cs = [("Glucose tablets", "4 tablets", "of 4 g each"), ("Juice or regular pop", "150 mL", "(2/3 cup)"),
          ("Table sugar in water", "15 mL (3 teaspoons)", "or 3 packets"), ("Honey", "15 mL", "(1 tablespoon)")]
    for i, (h, a, b) in enumerate(cs):
        x = 30 + i * 228
        p += [rect(x, 66, 216, 150, PALE, NAVY), text(x + 108, 102, h, 18, NAVY, bold=True), f'<line x1="{x + 24}" y1="118" x2="{x + 192}" y2="118" stroke="{NAVY}" stroke-opacity=".25" stroke-width="2"/>',
              text(x + 108, 160, a, 21 if len(a) < 12 else 18, GREEN, bold=True), text(x + 108, 190, b, 17, INK)]
    p += card(30, 232, 444, 128, "Slower: not your first choice", ["Milk, orange juice and glucose gel", "raise the sugar more slowly than tablets."], fill=AMBT, edge=AMBER, hsize=19)
    p += card(486, 232, 444, 128, "On acarbose?", ["Only glucose (dextrose) works well.", "This drug slows down table sugar."], fill=AMBT, edge=AMBER, hsize=19)
    p += bar(376, "Diet pop does nothing. Read the label.", RED, TINT)
    save("cns19/cns19_fifteen_chart.svg", W, 440, "Fifteen grams of fast sugar",
         "Four choices that each give 15 grams. Glucose tablets: 4 tablets of 4 g each. Juice or regular pop: 150 mL, two thirds of a cup. Table sugar in water: 15 mL, 3 teaspoons, or 3 packets. "
         "Honey: 15 mL, 1 tablespoon. Slower, not your first choice: milk, orange juice and glucose gel raise the sugar more slowly than tablets. "
         "On acarbose? Only glucose (dextrose) works well; this drug slows down table sugar. Diet pop does nothing. Read the label.", p)


def c19_pad_contact():
    p = [title("Press the whole pad flat, edges too")]
    p += card(30, 66, 444, 150, "Good contact", ["A flat hand on the whole pad.", "The gel touches the skin", "everywhere, to every edge."], good=True, fill=OK, edge=GREEN)
    p += card(486, 66, 444, 150, "Air gap", ["A lifted edge, with hair under it.", "The AED may not read the heart."], good=False, fill=TINT, edge=RED)
    p += bar(236, "Dry the skin first. Then press down every edge.", NAVY, PALE)
    save("cns19/cns19_pad_contact_chart.svg", W, 300, "Press the whole AED pad flat",
         "Two panels. Good contact, with a tick: a flat hand on the whole pad; the gel touches the skin everywhere, to every edge. "
         "Air gap, with a cross: a lifted edge, with hair under it; the AED may not read the heart. Dry the skin first. Then press down every edge.", p)


def c19_nasal():
    p = [title("Naloxone nasal spray: peel, place, press")]
    cs = [("Peel and hold", ["Thumb under the plunger, two", "fingers on the sides of the", "nozzle. Do not test or prime it."]),
          ("Place", ["On the back, head tilted, neck", "supported. Slide the tip into a", "nostril until your fingers", "touch the nose."]),
          ("Press", ["Push the plunger all the way.", "Note the time."])]
    for i, (h, ls) in enumerate(cs): p += card(30 + i * 306, 66, 288, 198, h, ls, n=i + 1)
    p += bar(282, "Still not breathing well in 2 to 3 minutes? A new device, in the other nostril.", NAVY, PALE, size=17.5)
    p += [text(W / 2, 370, "One device holds one dose: one spray, one nostril.", 18, NAVY, bold=True)]
    save("cns19/cns19_nasal_chart.svg", W, 392, "Naloxone nasal spray",
         "Three numbered panels. 1, peel and hold: thumb under the plunger, two fingers on the sides of the nozzle; do not test or prime it. "
         "2, place: on the back, head tilted, neck supported; slide the tip into a nostril until your fingers touch the nose. 3, press: push the plunger all the way, and note the time. "
         "Still not breathing well in 2 to 3 minutes? A new device, in the other nostril. One device holds one dose: one spray, one nostril.", p)


ALL = [c18_room, c18_breathe, c18_seizure, c18_stance, c19_chain, c19_aed_ready, c19_roles, c19_position, c19_fifteen, c19_pad_contact, c19_nasal]

if __name__ == "__main__":
    for f in ALL:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
