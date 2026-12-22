"""Chapter 17 text charts (group g17, December 20, 2026 review). Run: python charts_g17.py"""
import sys; sys.path.insert(0, __import__("os").path.dirname(__file__))
from charts import *

INK = "#1b2733"

def blist(x, y, items, size=17, gap=26, c=INK):
    """Bullets; an item given as a tuple wraps onto more lines with no new bullet."""
    p = []
    for it in items:
        lines = it if isinstance(it, tuple) else (it,)
        p.append(f'<circle cx="{x}" cy="{y - 5.5}" r="4" fill="{NAVY}"/>')
        for ln in lines: p.append(text(x + 14, y, ln, size, c, "start")); y += gap
    return p

def arrow_r(x, y, c=NAVY):
    return f'<line x1="{x}" y1="{y}" x2="{x + 14}" y2="{y}" stroke="{c}" stroke-width="4" marker-end="url(#a{c[1:]})"/>'

def c17_last():
    # 17.3 what comes off, and when
    p = [title("What comes off, and when")]
    p += card(30, 66, 444, 300, "Before leaving the unit", [])
    p += blist(56, 144, ["Rings, watches, chains, all piercings", ("Own clothes, and underwear as policy", "says: a clean gown"), "Make-up, lotion, hairpins", "Contact lenses",
                         ("Nail polish and artificial nails as policy", "says: one finger bare for the oximeter")], 17, 30)
    p += card(486, 66, 444, 300, "At the last moment", [], fill=OK, edge=GREEN)
    p += bullets(512, 144, ["Glasses, hearing aids, dentures"], 18, 30)
    p += [text(512, 186, "They stay in, so that the client can", 17, INK, "start"), text(512, 210, "see, hear and speak during the", 17, INK, "start"),
          text(512, 234, "safety checks.", 17, INK, "start"),
          text(512, 282, "Send the labelled case with the client.", 17, GREEN, "start", True),
          text(512, 308, "Give them back as soon as the client", 17, GREEN, "start", True), text(512, 332, "wakes.", 17, GREEN, "start", True)]
    p += card(30, 384, 444, 214, "Never take off", [], good=False, fill=TINT, edge=RED)
    p += bullets(56, 462, ["Identification band", "Allergy band"], 18, 32)
    p += [text(56, 570, "Taping a ring is not enough. Stuck? Report it early.", 16.5, RED, "start", True)]
    p += card(486, 384, 444, 214, "Tell the operating room about", [])
    p += bullets(512, 466, ["Loose teeth, caps, bridges", "A pacemaker or defibrillator", "Joint or other metal implants", "Insulin pump, glucose sensor", "Medication patches"], 17, 25)
    p += bar(616, "A sacred or religious item is not jewellery: ask the client first.", NAVY, PALE)
    save("cns17/cns17_last_chart.svg", W, 680, "What comes off, and when",
         "Before leaving the unit: rings, watches, chains and all piercings; own clothes, and underwear as policy says, for a clean gown; make-up, lotion and hairpins; contact lenses; nail polish and artificial nails as policy says, with one finger bare for the oximeter. At the last moment: glasses, hearing aids and dentures. They stay in, so that the client can see, hear and speak during the safety checks. Send the labelled case with the client, and give them back as soon as the client wakes. Never take off: the identification band and the allergy band. Taping a ring is not enough; if a ring is stuck, report it early. Tell the operating room about loose teeth, caps and bridges; a pacemaker or defibrillator; joint or other metal implants; an insulin pump or glucose sensor; and medication patches. A sacred or religious item is not jewellery: ask the client first.", p)

def c17_schedule():
    # 17.5 one example of a monitoring schedule
    p = [title("One example of a monitoring schedule"), text(W / 2, 68, "Your agency's policy and the surgeon's order come first.", 17, GREY)]
    cols = [("Recovery room", ["Oxygen level: all the time", "Breathing, pulse and", "pressure: every 5 to 15", "minutes"]),
            ("Back on the unit", ["On arrival", "Then every hour for 4 hours"]),
            ("After that", ["Every 4 hours while", "recovering", "At least every 12 hours in", "any acute care hospital stay"])]
    for i, (h, ls) in enumerate(cols):
        x = 30 + i * 306
        p += card(x, 88, 284, 190, h, [], n=i + 1)
        yy = 166
        for ln in ls: p.append(text(x + 20, yy, ln, 17, INK, "start")); yy += 25
        if i < 2: p.append(arrow_r(x + 288, 183))
    p += [rect(30, 298, 900, 214, TINT, RED), text(W / 2, 334, "Go back to more frequent checks, and call, when", 20, RED, bold=True)]
    p += bullets(60, 376, ["a result is outside the limits, or is getting worse", "the client is hard to wake", "bleeding increases"], 17, 30)
    p += blist(500, 376, [("an opioid, sedative or epidural dose was", "just given or changed"), "you are worried"], 17, 30)
    p += [text(W / 2, 488, "You may always check more often. You never need an order to look at a client.", 17, RED, bold=True)]
    p += [text(W / 2, 542, "No study has shown that one fixed schedule finds problems best.", 17, GREY)]
    save("cns17/cns17_schedule_chart.svg", W, 562, "One example of a monitoring schedule",
         "One example of a monitoring schedule. Your agency's policy and the surgeon's order come first. 1, recovery room: oxygen level all the time; breathing, pulse and pressure every 5 to 15 minutes. 2, back on the unit: on arrival, then every hour for 4 hours. 3, after that: every 4 hours while recovering, and at least every 12 hours in any acute care hospital stay. Go back to more frequent checks, and call, when a result is outside the limits or is getting worse, the client is hard to wake, bleeding increases, an opioid, sedative or epidural dose was just given or changed, or you are worried. You may always check more often; you never need an order to look at a client. No study has shown that one fixed schedule finds problems best.", p)

def c17_walk():
    # 17.18 every trip, four steps
    p = [title("Every trip to the toilet or down the hall")]
    steps4 = [("Client calls", ["Call bell in reach.", "The client does not", "take them off alone."], NAVY, PALE),
              ("Pump off", ["Stop the pump.", "Undo both sleeves.", "Hang up the tubing."], NAVY, PALE),
              ("Walk", ["Shoes or non-slip", "socks. Path clear.", "Someone beside", "the client."], NAVY, PALE),
              ("Back on", ["Look at the skin.", "Sleeves on, pump on.", "Wait for one full", "cycle."], GREEN, OK)]
    for i, (h, ls, c, f) in enumerate(steps4):
        x = 30 + i * 228
        p += card(x, 70, 208, 210, h, [], n=i + 1, fill=f, edge=c)
        yy = 148
        for ln in ls: p.append(text(x + 18, yy, ln, 17, INK, "start")); yy += 25
        if i < 3: p.append(arrow_r(x + 210, 175))
    p += [rect(30, 300, 900, 110, AMBT, AMBER), text(W / 2, 336, "The step that gets missed is number 4.", 20, AMBER, bold=True),
          text(W / 2, 366, "In one hospital study, devices ran for only about 13 hours a day.", 17, INK),
          text(W / 2, 392, "A pump that hangs on the bed and is not on the legs prevents nothing.", 17, INK)]
    save("cns17/cns17_walk_chart.svg", W, 430, "Every trip with a compression device",
         "Four steps for every trip to the toilet or down the hall. 1, client calls: the call bell is in reach, and the client does not take the sleeves off alone. 2, pump off: stop the pump, undo both sleeves, and hang up the tubing. 3, walk: shoes or non-slip socks, a clear path, and someone beside the client. 4, back on: look at the skin, sleeves on and pump on, and wait for one full cycle. The step that gets missed is number 4. In one hospital study, devices ran for only about 13 hours a day. A pump that hangs on the bed and is not on the legs prevents nothing.", p)

def c17_ladder():
    # 17.21 the mobilization ladder
    p = [title("One step at a time, with a check at each step")]
    rungs = [("Lying", "Pain, sedation, blood pressure and pulse, leg strength"),
             ("Edge of the bed", "1 to 2 minutes or more. Dizzy? Colour? Blood pressure?"),
             ("Stand", "Beside the bed, walker in reach. Blood pressure again."),
             ("Chair", "A short time, a few times a day"),
             ("Walk", "A few steps, then farther each time")]
    y = 66
    for i, (h, s) in enumerate(rungs):
        p += [rect(30, y, 900, 52, OK if i == 4 else PALE, GREEN if i == 4 else NAVY), badge(62, y + 26, i + 1, GREEN if i == 4 else NAVY),
              text(96, y + 33, h, 19, GREEN if i == 4 else NAVY, "start", True), text(270, y + 33, s, 17, INK, "start")]
        y += 60
    p += [text(W / 2, y + 18, "Go back down a step if a check is not right.", 17, GREY)]
    y += 40
    p += card(30, y, 444, 218, "Do not start, or stop, if", [], good=False, fill=TINT, edge=RED)
    p += blist(56, y + 82, ["Hard to wake, or confused in a new way", "Severe pain, nausea or vomiting", "Very fast pulse, low blood pressure", "Short of breath, low oxygen", "A leg is weak or numb after a nerve block"], 17, 26)
    p += card(486, y, 444, 218, "Dizzy or grey on the edge of the bed?", [], hsize=19)
    p += blist(512, y + 82, ["Lie the client back down. Legs up.", ("Check blood pressure, pulse and the", "incision."), "Think of bleeding, fluids, pain and drugs.", "Report it, and try again later."], 17, 26)
    save("cns17/cns17_ladder_chart.svg", W, y + 236, "Mobilization is a ladder",
         "Five steps, with a check at each one. 1, lying: pain, sedation, blood pressure and pulse, and leg strength. 2, edge of the bed: 1 to 2 minutes or more; dizzy? colour? blood pressure? 3, stand: beside the bed, with the walker in reach; blood pressure again. 4, chair: a short time, a few times a day. 5, walk: a few steps, then farther each time. Go back down a step if a check is not right. Do not start, or stop, if the client is hard to wake or confused in a new way; has severe pain, nausea or vomiting; has a very fast pulse or low blood pressure; is short of breath or has low oxygen; or a leg is weak or numb after a nerve block. Dizzy or grey on the edge of the bed? Lie the client back down with the legs up. Check blood pressure, pulse and the incision. Think of bleeding, fluids, pain and drugs. Report it, and try again later.", p)

def c17_first():
    # 17.8 the first look, in order
    rows = [("Airway", "Talking? Snoring or noisy? Suction and oxygen ready?", True),
            ("Breathing", "Count for a full minute. Oxygen saturation. Effort.", True),
            ("Circulation", "Pulse, blood pressure, colour, warmth.", True),
            ("Awake?", "Sedation, orientation. Check before any opioid.", True),
            ("Dressing, and under the client", "Mark the edge of any drainage. Feel the sheet.", False),
            ("Lines, drains, catheter", "Trace each one. Is it open? Is it draining?", False),
            ("Legs and feet", "Can they move and feel? Warm?", False)]
    p = [title("The first look, in order")]; y = 66
    for i, (h, s, red) in enumerate(rows):
        c, f = (RED, TINT) if red else (NAVY, PALE)
        p += [rect(30, y, 900, 52, f, c), badge(62, y + 26, i + 1, c), text(96, y + 33, h, 19, c, "start", True),
              text(390, y + 33, s, 17, INK, "start")]
        y += 60
    p += [rect(30, y + 4, 900, 82, AMBT, AMBER), text(W / 2, y + 38, "Then: pain, nausea, temperature, urine, and the orders.", 18, AMBER, bold=True),
          text(W / 2, y + 68, "Stop and call for help if 1, 2, 3 or 4 is not right.", 18, RED, bold=True)]
    save("cns17/cns17_first_chart.svg", W, y + 104, "The first look after surgery, in order",
         "Seven checks, in order. 1, airway: talking? snoring or noisy? suction and oxygen ready? 2, breathing: count for a full minute; oxygen saturation; effort. 3, circulation: pulse, blood pressure, colour, warmth. 4, awake? sedation and orientation; check before any opioid. 5, the dressing, and under the client: mark the edge of any drainage, and feel the sheet. 6, lines, drains and catheter: trace each one; is it open? is it draining? 7, legs and feet: can they move and feel? are they warm? Then pain, nausea, temperature, urine, and the orders. Stop and call for help if 1, 2, 3 or 4 is not right.", p)

def c17_bleeding():
    # 17.9 a clean dressing does not rule out bleeding
    p = [title("A clean dressing does not rule out bleeding")]
    p += card(30, 66, 444, 140, "What you see from the door", ["The dressing on top is dry.", "It looks fine."], fill=AMBT, edge=AMBER)
    p += card(486, 66, 444, 140, "What you find when you check", ["Blood runs down the side and pools", "on the sheet under the client."], fill=OK, edge=GREEN)
    p += [arrow_r(474, 136)]
    p += bar(224, "Put on gloves. Slide a hand under the client, and look at the sheet.", GREEN, OK)
    p += [rect(30, 294, 900, 196, TINT, RED), text(W / 2, 330, "Also think of bleeding that you cannot see", 20, RED, bold=True)]
    p += bullets(60, 370, ["Fast pulse, fast breathing", "Pale or grey, cold, restless", "Less urine"], 17, 30)
    p += bullets(500, 370, ["A hard or growing belly", "A drain that fills fast", "Blood pressure can stay normal until late"], 17, 30)
    p += [text(W / 2, 470, "Call now. Do not wait for the next set of vital signs.", 18, RED, bold=True)]
    save("cns17/cns17_bleeding_chart.svg", W, 510, "A clean dressing does not rule out bleeding",
         "What you see from the door: the dressing on top is dry, and it looks fine. What you find when you check: blood runs down the side and pools on the sheet under the client. Put on gloves, slide a hand under the client, and look at the sheet. Also think of bleeding that you cannot see: fast pulse, fast breathing; pale or grey, cold, restless; less urine; a hard or growing belly; a drain that fills fast. Blood pressure can stay normal until late. Call now. Do not wait for the next set of vital signs.", p)

def c17_fit():
    # 17.17 how tight should the sleeve be
    p = [title("How tight should the sleeve be?")]
    cols = [(False, "Too tight", ["No finger fits.", "Pressure, numbness,", "skin damage."]),
            (True, "Right", ["Two fingers slide in", "between the sleeve", "and the leg."]),
            (False, "Too loose", ["The whole hand fits.", "It slips down, and", "does not squeeze well."])]
    for i, (good, h, ls) in enumerate(cols):
        p += card(30 + i * 306, 66, 288, 186, h, ls, good=good, fill=OK if good else TINT, edge=GREEN if good else RED)
    p += bar(270, "Check at the top and the bottom of each sleeve.", NAVY, PALE)
    p += [text(W / 2, 362, "Use the size that the maker's chart gives for this leg.", 17, GREY)]
    save("cns17/cns17_fit_chart.svg", W, 382, "How tight should the sleeve be?",
         "Three panels. Too tight: no finger fits; it causes pressure, numbness and skin damage. Right: two fingers slide in between the sleeve and the leg. Too loose: the whole hand fits; it slips down and does not squeeze well. Check at the top and the bottom of each sleeve. Use the size that the maker's chart gives for this leg.", p)

def c17_splint():
    # 17.19 splinting
    p = [title("Splinting: hold the incision before you move or cough")]
    p += card(30, 66, 330, 150, "No support", ["A cough pulls on the", "two edges."], good=False, fill=TINT, edge=RED)
    p += card(30, 230, 330, 150, "Splinted", ["Firm pillow or folded", "blanket, pressed with", "both hands."], good=True, fill=OK, edge=GREEN)
    p += [rect(378, 66, 552, 314, PALE, NAVY), text(398, 107, "How to teach it", 20, NAVY, "start", True)]
    for i, s in enumerate(["Sit up. Feet flat.", "Pillow over the incision, both hands on top.", "Breathe in slowly.", "Press in firmly.", "Cough once or twice, or stand, or turn.", "Let go and rest."]):
        yy = 148 + i * 38
        p += [badge(414, yy - 6, i + 1), text(444, yy, s, 17, INK, "start")]
    p += bar(398, "Chest incision: hug the pillow to the chest. Use it to laugh and sneeze too.", NAVY, PALE, size=17)
    p += [text(W / 2, 488, "Teach it before surgery, when nothing hurts.", 17, GREY)]
    save("cns17/cns17_splint_chart.svg", W, 508, "Splinting an incision",
         "No support, with a cross: a cough pulls on the two edges. Splinted, with a tick: a firm pillow or folded blanket, pressed with both hands. How to teach it: 1, sit up, feet flat. 2, pillow over the incision, both hands on top. 3, breathe in slowly. 4, press in firmly. 5, cough once or twice, or stand, or turn. 6, let go and rest. Chest incision: hug the pillow to the chest. Use it to laugh and sneeze too. Teach it before surgery, when nothing hurts.", p)

def c17_evis():
    # 17.26 the incision has opened
    p = [title("The incision has opened: the first minutes")]
    steps4 = [("Stay and call", ["Call for help and", "the surgeon now.", "Do not leave the", "client."]),
              ("Position", ["On the back, head", "of the bed low,", "knees slightly bent.", "No coughing, no", "sitting up."]),
              ("Cover", ["Sterile gauze wet", "with sterile saline,", "a dry sterile cover", "on top. Keep the", "gauze wet."]),
              ("Watch", ["Vital signs, colour,", "pain, shock. Check", "the IV works. Get", "ready for surgery."])]
    for i, (h, ls) in enumerate(steps4):
        x = 30 + i * 228
        p += card(x, 66, 208, 236, h, [], n=i + 1, fill=TINT, edge=RED)
        yy = 144
        for ln in ls: p.append(text(x + 18, yy, ln, 17, INK, "start")); yy += 25
        if i < 3: p.append(arrow_r(x + 210, 184, RED))
    p += bar(320, "Nothing by mouth. Never push anything back in.", RED, TINT)
    save("cns17/cns17_evis_chart.svg", W, 390, "The incision has opened: the first minutes",
         "Four steps. 1, stay and call: call for help and the surgeon now; do not leave the client. 2, position: on the back, head of the bed low, knees slightly bent; no coughing, no sitting up. 3, cover: sterile gauze wet with sterile saline, with a dry sterile cover on top; keep the gauze wet. 4, watch: vital signs, colour, pain and shock; check that the IV works; get ready for surgery. Nothing by mouth. Never push anything back in.", p)

def c17_measure():
    # 17.11 measure both legs
    p = [title("Measure both legs, on bare skin")]
    p += card(30, 66, 444, 160, "Knee length", [])
    p += blist(56, 144, ["Calf: around the widest part", ("Length: from the heel to just below", "the knee")], 17, 28)
    p += card(486, 66, 444, 160, "Thigh length also needs", [])
    p += blist(512, 144, ["Thigh: around the widest part", ("Length: from the heel to the fold of", "the buttock")], 17, 28)
    y = 244
    for i, s in enumerate(["The client lies down. Legs bare.", "Best time: morning, before swelling.", "Measure the left leg. Write it down.", "Measure the right leg. Write it down.",
                           "Read the maker's size chart.", "Legs differ? Use a different size for each."]):
        p += [rect(30, y, 900, 46, OK, GREEN), badge(62, y + 23, i + 1, GREEN), text(96, y + 29, s, 18, INK, "start")]; y += 54
    p += bar(y + 4, "Measure again if the leg swells, or if the stocking gets loose or tight.", RED, TINT, size=17.5)
    save("cns17/cns17_measure_chart.svg", W, y + 70, "Measuring for anti-embolism stockings",
         "Knee length: the calf, around the widest part; and the length from the heel to just below the knee. Thigh length also needs the thigh, around the widest part, and the length from the heel to the fold of the buttock. Six steps: 1, the client lies down with legs bare. 2, best time: morning, before swelling. 3, measure the left leg and write it down. 4, measure the right leg and write it down. 5, read the maker's size chart. 6, if the legs differ, use a different size for each. Measure again if the leg swells, or if the stocking gets loose or tight.", p)

def c17_apply():
    # 17.12 putting on a stocking without rolling it
    p = [title("Putting on a stocking without rolling it")]
    cards4 = [("Hand in, hold the heel", ["Put your hand in as far as the", "heel. Pinch the heel."]),
              ("Turn it inside out to the heel", ["The foot part stays inside.", "The leg part is turned back."]),
              ("Slip the foot in", ["Ease it over the toes and heel.", "The heel sits in the heel pocket."]),
              ("Draw it up the leg", ["Pull a little at a time.", "Smooth out every wrinkle."])]
    for i, (h, ls) in enumerate(cards4):
        x, y = 30 + i % 2 * 456, 66 + i // 2 * 138
        p += card(x, y, 444, 126, h, ls, n=i + 1, hsize=19)
    p += [rect(30, 348, 900, 84, TINT, RED), mark(66, 390, False),
          text(98, 382, "Never roll or fold the top down. The extra layers act like a tight band", 17.5, RED, "start", True),
          text(98, 408, "around the leg, and can cut off the blood supply. Too long? Get the right size.", 17.5, RED, "start", True)]
    save("cns17/cns17_apply_chart.svg", W, 452, "Putting on a stocking without rolling it",
         "Four steps. 1, hand in, hold the heel: put your hand in as far as the heel, and pinch the heel. 2, turn it inside out to the heel: the foot part stays inside, and the leg part is turned back. 3, slip the foot in: ease it over the toes and heel; the heel sits in the heel pocket. 4, draw it up the leg: pull a little at a time, and smooth out every wrinkle. Never roll or fold the top down. The extra layers act like a tight band around the leg, and can cut off the blood supply. Too long? Get the right size.", p)

def c17_scd():
    # 17.16 a sequential compression device, set up
    p = [title("A sequential compression device, set up")]
    rows = [("Sleeves", "On both legs, over bare skin or a smooth stocking"), ("Tubing", "No kinks, not under the leg, not across the floor"),
            ("Pump", "On the footboard, plugged in, alarms on"), ("Squeeze", "In order: ankle, then calf, then below the knee")]
    y = 66
    for i, (h, s) in enumerate(rows):
        p += [rect(30, y, 900, 52, PALE, NAVY), badge(62, y + 26, i + 1), text(96, y + 33, h, 19, NAVY, "start", True), text(220, y + 33, s, 17, INK, "start")]; y += 60
    cols = [("On", ["In bed and in the chair,", "day and night. Aim for", "18 hours or more a day."], GREEN, OK),
            ("Off", ["To walk, to wash, and for", "the skin check. Then put", "them straight back on."], AMBER, AMBT),
            ("Stop and call", ["Pain, numbness, a cold or", "blue foot, a blister, or a", "new swollen, sore leg."], RED, TINT)]
    for i, (h, ls, c, f) in enumerate(cols):
        x = 30 + i * 306
        p += [rect(x, y + 8, 288, 160, f, c), text(x + 144, y + 46, h, 20, c, bold=True)]
        for j, ln in enumerate(ls): p.append(text(x + 144, y + 82 + j * 25, ln, 17, INK))
    p += [text(W / 2, y + 204, "Both legs wear a sleeve unless the order says otherwise.", 17, GREY)]
    save("cns17/cns17_scd_chart.svg", W, y + 224, "A sequential compression device, set up",
         "Set-up checks. 1, sleeves: on both legs, over bare skin or a smooth stocking. 2, tubing: no kinks, not under the leg, not across the floor. 3, pump: on the footboard, plugged in, alarms on. 4, squeeze: in order, ankle, then calf, then below the knee. On: in bed and in the chair, day and night; aim for 18 hours or more a day. Off: to walk, to wash, and for the skin check; then put them straight back on. Stop and call for pain, numbness, a cold or blue foot, a blister, or a new swollen, sore leg. Both legs wear a sleeve unless the order says otherwise.", p)

def c17_edges():
    # 17.25 is this incision healing
    p = [title("Is this incision healing?")]
    cards4 = [(True, "Healing", ["Edges meet in a thin line.", "Slight swelling in the first days.", "Less sore each day."], None),
              (False, "Infection?", ["Colour spreads. Hot, hard, swollen.", "More pain. Pus or cloudy fluid."], "Report the same day."),
              (False, "Dehiscence", ["The edges have come apart.", "You may see pink fluid first."], "Call now."),
              (False, "Evisceration", ["Bowel or tissue comes through."], "Emergency: cover it, stay, call for help.")]
    for i, (good, h, ls, act) in enumerate(cards4):
        x, y = 30 + i % 2 * 456, 66 + i // 2 * 196
        p += card(x, y, 444, 182, h, ls, good=good, fill=OK if good else TINT, edge=GREEN if good else RED)
        if act: p.append(text(x + 20, y + 78 + len(ls) * 23 + 14, act, 17, RED, "start", True))
    p += [text(W / 2, 480, "On brown and black skin, look for any change in colour, not only red, and feel for heat and firmness.", 16.5, GREY)]
    save("cns17/cns17_edges_chart.svg", W, 500, "Is this incision healing?",
         "Four panels. Healing, with a tick: the edges meet in a thin line; slight swelling in the first days; less sore each day. Infection: colour spreads; hot, hard and swollen; more pain; pus or cloudy fluid; report the same day. Dehiscence: the edges have come apart, and you may see pink fluid first; call now. Evisceration: bowel or tissue comes through; emergency: cover it, stay, and call for help. On brown and black skin, look for any change in colour, not only red, and feel for heat and firmness.", p)

ALL = [c17_last, c17_schedule, c17_first, c17_bleeding, c17_measure, c17_apply, c17_scd, c17_fit, c17_walk, c17_splint, c17_ladder, c17_edges, c17_evis]
if __name__ == "__main__":
    names = sys.argv[1:]
    for f in ALL:
        if not names or f.__name__ in names: f()
