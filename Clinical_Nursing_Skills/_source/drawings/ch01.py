"""Original drawings for Chapter 1: python drawings\\ch01.py"""
import math
from svgkit import *

# 1. fictional identification band
p = [text(480, 40, "Which parts of the band identify the client?", 24, bold=True),
     '<path d="M40,150 h880 v150 h-880 z" fill="#ffffff" stroke="#1E3A5F" stroke-width="3"/>',
     '<circle cx="70" cy="225" r="9" fill="#ffffff" stroke="#1E3A5F" stroke-width="2"/><circle cx="890" cy="225" r="9" fill="#ffffff" stroke="#1E3A5F" stroke-width="2"/>',
     text(110, 190, "SAMPLE, Rosalind Anne", 26, "#111111", "start", True), text(110, 228, "DOB: 1951-MAR-14", 22, "#111111", "start"),
     text(110, 264, "MRN: 0000-1234", 22, "#111111", "start"), text(400, 264, "Rm 412, Bed 2", 22, "#111111", "start"), text(400, 228, "ALLERGY: penicillin", 22, RED, "start", True)]
x = 640
for i, w in enumerate([4, 2, 6, 3, 2, 5, 2, 3, 6, 2, 4, 3, 2, 6, 3, 2, 4, 2, 5, 3, 2, 4, 6, 2, 3]):
    if i % 2 == 0: p.append(f'<rect x="{x}" y="180" width="{w*1.7:.1f}" height="80" fill="#111111"/>')
    x += w * 2.3
p += [arrow(200, 112, 200, 160, GREEN), text(200, 100, "Full name: identifier", 18, GREEN, bold=True),
      arrow(296, 345, 296, 238, GREEN), text(280, 370, "Date of birth: identifier", 18, GREEN, bold=True),
      '<path d="M120,395 V272" stroke="#2F6B4F" stroke-width="3" marker-end="url(#a2F6B4F)"/>', text(60, 420, "Medical record number: identifier", 18, GREEN, "start", True),
      arrow(470, 420, 470, 274, RED), text(480, 445, ["Room and bed: NOT an identifier", "(clients move)"], 18, RED, bold=True),
      arrow(520, 112, 520, 206), text(520, 100, "Alert, not an identifier", 18, bold=True),
      arrow(735, 345, 735, 268), text(760, 370, ["Barcode: lets a scanner match the", "band to the order. Still ask the client."], 18, bold=True)]
save("cns01/cns01_wristband.svg", 960, 490, "Client identifiers on an identification band", "A fictional identification band. The full name, date of birth and medical record number are identifiers. The room and bed number is not an identifier, because clients move. The allergy is an alert. The barcode lets a scanner match the band to the order, but the nurse still asks the client.", p)

# 2. scope decision
W = 960
p = [text(W/2, 36, "Can I do this activity for this client, here and now?", 24, bold=True)]
rows = [("AUTHORITY", "Is it a controlled act? If so, do I have an order or directive, or may I initiate it in this setting?"),
        ("CONTEXT", "Does my employer’s policy allow it here? Are the equipment, the time and the help I may need available?"),
        ("COMPETENCE", "Do I have the knowledge, skill and judgment, including for what could go wrong?"),
        ("CLIENT", "Does the client’s condition call for it now, and have I obtained informed consent?")]
y = 60
for i, (h, q) in enumerate(rows):
    p += [rect(40, y, 590, 92), text(60, y + 29, f"{i+1}. {h}", 18, anchor="start", bold=True), text(60, y + 55, q, 16, GREY, "start", wrap=72)]
    p += [arrow(632, y + 46, 702, y + 46, RED), text(666, y + 36, "No", 16, RED, bold=True)]
    if i < 3: p += [arrow(335, y + 93, 335, y + 118, GREEN), text(352, y + 113, "Yes", 16, GREEN, "start", True)]
    y += 120
p += [boxed(706, 60, 224, 452, ["STOP", "", "Do not do it yet.", "", "Consult: the RN,", "the prescriber, the", "charge nurse or", "your instructor.", "", "Get the order, the", "help or the learning", "you need, or have", "care transferred."], 17, TINT, RED, RED, True),
      arrow(335, 514, 335, 540, GREEN), text(352, 534, "Yes to all four", 16, GREEN, "start", True),
      boxed(40, 542, 890, 52, "Go ahead. Monitor the client, manage the outcome and document.", 19, "#EAF3EE", GREEN, GREEN, True)]
save("cns01/cns01_scope_decision.svg", W, 612, "Deciding whether an activity is in your scope", "A flow chart with four questions: authority, context, competence and client. If every answer is yes, go ahead, monitor the client, manage the outcome and document. If any answer is no, stop, consult, and get the order, help or learning you need, or have care transferred.", p)

# 3. 24-hour clock
p = [text(480, 38, "Reading the 24-hour clock", 24, bold=True), f'<circle cx="330" cy="300" r="225" fill="{PALE}" stroke="{NAVY}" stroke-width="4"/>']
for h in range(1, 13):
    a = math.radians(h * 30 - 90)
    p.append(text(round(330 + 190 * math.cos(a)), round(300 + 190 * math.sin(a) + 9), str(h), 26, bold=True))
    pm = "0000" if h == 12 else f"{h+12}00"
    p.append(text(round(330 + 140 * math.cos(a)), round(300 + 140 * math.sin(a) + 7), pm, 18, RED, bold=True))
p += [f'<line x1="330" y1="300" x2="405" y2="257" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/><line x1="330" y1="300" x2="330" y2="192" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/><circle cx="330" cy="300" r="9" fill="{NAVY}"/>',
      text(600, 130, "Outer numbers: the usual clock", 18, anchor="start", bold=True), text(600, 158, "Inner numbers: hours after noon", 18, RED, "start", True),
      text(600, 205, ["1:00 a.m. to 11:59 a.m.", "write 0100 to 1159"], 18, GREY, "start"), text(600, 270, ["12:00 noon", "write 1200"], 18, GREY, "start"),
      text(600, 335, ["1:00 p.m. to 11:59 p.m.", "add 12 to the hour: 1300 to 2359"], 18, GREY, "start"), text(600, 400, ["12:00 midnight", "write 0000 (or 2400, as your agency directs)"], 18, GREY, "start"),
      text(600, 470, ["This clock shows 2 o’clock:", "0200 at night, 1400 in the afternoon."], 18, NAVY, "start", True)]
save("cns01/cns01_clock24.svg", 1000, 545, "The 24-hour clock", "A clock face. The outer ring shows 1 to 12. The inner ring shows the 24-hour times after noon, from 1300 at the 1 position to 2300 at the 11 position, with 0000 at the 12 position. The hands show 2 o'clock, which is 0200 at night or 1400 in the afternoon.", p)

# 4. teach-back loop
p = [text(480, 38, "Teach-back: check your explanation, not the client’s memory", 24, bold=True),
     boxed(50, 80, 250, 110, ["1. Explain", "one to three points in", "plain language"], 18), boxed(355, 80, 250, 110, ["2. Ask", "“Tell me in your own words", "what I am going to do.”"], 18), boxed(660, 80, 250, 110, ["3. Listen", "Is it clear and", "complete?"], 18),
     arrow(302, 135, 350, 135), arrow(607, 135, 655, 135),
     boxed(660, 262, 250, 90, ["Yes: go on to the next", "point, or begin"], 18, "#EAF3EE", GREEN, GREEN, True), arrow(785, 192, 785, 257, GREEN),
     boxed(205, 262, 350, 90, ["No: explain again a different way,", "then ask again"], 18, TINT, RED, RED, True),
     f'<path d="M664,192 C652,270 628,307 562,307" fill="none" stroke="{RED}" stroke-width="3" marker-end="url(#aB3261E)"/>', f'<path d="M203,307 C130,307 120,260 150,196" fill="none" stroke="{RED}" stroke-width="3" marker-end="url(#aB3261E)"/>']
save("cns01/cns01_teachback.svg", 960, 375, "The teach-back loop", "A loop of three steps: explain one to three points in plain language; ask the client to say in their own words what you are going to do; listen. If it is clear and complete, go on. If not, explain again a different way and ask again.", p)
