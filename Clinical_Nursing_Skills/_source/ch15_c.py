from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE_SHORT

ORN = "Ernstmeyer &amp; Christman (2023)"
SNP = "Standard nursing practice"
RCH = "Royal Children's Hospital Melbourne [RCH] (2023)"
NICE = "NICE (2020)"
WR = "WRHA (2026)"
TR = "TRU (2018)"
PIP = "PIDAC (2014)"
WC4 = "Orsted et al. (2025)"
WC9 = "Tecson et al. (2025)"
IW25 = "IWII (2025)"
BC = "BCPNSWC (2015)"
INE = "INESSS (2024)"

DRY = skill_open('''<p>A simple dry dressing protects a closed wound, or a shallow one that drains very little. It soaks up a few drops, stops clothing from rubbing, and keeps fingers out. You will change more of these than any other dressing.</p>
<p>It is also the moment when problems are found. <strong>Most of the skill is looking.</strong></p>{{fig:new_dressing}}''',
 "simple dressings", '''<p>Covering a closed incision, or dressing a wound that does not go below the dermis, is not a controlled act. If the wound is open below the dermis, cleansing and dressing it <strong>is</strong> one, and you need an order, a directive or the authority to initiate (see the introduction).</p>
<p>Many surgeons and hospitals want to decide on the first change themselves. Check the order before you lift a new surgical dressing.</p>''',
 ["Clean gloves, two pairs", "Sterile gloves or sterile forceps, if your policy or the client's risk calls for them", "Sterile gauze", "Sterile saline in a single-use container", "New dressing, big enough to cover at least 2.5 cm past the wound", "Gentle tape, or an adhesive dressing", "Alcohol-based hand rub", "Garbage bag", "Pain relief, if it is needed"]) + '''
<h2 id="{ID}-evidence">When to change it, and when to leave it alone</h2>
<ul>
<li><strong>The first surgical dressing usually stays on for 48 to 72 hours.</strong> By then, new skin cells have closed the surface (Tecson et al., 2025). Change it sooner if it is soaked, loose or dirty, or if you suspect a problem.</li>
<li><strong>For the first 48 hours after surgery, use sterile technique</strong> (Table 15.3). If the incision needs cleaning, use sterile saline, and never touch the part that goes on the wound (National Institute for Health and Care Excellence [NICE], 2020; Tecson et al., 2025). Wear sterile gloves, or use sterile forceps, as your policy says.</li>
<li><strong>After 48 hours, most clean, dry incisions do not need a dressing.</strong> Three small trials, with 280 people, found no harm when dressings came off within 48 hours, but the evidence was very weak (Toon, Lusuku, et al., 2015). Clothing that rubs, a skin fold or a worried client are good reasons to keep one.</li>
<li><strong>Most clients may shower after 48 hours.</strong> The surgeon decides, because drains, implants and skin grafts change the answer (Tecson et al., 2025). The British guideline gives the same time (NICE, 2020). The only trial, of 857 people who had a small skin growth cut out, found no more infections with early bathing (Toon, Sinha, et al., 2015).</li>
<li><strong>No dressing type has been proven to prevent surgical infection</strong> (Dumville et al., 2016). A dressing that is intact matters more than its brand.</li>
<li><strong>Most closed incisions do not need to be cleaned.</strong> Hard rubbing can open the edge and push germs in (Tecson et al., 2025). Clean only to remove dried blood or drainage.</li></ul>
{{fig:clean}}
''' + table("Table 15.11 What a closed incision should look like", ["Days after surgery", "Expected", "Report"], [
  ("1 to 4", "Edges touch. A thin pink or slightly darker line (<a href=\"#fig-incision\">{{ref:incision}}</a>). Mild swelling. Drainage slows, and changes from red to pink to clear", "Soaked dressing, or drainage that starts again. Severe or growing pain. Gap in the line"),
  ("5 to 9", "Surface closed. No drainage by about day 5. You can feel a firm <strong>healing ridge</strong> along the line", "Any new drainage. No ridge. Edges that pull apart. Heat, pus or smell"),
  ("10 and later", "Closed, flat and less tender. The colour slowly fades", "Any opening, or any drainage at all"),
 ], "Source: Tecson et al. (2025). An incision most often opens 5 to 8 days after surgery. On dark skin, the line may look purple or darker than the skin, and not pink.") + '''
{{fig:incision}}
{{fig:old_dressing}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.12 Changing a simple dry dressing (★ critical step)", [
  (False, "Check the order: which dressing, how often, and <strong>whether you may remove the first one</strong>. Look up the operation date, any drain, and allergies to tape or latex.", "Some surgeons need to see the wound first.", "Agency policy; " + WC9),
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Ask about pain. <strong>Give pain relief early enough to work.</strong>", "A client in pain tenses and moves.", WC4 + "; " + IW25),
  (False, "Raise the bed, light the area, and uncover only what you need. Choose clean or sterile technique by risk (introduction), and set up your supplies on a clean surface.", "You protect your back, and the client's dignity.", SNP),
  (False, "Clean your hands, and put on clean gloves. Loosen the tape toward the wound, low and slow. Hold the skin down with your other hand (<a href=\"#fig-old_dressing\">{{ref:old_dressing}}</a>).", "Pulling away from the wound can open it. Lifting tape straight up tears skin.", SNP),
  (True, "Lift the dressing off. <strong>If it sticks, wet it with saline and wait.</strong> If there is a drain, look for the tube before you pull.", "Ripping takes off new skin. A drain that is pulled out can leave blood trapped under the wound.", WC4 + "; " + RCH),
  (False, "Look at the old dressing: how much, what colour, any smell. Throw it out.", "It shows what the wound has been doing.", BC + "; " + IW25),
  (True, "<strong>Take off the gloves, clean your hands, and put on new gloves</strong> (sterile, if you chose sterile technique).", "These gloves have just touched the dirtiest part.", IW25 + "; " + PIP),
  (True, "<strong>Assess before you cover:</strong> edges, closures, drainage, colour, heat, swelling and pain. Compare with the last note.", "Signs of infection, or of a wound that is opening, are easy to miss. You may be the only person to see it today.", WC9),
  (False, "If cleaning is needed, wet the gauze with sterile saline. Clean along the incision first, then beside it (<a href=\"#fig-clean\">{{ref:clean}}</a>). Use <strong>a new gauze for each stroke</strong>. Clean a drain site in circles, from the drain outward.", "You move from the cleanest part to the dirtiest, and never back.", SNP),
  (False, "Pat the skin around it dry.", "Tape does not hold on wet skin, and damp skin breaks down.", SNP),
  (True, "Hold the new dressing by its edges. <strong>Do not touch the side that goes on the wound.</strong> Lay it down once, and do not slide it (<a href=\"#fig-new_dressing\">{{ref:new_dressing}}</a>).", "The part that touches the wound stays sterile.", NICE + "; Rowley &amp; Clare (2019)"),
  (False, "Tape the edges without stretching the tape or the skin. Write the date, time and your initials on it.", "Stretched tape pulls, and raises blisters.", "Standard nursing practice"),
  (False, "Take off your gloves, clean your hands, and complete your after-care routine (Section 1.1). Chart it.", "The next nurse needs today's picture.", PIP),
 ]) + box("safety", "Blood coming through a new surgical dressing", '''<p>Do not just take it off. Put on gloves, and press if there is active bleeding. Add more dressing on top, mark the edge of the stain with the time, and check the vital signs. Call the surgeon if it keeps spreading or soaks through, or if the pulse climbs or the blood pressure drops (Chapter 17).</p>''') + box("life", "dressings at every age", '''<ul>
<li><strong>Newborns and infants:</strong> use as little adhesive as you can. Their skin tears easily, and takes in more of what you put on it.</li>
<li><strong>Children:</strong> let the child help to peel the edge, or cover a doll first.</li>
<li><strong>Older adults:</strong> use silicone tape or a soft wrap, and not strong adhesive. A skin tear from tape is a new wound, caused by care (Section 15.6).</li>
<li><strong>Under a fold:</strong> an incision below the abdomen or a breast stays damp. Keep it dry, and look every day.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> an incision that has opened, bleeding that does not stop with pressure, or signs of spreading infection.</li>
<li><strong>The same shift:</strong> new drainage after it had stopped, local signs of infection, a missing staple or suture with a gap, or blisters under the tape.</li>
<li><strong>Fever in the first 48 hours</strong> is less likely to come from the wound (Tecson et al., 2025). Look for other causes, and report it all the same.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1020 Day 3 after R hip surgery. Original dressing removed as ordered: 2 cm dry brown stain. Incision 14 cm, edges approximated, 18 staples intact. No drainage, warmth or odour. Mild swelling. Pain 2/10. Not cleansed, no debris. Dry dressing applied at client's request, clothing rubs. Taught signs of infection; client repeated three. ——— C. Nakagawa, RPN") + '''
<p class="small"><strong>Approximated</strong> means that the edges touch.</p>'''

IRRIG = skill_open('''<p><strong>Irrigation</strong> washes a wound with a gentle, steady stream. It clears out loose debris, bacteria and old dressing without scraping. <strong>Packing</strong> loosely fills a deep space, so that fluid can drain and the wound closes from the bottom up. If the top closes first, it traps fluid, and an abscess can form underneath.</p>
<p>These two skills carry the greatest risk in this chapter: fluid that goes in and does not come out, and packing that is left behind.</p>''',
 "irrigation and packing", '''<p>Irrigating, probing and packing a wound below the dermis are <strong>controlled acts</strong> (O. Reg. 275/94, ss. 14, 15, 15.1). ''' + INITIATE_SHORT + '''</p>
<p>The order or care plan names the solution, the packing, the cover dressing and how often. Cutting away dead tissue with a blade needs extra education and is not taught here. Consult the wound care nurse or the prescriber when the wound has a tunnel, or bone, tendon or a surgical implant shows.</p>''',
 ["Ordered solution at room or body temperature, usually sterile saline", "30 or 35 mL syringe with a blunt 18 or 19 gauge tip or catheter. Never a sharp needle", "Basin, and a waterproof pad", "Clean gloves, several pairs, and sterile gloves if needed", "Gown, and a mask with eye protection, or a face shield", "Ruler and sterile swabs", "Ordered packing, as one continuous piece", "Sterile scissors and forceps", "Barrier film for the skin, and a cover dressing", "Pain relief, given early enough to work"]) + '''
<h2 id="{ID}-evidence">What the evidence says</h2>
<p><strong>Which fluid?</strong> Use something that cleans and does not harm cells.</p>
''' + table("Table 15.13 Choosing a cleansing solution", ["Solution", "Use", "Care"], [
  ("Sterile saline 0.9%", "Any wound. First choice for new incisions, deep wounds, and clients with weak defences", "Single-use if you can. For one client only, and discard within 24 hours"),
  ("Drinkable tap water", "Chronic or low-risk open wounds. Useful at home", "Run the cold tap first. Warm the water after. Not for a wound into a body cavity"),
  ("Antiseptic cleanser", "A wound with local infection, when it is ordered", "Follow the soak time on the label. Stop when the infection is controlled"),
  ("Strong or undiluted antiseptic", "Not unless it is ordered", "Some can harm healthy tissue at high strengths"),
 ], "Sources: BCPNSWC (2015); IWII (2025); Orsted et al. (2025). A Cochrane review could not say whether tap water changes the infection rate compared with saline: the risk ratio was 0.84, with a range from 0.59 to 1.19 (Fernandez et al., 2022).") + '''
<p>Sources do not agree on how long to run the tap. One says 15 to 30 seconds (Tecson et al., 2025), and another says 2 to 5 minutes (IWII, 2025). Follow your policy.</p>
<p><strong>How hard?</strong> You will hear "8 to 15 psi". Psi means pounds per square inch, a measure of pressure. The goal is a stream strong enough to lift debris, and too gentle to drive it deeper. A <strong>30 or 35 mL syringe with an 18 or 19 gauge tip</strong> gets you there. Published ranges differ: 4 to 15 (Orsted et al., 2025), 7 to 12 (Tecson et al., 2025) and 8 to 15 psi (IWII, 2025). Above 15 calls for great care. For fragile skin, stay at 8 or less (Orsted et al., 2025). A smaller syringe makes <em>more</em> pressure, not less.</p>
{{tab:irrigate}}
<p><strong>To pack or not?</strong> For many years, drained skin abscesses were packed as a routine. Eight small trials, with 485 people, found similar healing without packing, and less pain (Tecson et al., 2025). Ask whether the packing is still needed. When a wound is packed, <strong>tight packing slows healing</strong>.</p>
<p><strong>No more wet-to-dry.</strong> Letting moist gauze dry in the wound and then pulling it out was once routine. It removes healthy tissue along with the dead, and it hurts. Wounds Canada strongly discourages it, and the British Columbia guideline says that it must not be used (BCPNSWC, 2015; Orsted et al., 2025). If you see it ordered, ask the prescriber or the wound nurse about a moist dressing instead.</p>
''' + box("safety", "When not to irrigate", '''<ul>
<li><strong>You cannot see the base, or do not know where a tunnel ends.</strong> Fluid can go into a body cavity (BCPNSWC, 2015; WRHA, 2026).</li>
<li><strong>A sutured or stapled incision has a small opening.</strong> Call the surgeon first. Irrigating can push germs into deeper layers (Tecson et al., 2025).</li>
<li><strong>The wound is covered by dry, stable eschar.</strong> Leave it dry (BCPNSWC, 2015).</li>
<li><strong>The wound is bleeding actively.</strong> Press, and call.</li></ul>''') + '''
{{fig:pack_change}}
{{fig:packing_photo}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.15 Irrigating and packing a wound (★ critical step)", [
  (False, "Check the order or your authority to initiate. Read the last note: size, tunnels, and <strong>how many pieces of packing went in</strong>.", "You must take out the same number.", BC + "; CNO ({y:scope})"),
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "<strong>Give pain relief, and wait until it works.</strong>", "This hurts more than most dressing changes.", WC4 + "; " + IW25),
  (False, "Choose clean or sterile technique by risk (introduction). Set up your supplies, and draw up the solution, at room or body temperature. Position the client so that fluid will run out, and put the pad and basin below the wound.", "Cold fluid hurts, and cools the wound. Gravity carries the fluid out.", IW25 + "; " + WC4),
  (True, "Clean your hands. Put on <strong>a gown, protection for your eyes and face, and gloves</strong>.", "Irrigation splashes.", IW25 + "; " + WR + "; " + PIP),
  (True, "Take off the old dressing and the packing (<a href=\"#fig-pack_change\">{{ref:pack_change}}</a>). Wet it if it sticks. <strong>Count the pieces against the last note.</strong>", "A piece left behind causes infection, and keeps the wound open.", BC + "; " + WC9),
  (False, "Take off your gloves, clean your hands, and put on new gloves. Check that the basin is still below the wound.", "The first pair is soiled.", IW25 + "; " + PIP),
  (True, "<strong>Look for the base, and check for tunnels.</strong> If you cannot find the end, do not irrigate. Ask.", "All of the fluid that goes in must be able to come out.", BC + "; " + WR),
  (True, "Hold the tip <strong>about 10 to 15 cm above the wound</strong>, and press steadily. Never push the tip into the tissue, and never force the fluid. Work from clean to dirty.", "Force can drive germs deeper, and can open tissue layers.", BC + "; " + WR),
  (False, "Continue until the fluid runs clear. Help the client to turn, and press gently over any undermined edge, so that the fluid comes out.", "Trapped fluid feeds infection.", WC9),
  (True, "<strong>Compare the amount that came back with the amount that you put in.</strong> If fluid has stayed inside, stop, and report it right away.", "No later step finds trapped fluid.", WC9 + "; " + WR),
  (False, "Pat the skin around it dry. Protect it with barrier film. Assess and measure (Section 15.3).", "A clean wound shows you the truth.", IW25),
  (False, "Take off your gloves, clean your hands, and put on new gloves (sterile, if you chose sterile technique).", "The last pair is soiled.", IW25 + "; " + PIP),
  (True, "Moisten or prepare the packing as ordered. With forceps or a swab, <strong>lay it in loosely, so that it touches every wall (<a href=\"#fig-packing_photo\">{{ref:packing_photo}}</a>).</strong> Do not cover healthy skin with it.", "Too tight cuts off blood flow, hurts and slows healing. A gap holds fluid.", WC9 + "; " + BC),
  (False, "<strong>Use one piece if you can. Leave a tail that you can see, and fasten it to the skin.</strong>", "The next nurse must be able to find it.", WC9 + "; " + BC),
  (False, "Apply the cover dressing. Write on it the date, your initials and <strong>the number of pieces inside</strong>.", "The count has to travel with the client.", "Standard nursing practice"),
  (True, "Take off your protective equipment, and clean your hands. Complete your after-care routine (Section 1.1). <strong>Chart the pieces out and the pieces in.</strong>", "A count that is not written down does not exist.", BC + "; " + WC9),
 ]) + '''<p class="small">Sources differ on the distance. The British Columbia guideline says 10 to 15 cm (BCPNSWC, 2015), and Winnipeg says 10 cm (WRHA, 2026). Some older textbooks say 2.5 cm. The longer distance keeps the tip out of the wound.</p>
''' + box("judge", "The numbers do not match", '''<p>Yesterday's note says "2 pieces in". You find one. What now?</p>
<ol><li>Look in the old dressing, the bed and the garbage. Ask the client whether a piece fell out and whether they <em>saw</em> it.</li>
<li>Look again in the wound, with good light. Do not dig.</li>
<li>If you still cannot account for it, <strong>tell the prescriber the same day</strong>, so that the wound can be examined. Do not pack over it and hope (Tecson et al., 2025).</li>
<li>Chart it, and complete an incident report.</li></ol>''') + box("life", "irrigation and packing at every age", '''<ul>
<li><strong>Children:</strong> plan the pain relief with the prescriber. Never hold a child down for a procedure that can wait for better pain control.</li>
<li><strong>Older adults and newborns:</strong> fragile tissue needs low pressure, at 8 psi or less.</li>
<li><strong>At home:</strong> a hand-held shower can clean a chronic wound, if the prescriber or the wound nurse agrees. Teach the family to clean the shower afterward.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> fluid that went in and did not come out; bleeding that does not stop; stool, bile or urine in the wound; sudden severe pain; a wound that has opened into a cavity.</li>
<li><strong>The same day:</strong> a missing piece of packing, a new tunnel, bone that you can feel, or signs of infection.</li></ul>
''' + sbar("\"This is Claire Nakagawa, RPN in home care. I can't account for a piece of packing in Mr. Olafsson's wound.\"",
 "\"He has an open abscess on his right buttock, drained 6 days ago. Yesterday's note says that 2 pieces of ribbon gauze went in.\"",
 "\"I found 1 piece today. He says that nothing fell out. I checked the dressing and the bed. The wound is 3 cm deep, with a 2 cm tunnel at 4 o'clock that I can't see into. No fever. Pain is 3 out of 10.\"",
 "\"I have not packed it again. I covered it with a moist dressing. He needs someone to examine the wound today. Can you see him, or should he go to the clinic?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1340 Hydromorphone 1 mg PO given 1300 as ordered, pain 2/10 before care. Abdominal wound, open, below dermis; care per order. 1 piece ribbon gauze removed (1 recorded in). Irrigated with 120 mL NS, 35 mL syringe and 19 G tip; returns clear, all fluid recovered. 6.0 x 3.0 x 2.5 cm, base visible, no tunnel. Bed 90% granulation, 10% slough. Skin around intact. 1 piece ribbon gauze, 30 cm, moistened with NS, laid in loosely, tail taped at 6 o'clock. Foam cover. Pain 3/10 during care. ——— C. Nakagawa, RPN")

MOIST = skill_open('''<p>New skin cells need water to move. A <strong>moisture-retentive dressing</strong> keeps the wound as moist as the surface of your eye: not wet, and not dry. Compared with gauze, these dressings stay on longer, hurt less when they come off, and keep germs out better (Orsted et al., 2025).</p>
<p>You do not need to know 200 brand names. You need to know seven families, and one question: <strong>how much is this wound draining?</strong></p>''',
 "advanced dressings", '''<p>Putting a dressing on a wound that does not go below the dermis is not a controlled act. Below the dermis it is, and you need an order, a directive, or the authority to initiate outside a hospital (O. Reg. 275/94, ss. 14, 15, 15.1).</p>
<p>In practice, the wound care nurse or the prescriber often writes the plan, and the RN or RPN carries it out, watches the wound and says when the plan needs to change.</p>''',
 ["Ordered dressing, in a size that covers past the edge of the wound", "Cover dressing, if the first layer needs one", "Sterile saline and gauze", "Clean gloves, three pairs, or sterile gloves for the last pair", "Barrier film for the skin around the wound", "Ruler", "The maker's instructions, if the product is new to you"]) + '''
<h2 id="{ID}-evidence">Choosing the dressing</h2>
{{tab:moisture}}
''' + table("Table 15.17 Seven dressing families", ["Family", "Good for", "Do not use, or take care"], [
  ("Clear film", "Shallow wounds with no drainage. Holding another dressing in place", "Draining, deep or infected wounds. Skin tears. Can tear fragile skin"),
  ("Hydrocolloid", "Shallow wounds with a little or moderate drainage (<a href=\"#fig-hydrocolloid\">{{ref:hydrocolloid}}</a>)", "Infected wounds, heavy drainage, narrow tunnels. Skin tears. Can tear fragile skin"),
  ("Hydrogel", "Dry wounds. Adds water (<a href=\"#fig-hydrogel\">{{ref:hydrogel}}</a>). Soothes", "Moderate or heavy drainage. Dry black tissue with poor blood flow"),
  ("Foam", "Moderate to heavy drainage. Cushions (<a href=\"#fig-foam\">{{ref:foam}}</a>). Kind to fragile skin with a silicone border", "Dry wounds. Does not take pressure off a heel or a foot"),
  ("Alginate", "Moderate to heavy drainage. Fills space. Helps to stop small bleeding (<a href=\"#fig-alginate\">{{ref:alginate}}</a>)", "Dry wounds, narrow tunnels, heavy bleeding. Needs a cover. Count the pieces"),
  ("Gelling fibre (hydrofibre)", "Moderate to heavy drainage. Fills space and holds together as a gel", "Dry wounds, narrow tunnels. Needs a cover"),
  ("Antimicrobial: silver, iodine, medical honey, PHMB", "Local infection, or high risk of it. Review at 2 weeks", "Never mix two. Take silver off for an MRI or radiation. Iodine: not for skin tears. Ask about thyroid or kidney disease, pregnancy, breastfeeding, lithium and thyroid scans"),
 ], "Sources: Canadian Association of Wound Care (2018); Institut national d'excellence en santé et en services sociaux [INESSS] (2024); Nokaneng et al. (2025); Orsted et al. (2025). PHMB is polyhexamethylene biguanide, an antiseptic. <strong>Gauze</strong> is cheap and easy to find, but it dries out, sticks, and needs changing often.") + '''
<p>Under a moist dressing, the body's own enzymes soften dead tissue. This is called <strong>autolytic debridement</strong> (INESSS, 2024).</p>
<p><strong>Is one family better?</strong> For pressure injuries, a Cochrane review of 51 trials could not say which dressing heals best (Westby et al., 2017). For venous leg ulcers, silver dressings may help, but the evidence is weak (Norman et al., 2018). So choose by drainage, depth, skin, pain, and how long the dressing can stay on.</p>
{{fig:hydrocolloid}}
{{fig:bubble}}
{{fig:foam}}
{{fig:alginate}}
{{fig:hydrogel}}
<h3>How long can it stay on?</h3>
<p>Change a dressing because of <strong>what you see</strong>, not because it is Tuesday (Orsted et al., 2025). Change it when it is loose, leaking or more than half soiled (INESSS, 2024). Otherwise leave it, up to the maker's limit. For films, foams, hydrocolloids and alginates, that is often up to 7 days. Gels on dead tissue need changing every 2 days. Each change cools the wound, and disturbs new cells.</p>
''' + box("safety", "When a wound should stay dry", '''<p>Moist healing needs blood flow. If a heel or a foot has <strong>hard, dry, black eschar that is firmly attached, with no softness or drainage, and no colour change or heat in the skin around it</strong>, and blood flow is poor, the eschar is a natural cover. <strong>Keep it dry. Do not soften it, soak it or cut it</strong> (BCPNSWC, 2015; Norton et al., 2025). Take all pressure off it, and look at it every day.</p>
<p>If it turns soft, wet or smelly, or if the skin at the edge changes colour or feels hot, report it right away. It is no longer stable, and it may be infected.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.18 Applying a moisture-retentive dressing (★ critical step)", [
  (True, "Check the order and the last note. Ask about <strong>allergies</strong> to adhesive, silver, iodine or honey.", "Dressings are treatments, and can cause reactions.", INE),
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Give pain relief early enough to work.", "Adhesive and cleaning both hurt.", WC4),
  (False, "Put on clean gloves. Loosen one corner. Stretch film and hydrocolloid <strong>sideways, along the skin</strong>. Do not lift straight up.", "Stretching breaks the seal, and protects the skin.", INE),
  (True, "<strong>Look before you wet anything.</strong> If you see dry, hard, black eschar, or if the notes describe it or say that blood flow is poor, stop. Do not wet it, clean it or put on gel. Ask the wound nurse or the prescriber first.", "Softening it opens the way for infection, in a limb that may not have the blood flow to heal. The plan may be to keep the wound dry.", BC + "; Norton et al. (2025)"),
  (True, "If it sticks, wet it with saline. Take out all of the filler, and <strong>count the pieces</strong>.", "Alginate breaks up, and can leave bits behind. Anything left in the wound can cause infection.", INE + "; " + BC),
  (False, "Change your gloves, with hand hygiene between. <strong>Clean the wound, and then judge it</strong> (Section 15.5).", "The gel under a hydrocolloid looks and smells like pus (<a href=\"#fig-bubble\">{{ref:bubble}}</a>). Clean it off first.", INE + "; " + WC4),
  (False, "Assess and measure. <strong>Does this dressing still fit the wound?</strong> Look at the drainage, and at the skin around it.", "The wound changes. White, soggy skin means too wet. A stuck dressing means too dry.", WC4 + "; " + INE),
  (False, "Take off your gloves, clean your hands, and put on new gloves (sterile, if you chose sterile technique).", "The last pair is soiled.", IW25 + "; " + PIP),
  (False, "Dry the skin around the wound. Apply barrier film, and let it dry.", "Adhesive holds better, and drainage does less harm.", INE),
  (False, "Fill deep space loosely with the ordered filler. Keep alginate and fibre off healthy skin. Spread gel about 5 mm thick, on the wound only.", "Wet filler on healthy skin makes it soggy.", INE),
  (False, "Choose a dressing that goes <strong>at least 2.5 cm past the edge</strong> of the wound. Smooth it from the centre outward. Hold your warm hand on a hydrocolloid for a minute or so.", "A good seal keeps moisture in, and germs out.", INE + "; standard nursing practice"),
  (False, "Write on it the date, your initials, and the number of pieces inside.", "Someone will wonder in 5 days.", "Standard nursing practice"),
  (False, "Plan the next change by what you expect to see. Teach the client <strong>when to call: leaking, loose, more pain, fever or a new smell after cleaning</strong>.", "A long wear time is safe only if somebody is watching.", WC4),
  (False, "Complete your after-care routine (Section 1.1). Chart the wound, the dressing and the reason for any change.", "It shows the next nurse why you switched.", WC4),
 ]) + box("safety", "Skin tears: save the flap", '''<p>A <strong>skin tear</strong> is a wound from a bump, a pull, rough handling or tape. In four long-term care homes in Canada, about 1 in 5 residents had one. These steps are from an international panel (Nokaneng et al., 2025). If the tear goes below the dermis, its care is a controlled act (Table 15.2).</p>
<ol>
<li><strong>Stop the bleeding.</strong> Press gently with a non-stick pad, and raise the limb if you can. Dry gauze sticks to the flap.</li>
<li><strong>Clean it gently,</strong> and pat the skin around it dry. Do not rub.</li>
<li><strong>Ease the flap back</strong> over the wound with a gloved finger and a moist cotton swab. Do not stretch it. If the flap is dead, leave it, and ask the wound nurse.</li>
<li><strong>Name the type,</strong> and measure the wound. Type 1: no skin is lost, and the flap can cover the wound. Type 2: part of the flap is lost. Type 3: all of the flap is lost.</li>
<li><strong>Cover it with a silicone dressing.</strong> Draw an arrow on the dressing to show which way to take it off, so that the flap is not pulled up. Chart this too.</li>
<li><strong>Ask what caused it,</strong> and fix that. Ask about tetanus vaccine. Report a new tear the same shift.</li></ol>
<p><strong>Do not use</strong> adhesive strips, film or hydrocolloid with a strong adhesive, iodine, or plain gauze on a skin tear. On a lower leg, ask whether swelling and blood flow have been assessed. A skin tear should close in about 2 to 3 weeks. If it is getting worse or not healing, call the wound nurse.</p>''') + box("teach", "\"My mother always said to let it breathe\"", '''<p>Many people grew up leaving wounds open to dry. Do not laugh at it. Try: "Skin heals from the edges in, and the cells need to slide across. They slide better when it's moist. A scab is like a wall in their way. This dressing keeps the wound moist, and keeps germs out." Then explain the white bubble before it appears, so that nobody peels the dressing off at midnight.</p>''') + box("life", "dressing choices at every age", '''<ul>
<li><strong>Newborns:</strong> avoid strong adhesive. Take great care with iodine under 6 months of age.</li>
<li><strong>Older adults:</strong> use silicone dressings on thin skin. A skin tear needs care of its own: see the box in this section.</li>
<li><strong>Diabetes:</strong> foam on the sole of the foot is not pressure relief. The client also needs footwear that takes the load off.</li>
<li><strong>Pregnancy and breastfeeding:</strong> do not use iodine dressings (Canadian Association of Wound Care, 2018).</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> signs of spreading infection; dry eschar that has become soft, wet or smelly, or has a hot or discoloured edge; a rash, hives or trouble breathing after a new product.</li>
<li><strong>At the next chance, the same day:</strong> a dressing that fails before its time, soggy skin, more pain, or no progress after 2 weeks of an antimicrobial dressing.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1500 L lower leg wound, not below dermis. Hydrocolloid off after 3 days, leaking at lower edge. White gel under dressing; clear after cleansing with NS, no odour. 2.5 x 2.0 x 0.1 cm (5 days ago 3.0 x 2.5). Bed 100% granulation. Skin below wound white and soft for 1 cm, drainage now moderate. Wound nurse H. Abebe, RN, consulted 1510: changed to silicone-border foam. Barrier film applied. Next change in 3 to 4 days or if leaking. Client can state when to call. ——— C. Nakagawa, RPN")
