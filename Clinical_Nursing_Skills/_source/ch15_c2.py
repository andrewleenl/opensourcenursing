from lib import steps, box, table, doc, sbar, skill_open

ORN = "Ernstmeyer &amp; Christman (2023)"
TR = "TRU (2018)"
PIP = "PIDAC (2014)"
WC9 = "Tecson et al. (2025)"
AHS = "AHS (2022)"
RCH = "RCH (2023)"
RP = "PIDAC (2025)"
WA = "WACHS (2022)"
NB = "NHS Borders (2025)"
KCI = "KCI (2007)"
LAU = "CISSS des Laurentides (2021)"
SNP = "Standard nursing practice"
ONT = "Ontario Health atHome North East (2024)"
SHS = "Southern Health-Santé Sud (2022)"

DRAINS = skill_open('''<p>After some operations, fluid collects in the space that is left. A <strong>surgical drain</strong> lets it out, so that it does not press on the incision or become infected. The drain also tells you what is happening inside. A sudden change in colour or amount is often the first sign of bleeding or a leak.</p>
<p>Your job is simple to describe: <strong>empty it, measure it, look at it, and turn the suction back on.</strong> The last part is the one that gets forgotten.</p>{{fig:redon}}''',
 "emptying a drain", '''<p>Emptying and measuring a drain is not a controlled act. Follow the care plan and agency policy. <strong>Taking a drain out</strong> is different: it needs an order, and training in your agency (TRU, 2018). Flushing a drain also needs an order. Neither is taught here.</p>
<p>RPNs and RNs both empty drains. An RPN consults the RN right away when the output changes suddenly, because the client may have become unstable.</p>''',
 ["Clean gloves, and eye and face protection if there is a risk of a splash", "Clean measuring cup, one for each client and labelled for each drain", "Alcohol swabs", "Waterproof pad", "Drain sponge or gauze and tape, if the site dressing needs changing", "Safety pin or clip to fasten the bulb", "Intake and output record"]) + '''
<h2 id="{ID}-types">Know your drain</h2>
{{fig:drains_photo}}
<ul>
<li><strong>Jackson-Pratt (JP):</strong> a soft bulb. Squeezed flat, it pulls gently as it tries to refill (<a href="#fig-jp">{{ref:jp}}</a>).</li>
<li><strong>Hemovac:</strong> a round container with a spring (<a href="#fig-drains_photo">{{ref:drains_photo}}</a>). It holds up to 500 mL (TRU, 2018). Flattened, it pulls.</li>
<li><strong>Vacuum bottle (Redon):</strong> a bottle with the air already taken out (<a href="#fig-redon">{{ref:redon}}</a>). You change it when the vacuum is gone, as the maker describes.</li>
<li><strong>Penrose:</strong> a flat, soft tube with no suction. It drains onto gauze. A safety pin keeps it from sliding in. Change the dressing often, protect the skin, and describe or weigh what is on the gauze.</li></ul>
{{fig:jp}}
<h2 id="{ID}-evidence">What to expect</h2>
''' + table("Table 15.19 Reading the drainage", ["What you see", "What it often means", "What to do"], [
  ("Red, then pink, then pale yellow, with less each day", "Expected healing", "Keep measuring. Tell the team when it is low"),
  ("Suddenly bright red, or much more than before", "Bleeding", "Check vital signs. Call now"),
  ("Suddenly less, or none", "Blocked or kinked tube, lost suction, or healing", "Check the tube and the bulb. Look for swelling at the site"),
  ("Green or brown, or smells of stool", "A leak of bile or bowel fluid", "Call now"),
  ("Cloudy, thick or foul", "Infection", "Check temperature. Call the same shift"),
  ("A lot of clear, watery fluid", "Lymph, urine or another body fluid, depending on the surgery", "Call the same shift"),
 ], "Sources: Alberta Health Services [AHS] (2022); Ernstmeyer and Christman (2023); RCH (2023); standard nursing practice. No single number is normal for every operation. Ask the surgeon what amount should make you call, and write it on the care plan.") + '''
<p><strong>How often to look.</strong> Look at a drain far more often than you empty it: when you start your shift, with each set of vital signs, and before and after you move the client. One hospital guideline asks for a check every 1 to 4 hours (RCH, 2023). Follow your policy, and look more often when the drain is new. Check the site, the tube, the suction, and the colour and amount. A bulb can fill with blood in minutes.</p>
<p><strong>When is a drain taken out?</strong> The prescriber decides, usually when the amount over 24 hours is low. Studies have not found one best time (Tecson et al., 2025). Your careful numbers are what the decision rests on.</p>
<p><strong>Milking and stripping.</strong> <em>Milking</em> means squeezing the tube in short sections to move a clot. <em>Stripping</em> means sliding your fingers along the whole tube. Do not do either as a routine. If a clot blocks the tube and the prescriber or policy allows it, pinch the tube at the skin with one hand so that it cannot be pulled, and milk away from the client (AHS, 2022). We found no trial that shows a benefit from routine milking of wound drains.</p>
{{fig:jp_empty}}
{{fig:reactivate}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.20 Emptying a closed suction drain (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Check the care plan: which drains, how often, and what amount to report. Read the last amounts.", "You need the trend to read today's number.", TR),
  (False, "Clean your hands. Put on gloves, and eye and face protection if it may splash. Put the pad under the drain.", "Opening the plug can spray fluid.", RP + "; " + TR),
  (False, "<strong>Look before you empty:</strong> the site, the tube and its stitch, the bulb, and the colour. Follow the tube from the skin to the bulb.", "Clots, kinks and a loose stitch are easy to miss once the bulb is empty.", RCH + "; " + AHS),
  (False, "Empty it when it is <strong>one-third to one-half full, and at least once each shift</strong>.", "A full bulb has no suction left, and its weight pulls on the stitch.", TR + "; " + AHS),
  (True, "Open the plug, pointing it <strong>away from your face</strong>. Do not touch the inside of the spout or the plug.", "A splash can carry blood-borne viruses into your eyes. A clean spout protects the client from germs.", RP + "; " + TR),
  (False, "Turn the bulb over and pour into the cup (<a href=\"#fig-jp_empty\">{{ref:jp_empty}}</a>, 1). <strong>The spout must not touch the cup.</strong>", "The cup is not sterile.", ORN),
  (False, "Wipe the spout and the plug with an alcohol swab.", "It removes fluid in which germs can grow.", AHS + "; " + TR),
  (True, "<strong>Squeeze all of the air out. While it is flat, put the plug in (<a href=\"#fig-jp_empty\">{{ref:jp_empty}}</a>, 2).</strong> For a Hemovac, press it flat on a firm surface (<a href=\"#fig-reactivate\">{{ref:reactivate}}</a>).", "Flat and plugged means that the suction is on. A bulb plugged while full of air does nothing, and blood collects inside the client.", "RCH (2023); Toronto East Health Network [TEHN] (2019); AHS (2022)"),
  (False, "<strong>Let go, and watch.</strong> It should stay flat, and refill only slowly. If it fills with air, look for an open plug, a loose join, or holes in the tube that have slipped out of the skin.", "An air leak means no suction.", RCH),
  (True, "Fasten it to the gown, <strong>below the level of the wound, with slack in the tube</strong>. Never fasten it to the bed.", "When the client stands up, a drain that is pinned to the bed comes out.", "RCH (2023); TEHN (2019); TRU (2018)"),
  (False, "Read the amount at eye level, on a flat surface. Note the colour, thickness and smell.", "A tilted cup gives a wrong number.", TR),
  (True, "<strong>Compare with the last amounts. If it is suddenly more, bright red or green, or has stopped, check the client and call.</strong>", "A sudden change can be bleeding, a leak or a blocked tube. The change matters more than the number.", "RCH (2023); Humber River Health (2023), for a sudden change in the amount; AHS (2022)"),
  (False, "Empty the cup into the toilet or hopper. Take off your gloves, and clean your hands. Do the next drain with a clean cup.", "One drain's germs should not reach the next.", PIP + "; " + TR),
  (False, "Chart each drain <strong>separately</strong>, by number and place. Add it to the output. Complete your after-care routine (Section 1.1).", "Two drains can tell two different stories.", TR),
 ]) + '''<p class="small">Source note: For steps 9, 11 and 13 of Table 15.20, we found no Ontario or Canadian nursing guideline that we could open in December 2026, only patient guides from hospitals in Ontario and Alberta. A nursing guideline from a hospital in Australia is cited first.</p>
''' + box("safety", "The drain has come out, or is coming out", '''<ol>
<li>Do not push it back in.</li>
<li>If it is partly out, hold it still, tape it where it is, and call.</li>
<li>If it is all the way out, press with sterile gauze, cover the site with a sterile dressing, and call right away (RCH, 2023).</li>
<li>Keep the drain. Look at whether the end is whole. Tell the surgeon right away if it looks torn.</li>
<li>Measure what is in the bulb, check the vital signs, call the surgeon, and complete an incident report.</li></ol>''') + box("teach", "Going home with a drain", '''<p>Many clients go home with a JP drain. Have them empty it in front of you at least once, all the way to the flat bulb. Teach: wash your hands; empty it when it is half full; write down the amount and the time each day; pin it to your clothes, below the wound. Call for a sudden change in colour or smell, pus, fever, red streaks, more pain or swelling, or a tube that is coming loose (AHS, 2022). Give them a number that someone answers at night.</p>''') + box("life", "drains at every age", '''<ul>
<li><strong>Children:</strong> small amounts matter more. Report by the limit that the surgeon set for the child's weight. Dress the child in a one-piece garment, or tuck the bulb in a small pouch.</li>
<li><strong>Confusion or delirium:</strong> hide the tube under clothes, give the hands something to do, and check often. Do not restrain the client for a drain, when other choices exist.</li>
<li><strong>After breast surgery:</strong> the first look at the scar and the drain can be hard. Ask whether the client wants to look, and stay.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> bright red drainage, or a sudden jump in the amount; bile or stool; a fast pulse or falling blood pressure; sudden swelling under the incision; a drain that came out or looks torn.</li>
<li><strong>The same shift:</strong> pus, a bad smell, fever, leaking around the tube, suction that will not hold, or a drain that has stopped earlier than expected.</li></ul>
''' + sbar("\"This is Claire Nakagawa, RPN on 4 West. Mr. Beauregard's JP drain has filled with bright red blood.\"",
 "\"He had a laparotomy for a bowel obstruction 2 days ago. The drain gave 30 to 40 mL each shift, and it was pink.\"",
 "\"I emptied 35 mL of pink fluid at 1400. By 1420 the bulb was full, about 100 mL, and bright red. Pulse is 112, up from 84. Blood pressure is 102 over 60, from 128 over 74. He is pale, and his belly is tighter.\"",
 "\"I think that he is bleeding. I've called the rapid response team, and the RN is with him. Please come now. Do you want a CBC and a cross-match?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0615 Drains emptied at 0600. Drain 1 (JP, R lower abdomen): 35 mL serosanguineous, no odour. Previous shift 40 mL. Spout and plug cleaned, bulb compressed, still holding suction at 0615. Drain 2 (JP, L lower abdomen): 10 mL serous, previous 15 mL. Both stitches intact, sites dry, no swelling. Both pinned to gown with slack. 45 mL added to output. ——— C. Nakagawa, RPN")

SUTURES = skill_open('''<p>Sutures (stitches) and staples hold the edges of a wound together until the skin can hold itself. If they come out too early, the wound can open. If they stay too long, they leave marks and can become infected. The cutting takes a minute. The judgment, <strong>is this wound ready?</strong>, is the skill.</p>{{fig:staples}}''',
 "suture and staple removal", '''<p>You need an <strong>order or directive, in every setting</strong>. Suture and staple removal is not on the list of procedures that nurses may initiate (O. Reg. 275/94, ss. 15, 15.1). The order should say when, and whether to take out all of them or every second one.</p>
<p>RPNs and RNs both do this skill. If the wound does not look ready, do not carry out the order. Call the prescriber.</p>''',
 ["Suture removal kit: fine scissors or stitch cutter, and forceps; or a staple remover (<a href=\"#fig-remover\">{{ref:remover}}</a>)", "Clean gloves; sterile supplies if policy or the wound calls for them", "Sterile saline and gauze", "Adhesive skin strips", "Dry gauze, to count the removed stitches or staples on", "Dressing, if it is needed", "Sharps container", "Good light"]) + '''
{{fig:remover}}
<h2 id="{ID}-evidence">When is it time?</h2>
''' + table("Table 15.21 Usual time before sutures come out", ["Place", "Days (U.S. family physicians)", "Days (Queen's University)"], [
  ("Face", "3 to 5", "4 to 5"),
  ("Scalp", "7 to 10", "7 to 10"),
  ("Trunk", "10 to 14", "7 to 10"),
  ("Arms", "7 to 10", "10 to 14"),
  ("Legs", "10 to 14", "10 to 14"),
  ("Over a joint", "Not listed", "14"),
  ("Hands and feet", "10 to 14", "Not listed"),
  ("Palms and soles", "14 to 21", "Not listed"),
 ], "Sources: Forsch et al. (2017); Queen's University (n.d.). The two lists do not agree. They rest on experience more than on trials. <strong>The order decides.</strong> The face has a rich blood supply and heals fast. Skin that moves or carries weight needs longer.") + '''
<p><strong>Slow healers need more time.</strong> Think about diabetes, steroids, poor nutrition, smoking, obesity, radiation, infection, and a chronic cough. Mention them when you call to check the order.</p>
<p><strong>Clean or sterile?</strong> If the incision has been open to the air and the edges are closed, clean technique is enough (TRU, 2018).</p>
<p><strong>Which kind of stitch?</strong> Table 15.22 is for interrupted stitches: each has its own knot. One long thread with a knot only at the ends is a <strong>continuous</strong> suture. Each cut loosens the stitches beside it, so "every second one" does not work. If you see one, do not start. Check your policy, and ask a trained nurse.</p>
{{fig:suture}}
{{fig:staple}}
{{fig:stapleafter}}
{{fig:staplegloves}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.22 Removing interrupted sutures or staples (★ critical step)", [
  (False, "Check the order: all, or every second one? Which kind of stitch is it? Find the operation date, and how many were put in. Ask about healing problems, and allergies to tape.", "No order, no removal.", NB + "; WA Country Health Service [WACHS] (2022)"),
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Offer pain relief. Say that it pulls or pinches, and should not be sharp.", "People expect it to hurt more than it does.", TR),
  (False, "Clean your hands, and put on gloves. Take off the dressing. Change your gloves, with hand hygiene between.", "The old dressing is dirty.", TR),
  (True, "<strong>Inspect the whole line (<a href=\"#fig-staples\">{{ref:staples}}</a>). Are the edges closed, dry and calm?</strong> If there is a gap, drainage, heat, swelling or pus, stop and call.", "A wound that is not healed can open. Once the stitches are out, you cannot put them back.", "Tecson et al. (2025), for the signs; NHS Borders (2025); WACHS (2022)"),
  (False, "Clean the line with saline, if it has crusts. Let it dry.", "Crusts hide the thread, and make it stick.", TR),
  (False, "<strong>Suture:</strong> lift the knot with forceps. Cut <strong>one side, under the knot, right at the skin</strong> (<a href=\"#fig-suture\">{{ref:suture}}</a>).", "It leaves only clean thread to pass under the skin.", WA + "; " + TR),
  (True, "Pull the knot up and across the wound line, in one smooth move. <strong>Never pull the part that was outside through the skin.</strong>", "Thread on the surface carries germs, and would drag them into the wound.", WA + "; " + TR),
  (False, "<strong>Staple:</strong> slide both lower tips under the middle of the staple. Squeeze all the way. <strong>Do not lift while you squeeze.</strong> When both ends are out, lift it away (<a href=\"#fig-staple\">{{ref:staple}}</a>).", "Lifting too soon tears the skin, and hurts.", WA + "; " + NB),
  (True, "<strong>Take out every second one first. Look at the edges after each one (<a href=\"#fig-staplegloves\">{{ref:staplegloves}}</a>).</strong>", "If the wound is going to open, the ones that are left will hold it.", WA + "; " + NB),
  (True, "<strong>If the edges start to open, stop.</strong> Pull the edges together with adhesive strips, cover it, leave the rest in, and call the prescriber.", "Removing more makes the gap longer. The ones that are left are holding the wound.", WA + "; " + TR),
  (False, "Place strips across the line, with small gaps between, so that they reach at least 1.5 to 2 cm past each side.", "They take over some of the pull.", TR),
  (False, "If it stays closed, and the order is for all of them, take out the rest. Add strips.", "You have tested the wound step by step.", TR),
  (True, "<strong>Count them, and check each one (<a href=\"#fig-stapleafter\">{{ref:stapleafter}}</a>).</strong> The thread should be whole. The number out, plus any that you left in, should match the number that was put in.", "A piece left behind can cause infection.", WA + "; " + NB),
  (False, "Put staples and blades in the sharps container. Complete your after-care routine (Section 1.1). Teach, and chart.", "Staples cut skin.", "PIDAC (2025)"),
 ]) + '''<p class="small">Source note: For steps 8, 10, 11 and 14 of Table 15.22, we found no Ontario or Canadian guideline that we could open in December 2026. A health service policy from Australia is cited instead, with one from Scotland or a Canadian textbook beside it.</p>
''' + box("teach", "After the stitches are out", '''<p>The skin is closed, but it is weak for weeks. Shower, and do not soak. Pat dry. Let the strips fall off by themselves, usually in 1 to 3 weeks (TRU, 2018). Avoid lifting and straining for as long as the surgeon says. Support the incision with a pillow when you cough (Section 17.5). Call if it opens, drains, swells, or becomes hot or more painful.</p>''') + '''
<h2 id="{ID}-open">When a wound opens</h2>
<p><strong>Dehiscence</strong> means that the layers of a closed wound come apart. <strong>Evisceration</strong> means that an organ, usually bowel, comes out through the opening (<a href="#fig-evisceration">{{ref:evisceration}}</a>). It is rare, and it is an emergency. Most wounds that open do so 5 to 8 days after surgery (Tecson et al., 2025). Coughing, vomiting, straining, obesity, smoking, poor nutrition and infection raise the risk (Bowen et al., 2024). The client may say, "It feels like something gave way." A gush of pink fluid through a dry incision is a warning, even when the skin still looks closed.</p>
<p><strong>If the wound opens but no organ shows, or pink fluid gushes out,</strong> stay, and call for help. Head low, knees bent, no coughing or straining. Cover the wound with sterile gauze moistened with sterile saline, or use a dry sterile dressing if the skin is still closed. Check the vital signs. Give nothing by mouth. Call the surgeon right away (Bowen et al., 2024; Ernstmeyer &amp; Christman, 2025). For a small gap during removal, see Table 15.22, step 11.</p>
{{fig:evisceration}}
''' + box("safety", "Evisceration: the first minutes", '''<ol>
<li><strong>Call for help, and stay.</strong> Someone else calls the surgeon and the rapid response team. At home or in long-term care, call 911.</li>
<li><strong>Lay the client back with the head only slightly raised, and the knees bent.</strong> This takes the pull off the abdomen. Ask them not to cough or strain.</li>
<li><strong>Cover the organs with sterile dressings soaked in sterile saline.</strong> Keep them moist. Do not let them dry out or get cold.</li>
<li><strong>Do not push anything back in.</strong> You could tear or twist the bowel.</li>
<li><strong>Nothing by mouth.</strong> Surgery is likely.</li>
<li>Check the vital signs, colour and pain, again and again. Keep the IV running, or prepare for one. Speak calmly. The client is frightened, and is watching your face.</li></ol>
<p>Sources: Bowen et al. (2024); Ernstmeyer and Christman (2025); Riesberg et al. (2021) for the moist cover. Step 4 and the timing of the checks are standard nursing practice. See also Chapter 17.</p>''') + box("life", "sutures and staples at every age", '''<ul>
<li><strong>Children:</strong> have a caregiver hold the child on their lap. Use a distraction. Count out loud together. Many children have stitches that dissolve, so check first.</li>
<li><strong>Older adults:</strong> skin is thin, and heals more slowly. Ask whether the stitches should stay a few days longer. Use skin protector under the strips. Strips are for a closed incision, and not for a skin tear (Section 15.6).</li>
<li><strong>Dark or scar-prone skin:</strong> ask about raised scars (keloids) in the past, and tell the prescriber.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Emergency:</strong> organs showing, a wound that has opened deeply, or heavy bleeding.</li>
<li><strong>Right away:</strong> any gap during removal; a gush of pink fluid; pus.</li>
<li><strong>The same shift:</strong> a suture that broke under the skin, a count that does not match, or an incision that does not look ready on the ordered day.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1100 Order verified: remove alternate staples, R knee, day 12. Incision 16 cm, approximated, dry, no warmth or swelling. 13 of 26 staples removed, all whole. Edges stayed closed. 10 adhesive strips applied. 13 staples remain. Pain 2/10 during removal. Taught: shower, pat dry, leave strips on, when to call. Return in 3 days as ordered. ——— C. Nakagawa, RPN")

NPWT = skill_open('''<p><strong>Negative pressure wound therapy (NPWT)</strong> uses a pump to put gentle suction on a sealed wound (<a href="#fig-npwt">{{ref:npwt}}</a>). It removes fluid, pulls the edges together and keeps the wound covered. You may hear it called "the VAC", after one brand.</p>
<p>The wound care nurse or a trained nurse usually applies it. <strong>This skill is what every nurse on every shift must do: check that it is working, keep the client safe, and know when to turn it off.</strong></p>{{fig:vacleg}}''',
 "negative pressure therapy", '''<p>Monitoring NPWT is not a controlled act. Starting it, choosing the pressure and stopping it for good need an order. <strong>Changing the dressing</strong> means cleansing and packing a wound below the dermis. That is a controlled act, and most agencies ask for extra education first.</p>
<p>RPNs and RNs both monitor. An RPN consults the RN when the client takes a blood thinner, the wound is near a large blood vessel or an organ, or the client is unstable.</p>''',
 ["The order: pressure, continuous or intermittent, and how often to change the dressing", "The pump, its charger, and the maker's alarm guide", "Spare canister", "Extra clear film, to patch a leak", "Gloves, and eye protection for a canister change", "Sterile saline, gauze and a cover dressing at the bedside, in case the pump has to stop"]) + '''
<h2 id="{ID}-evidence">What the evidence says</h2>
<ul>
<li><strong>Closed incisions at high risk:</strong> in a Cochrane review, 8.7% became infected with NPWT, and 11.75% with standard dressings. There was no clear difference in wounds that opened. Skin blisters were more common with NPWT (Norman et al., 2022).</li>
<li><strong>Open surgical wounds:</strong> a trial of 686 people found no clear gain in healing time, and the extra cost was not worth it. Most had diabetes and a wound on the foot or leg (Arundel et al., 2025).</li>
<li><strong>So:</strong> NPWT is a tool for chosen clients, and not a better dressing for everybody. If a wound does not improve, ask whether to go on.</li></ul>
<p><strong>The main danger is bleeding.</strong> In 2015, Health Canada described the death of an older client whose infected bypass graft ruptured during NPWT. The client was on a blood thinner. Health Canada asked health professionals to choose clients carefully, to be ready to act, and to teach clients to call for help if they bleed (Health Canada, 2015). In the United States, the regulator counted 12 deaths and 174 injuries between 2007 and early 2011. Bleeding was the most serious problem. Pieces of foam left in wounds were a common cause of infection (U.S. Food and Drug Administration [FDA], 2011).</p>
''' + box("safety", "Question the order before you continue", '''<p>Call the prescriber or the wound nurse if you find any of these (FDA, 2011; KCI, 2007; Ontario Health atHome North East, 2024):</p>
<ul><li>Cancer in the wound</li><li>Bone infection or wound infection that is not being treated</li><li>Dead tissue or eschar that has not been removed</li><li>Active bleeding, or a clotting problem that is not under control. <strong>Take great care with blood thinners.</strong></li><li>Blood vessels, nerves, organs or bowel joins that are not covered</li><li>A fistula or tunnel that nobody has explored</li><li>Poor blood flow to a leg or foot wound, or blood flow that nobody has tested. An Ontario guideline does not use NPWT when the ankle-brachial index is below 0.5</li><li>A pressure injury or a diabetic foot ulcer that still carries weight</li><li>Pain that is not controlled, or a client who cannot keep the pump on for 22 hours a day</li><li>Allergy to the foam, film or silver</li></ul>''') + '''
{{fig:npwt}}
{{fig:canister}}
<h2 id="{ID}-trouble">Solving problems</h2>
''' + table("Table 15.23 NPWT: common problems", ["Problem", "Look for", "Do"], [
  ("Leak alarm, a hiss, or foam that has puffed up", "Lifted film, a skin fold, hair or moisture", "Press along the edges. Patch with film. Do not stack layer on layer"),
  ("Blockage alarm", "Closed clamp, a kink, or a clot. Client lying on the tube", "Open the clamp, and free the tube. If it is still blocked, the dressing needs changing"),
  ("Canister full", "The level, and how fast it filled", "Change it. Record the amount. Fast filling means bleeding or a leak: call"),
  ("Battery low", "Charger not plugged in", "Plug it in. Teach the client to do it every night"),
  ("New pain", "Pressure, infection, or the tube pressing on skin", "Check the wound and the tube. Give pain relief. Call. The order may let you lower the pressure"),
  ("Pump stopped", "How long has it been off?", "Fix it, or <strong>change to another dressing before 2 hours have passed</strong>"),
 ], "Sources: Centre intégré de santé et de services sociaux [CISSS] des Laurentides (2021); KCI (2007); Solventum (2026b); standard nursing practice. Alarms differ between pumps. Read the guide for yours.") + '''
<p><strong>Why 2 hours?</strong> Sealed foam without suction holds warm, wet fluid against the wound. KCI, the maker of a common system, says never to leave the dressing in place for more than 2 hours without active therapy. If that happens, the old dressing comes off, the wound is irrigated, and a new dressing goes on: fresh foam, or another type that the prescriber chooses (KCI, 2007). The maker's newer guidelines keep this rule (Solventum, n.d.). Its patient guide says the same, and asks for at least 22 hours of therapy a day (Solventum, 2026b). A Quebec home care program tells clients to call right away after 2 hours off (CISSS des Laurentides, 2021), and an Ontario program also asks for 22 hours a day (Ontario Health atHome North East, 2024). The number comes from the maker and from expert opinion. We found no trial of it. Single-use pumps have their own rules, so read the guide for the one you have.</p>
''' + box("safety", "Before an MRI, a shock or a hyperbaric chamber", '''<p>These rules are from the maker of one common system (KCI, 2007; Solventum, n.d.). Read the guide for yours.</p>
<ul>
<li><strong>Magnetic resonance imaging (MRI):</strong> the pump never goes into the scanner room. Tell the imaging staff about it when the scan is booked. The dressing can usually stay on, if suction is off for no more than 2 hours. Ask first if the foam contains silver.</li>
<li><strong>Defibrillation:</strong> if the dressing is where a pad must go, take it off. The dressing can block the shock.</li>
<li><strong>Hyperbaric oxygen:</strong> the pump never goes into the chamber, because it is a fire hazard. The dressing is changed or covered first, as the chamber's staff direct.</li>
</ul>
<p>Write down the time that the suction stops, and the time that it starts again.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 15.24 Monitoring negative pressure wound therapy (★ critical step)", [
  (False, "Read the order and the last note: pressure, mode, date of the last change, and <strong>how many pieces of foam are inside</strong>.", "The pump shows what it was set to, and not what was ordered.", KCI + "; " + ONT),
  (True, "Ask about <strong>blood thinners and bleeding problems</strong>. Check the latest blood results.", "Bleeding is the danger that kills.", "Health Canada (2015); " + KCI),
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Ask about pain. Clean your hands, and put on clean gloves.", "New pain is an early warning.", LAU + "; " + RP),
  (False, "<strong>Look at the foam:</strong> it should be shrunk, firm and wrinkled, with the film sealed on all sides (<a href=\"#fig-vacleg\">{{ref:vacleg}}</a>).", "Soft, raised foam means no suction, even if the pump is running.", "Solventum (2026a); " + LAU),
  (False, "Run your eyes and fingers along the tube: clamps open, no kinks, joins tight. <strong>The client is not lying on it.</strong>", "Hard tubing can cause a pressure injury.", "Solventum (2026b); Norton et al. (2025)"),
  (True, "Check that the pump is on, <strong>at the ordered pressure</strong>. If it does not match the order, call before you change it, unless your policy lets you reset it.", "Too little does nothing. Too much hurts, and can cut off blood flow. One common pump is used at 50 to 150 mmHg below zero.", ONT + "; " + KCI),
  (False, "<strong>Look at the fluid in the tube and the canister: colour and amount.</strong> Mark the level with the time (<a href=\"#fig-canister\">{{ref:canister}}</a>).", "It is your window on the wound.", LAU + "; " + KCI),
  (True, "<strong>Bright red blood, bile or stool in the tube? Turn the pump off.</strong> If there is none, go to step 13.", "Suction makes bleeding worse.", SHS + "; " + KCI + "; Apelqvist et al. (2017)"),
 (True, "If you turned it off for blood, bile or stool, leave the dressing on.", "Pulling the foam out can tear a clot away.", SHS + "; " + KCI + "; Apelqvist et al. (2017)"),
 (True, "For any of these three, <strong>call for help</strong>. At home or in long-term care, call 911.", "This is an emergency.", SHS + "; " + KCI + "; Apelqvist et al. (2017)"),
 (True, "If it is bleeding, press firmly over the dressing.", "Pressure slows the bleeding.", SHS + "; " + KCI + "; Apelqvist et al. (2017)"),
  (False, "Check the skin around the film: blisters, soggy skin, and signs of infection.", "Blisters are more common with NPWT.", "Norman et al. (2022); " + KCI),
  (False, "Take off your gloves, and clean your hands. Check the battery, and plug the pump in. Put the pump where nobody will trip on it, and where the alarm can be heard.", "A silent pump is a wet dressing.", LAU + "; " + PIP),
  (True, "<strong>If therapy has been off for more than 2 hours, do not just turn the pump back on.</strong> The foam comes out, the wound is irrigated, and a new dressing goes on, by a nurse who is trained to do it. Call the prescriber or the wound nurse.", "Germs grow under a seal that has no suction.", "Ontario Health atHome North East (2024), for 22 hours of therapy a day; KCI (2007); CISSS des Laurentides (2021); Solventum (2026b)"),
  (False, "Check again as often as your policy says. One Canadian policy asks for every 2 hours. Check more often if the client bleeds easily, and <strong>never let the pump be off for 2 hours without anyone knowing</strong>.", "Seals fail quietly.", SHS + "; " + KCI + "; agency policy"),
  (True, "When the dressing is changed, <strong>count the foam pieces out against the number that went in</strong>. Write the new number on the film and in the chart.", "Foam does not dissolve. A piece left behind becomes an infection.", KCI + "; " + ONT),
  (False, "Complete your after-care routine (Section 1.1). Chart the pressure, seal, foam, fluid, skin and pain.", "The next shift compares with you.", SNP),
 ]) + '''
<p class="small">Source note: For what to do after 2 hours without suction (step 15), we found no Ontario or Canadian nursing guideline that we could open in December 2026. The maker's safety information is cited instead, with a patient guide from Quebec.</p>
<p><strong>Before a dressing change:</strong> give pain relief early. If the foam sticks, it can be wet with sterile water or saline until it lets go (Solventum, 2026a). Policy says how long to turn the pump off first. For foam with silver, ask before you use saline, because saline may weaken the silver (KCI, 2007).</p>
''' + box("life", "NPWT at every age", '''<ul>
<li><strong>Children:</strong> use only with a specialist team. A small body loses a dangerous amount of blood sooner. The pressure is often lower.</li>
<li><strong>Older adults:</strong> check blood thinners twice. Tubing is a trip hazard, and fragile skin tears under film.</li>
<li><strong>Spinal cord injury:</strong> suction can trigger autonomic dysreflexia, with a pounding headache and very high blood pressure. Turn the pump off, sit the client up, and call for help right away (KCI, 2007).</li>
<li><strong>At home:</strong> the client or a family member must be able to hear the alarm, patch a leak, plug in the pump, and call 911 for bleeding. If they cannot, NPWT at home is not safe.</li></ul>''') + box("rn", "Should this client have NPWT, and where?", '''<p>An RN is often the one who accepts the client, plans the visits or answers the call when something changes. Ask these before therapy starts, and again at every change in condition.</p>
<ul>
<li><strong>How likely is bleeding, and who would see it?</strong> The risk is higher with blood thinners or antiplatelet drugs, an infected wound, radiation, a blood vessel graft, or a vessel without enough tissue over it (FDA, 2011; KCI, 2007). The maker says that these clients should be treated in a setting that the physician judges to be right (KCI, 2007). In the Canadian death, about an hour passed between the client looking well and being found (Health Canada, 2015). Ask for the plan in writing: the setting, the pressure, how often to check, and who to call.</li>
<li><strong>The first 24 hours.</strong> A European guideline asks for close watching for at least the first 24 hours (Apelqvist et al., 2017). Do not time a first application just before the client goes home.</li>
<li><strong>Read three numbers together:</strong> fluid in the canister <em>and</em> the tube, hemoglobin, and pulse with blood pressure. A large wet wound can also drain enough to dry out a child, or a small or frail adult (KCI, 2007).</li>
<li><strong>Assigning care.</strong> An RPN can monitor a client who is stable and whose outcomes are predictable. When the bleeding risk is high, the RN takes the client, or the two work closely together (CNO, {y:rn}, {y:scope}).</li>
<li><strong>When to question going on.</strong> If the wound is not getting smaller, bring the measurements to the prescriber. An Ontario guideline asks for a consult when a wound has healed less than 30% in 3 to 4 weeks, and lists this as a reason to stop (Ontario Health atHome North East, 2024). In the largest trial of open surgical wounds, NPWT did not shorten healing (Arundel et al., 2025).</li></ul>
<p><strong>If the client bleeds:</strong> pump off, dressing left on, firm direct pressure, emergency help, and one person who does nothing but press. Prepare for IV access, blood work and a cross-match. Therapy does not start again until the bleeding is controlled and the physician agrees (Apelqvist et al., 2017; KCI, 2007).</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Emergency:</strong> bright red blood, bile or stool in the tube or canister.</li>
<li><strong>Right away:</strong> a seal that you cannot fix, a pump off for close to 2 hours, sudden severe pain, or a foam count that does not match.</li>
<li><strong>The same shift:</strong> pus, fever, spreading colour change, blisters, or more fluid than before.</li></ul>
''' + sbar("\"This is Claire Nakagawa, RPN on 5 West. Mr. Petrov is bleeding through his negative pressure dressing.\"",
 "\"He has an open thigh wound, and takes warfarin. The therapy started yesterday.\"",
 "\"The canister went from 50 to 200 mL in 30 minutes, bright red. Pulse 118, up from 82. Blood pressure 96 over 58. He is pale, but awake.\"",
 "\"The pump is off, and the RN is pressing on the dressing. I've called the rapid response team. Please come now. Do you want a CBC, an INR and a cross-match?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1600 NPWT to abdominal wound, continuous, -125 mmHg as ordered. Foam collapsed, seal intact, clamps open, client off tubing. 2 pieces black foam in place (per label). 60 mL serosanguineous in canister since 0800, marked. No bright blood. Skin intact at film edge. Not on anticoagulants. Pain 2/10. Pump plugged in. Client repeated: bright red blood, turn off and call. Due for change tomorrow. ——— C. Nakagawa, RPN")
