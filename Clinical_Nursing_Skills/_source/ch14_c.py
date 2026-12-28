from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
POL = "Agency policy"
WA = "Western Australia Department of Health (2025)"
DM = "Doyle &amp; McCutcheon (2015)"
MIVI = "Pinkney et al. (2014)"
ISL = "Island Health (2021)"
PUSH = "ISMP (2015)"
HSE = "HSE (2026)"
WHO = "WHO (2024)"
RL = "Baxter Corporation (2018a)"

GRAV = skill_open('''<p>Without a pump, gravity moves the fluid, and you control it with a roller clamp. You count drops to know how fast it runs. Some tubing has a dial instead (<a href="#fig-dial">{{ref:dial}}</a>). Its numbers are only a guide, so count the drops there too. Gravity is still used in home care, long-term care, emergencies and power failures.</p>{{fig:roller}}''',
 "gravity infusions", '''<p>The order gives the volume and the time, or the rate in millilitres an hour (mL/h). You work out the drops. Gravity suits plain fluids and some antibiotics in stable adults. Do not use it for high-alert drugs, potassium, central lines, children, or rates below 60 mL/h. These need a pump (Doyle &amp; McCutcheon, 2015; Section 14.4).</p>''',
 ["Ordered bag on a pole", "Primed set, with its package (it shows the drop factor)", "Watch with a second hand", "Calculator and paper", "Time-tape label", "Labels for bag and tubing"]) + '''
<h2 id="{ID}-calc">The calculation</h2>
<p>The <strong>drop factor</strong> is the number of drops that make 1 mL. It is printed on the tubing package. Macrodrip sets give 10, 15 or 20 drops per mL. Microdrip sets give 60 (Doyle &amp; McCutcheon, 2015). "gtt" is the short form for drops.</p>
<p><strong>mL/h × drop factor ÷ 60 = drops per minute</strong></p>
{{tab:gravity}}
''' + table("Table 14.12 Worked examples", ["Order and set", "Work", "Answer"], [
 ("1,000 mL over 10 hours. Set: 15 gtt/mL", "1,000 ÷ 10 = 100 mL/h. Then 100 × 15 ÷ 60 = 25", "25 drops a minute"),
 ("100 mL antibiotic over 30 minutes. Set: 10 gtt/mL", "100 mL in 30 min is 200 mL/h. Then 200 × 10 ÷ 60 = 33.3", "33 drops a minute"),
 ("75 mL/h. Set: 60 gtt/mL", "75 × 60 ÷ 60 = 75", "75 drops a minute"),
], "Round to a whole drop. Check each answer with common sense: more than about 100 large drops a minute cannot be counted. For more practice, see <a href=\"../Survival_Math/SM11_Gravity_Drip_Rates.html\">Gravity Drip Rates</a> in <em>Survival Math</em>.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.13 Setting a gravity flow rate (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order: fluid, volume, time or rate.", "\"Slowly\" is not a rate.", "Ontario Ministry of Health (2023); Island Health (2021)"),
 (False, "Read the <strong>drop factor on the package</strong>. Work out the drops per minute. Do it twice.", "The wrong drop factor can make the rate 3 to 6 times too fast or too slow.", "LHSC (n.d.-a)"),
 (False, "Check the site and the blood return. Trace the line.", "Gravity gives no alarm when fluid goes into the tissue.", HSE + "; " + MIVI),
 (False, "Hang the bag about 90 cm above the site, with the drip chamber one third to one half full.", "Height is the force that drives the flow.", "Pierce et al. (2013), for the effect of height; Doyle &amp; McCutcheon (2015), for 90 cm"),
 (False, "Hold your watch beside the drip chamber. Open the roller clamp a little at a time (<a href=\"#fig-roller\">{{ref:roller}}</a>).", "You need to see both at once.", STD),
 (False, "Count for 15 seconds and multiply by 4 to get close. Then <strong>count for a full minute</strong> to confirm.", "A 15-second count can be out by up to 4 drops a minute for each drop that you miss.", "LHSC (n.d.-a); Doyle &amp; McCutcheon (2015)"),
 (False, "Put a time tape on the bag: mark where the fluid should be each hour.", "You can see at a glance if it is ahead or behind. This also catches a wrong drop factor.", STD),
 (True, "<strong>Count again after 15 minutes, then every hour,</strong> and each time the client moves, gets up or has the bag changed. Compare the bag with the time tape too.", "Height and position change the flow. In one hospital study, fewer than 15% of gravity drip counts at most rates were within 10% of the target.", "Crass &amp; Vance (1985); Atanda et al. (2023)"),
 (True, "If it is behind, find out why, and set it back to the ordered rate. <strong>Do not speed it up to catch up.</strong> Call if a lot was missed.", "Too much fluid too fast can overload the heart and lungs.", RL),
 (False, "Teach the client not to touch the clamp, and to keep the arm below the heart.", "Raising the arm slows or stops the flow.", "Pierce et al. (2013), for the effect of height; Doyle &amp; McCutcheon (2015)"),
 (False, "Complete your after-care routine (Section 1.1). Chart the rate in mL/h and drops, and the amount that went in.", "The amount goes on the intake record.", "CNO ({y:documentation})"),
]) + '''
<p class="small">Source note: For steps 5 and 11, no open Ontario or Canadian guideline, standard or policy was found in December 2026. A United States laboratory study shows that height changes the flow. The 90 cm, and the advice about the arm, come from a Canadian open textbook.</p>
{{fig:dial}}
''' + box("judge", "the rate looks right and the client does not", '''<p>An older client's 1,000 mL bag was to run for 12 hours. After 5 hours, 700 mL are gone. The drops are now exactly right, because someone has just reset the clamp. The count is correct, and the client still had 280 mL more than planned. Listen to the lungs, take vital signs, look at the urine output, and report. Always compare the <strong>bag</strong> with the clock, and not only the drops.</p>''') + box("life", "gravity infusions", '''<ul>
<li><strong>Children:</strong> do not use gravity alone. Use a pump.</li>
<li><strong>Older adults, and heart or kidney disease:</strong> ask for a pump. A clamp that slips open can be dangerous.</li>
<li><strong>At home:</strong> mark the bag so that the client or family can see if it is on time, and leave a number to call.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>More than 10% ahead or behind, or the limit in your policy, and any sign of fluid overload.</li>
<li>Flow that stops when nothing is kinked: check the site for infiltration.</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("0900 Ringer's lactate 1,000 mL hung to run over 10 h = 100 mL/h. Set 15 gtt/mL, 25 gtt/min, counted x 1 min. Time tape on. Site R forearm clear. 0915 25 gtt/min. 1000 100 mL infused, 25 gtt/min, no swelling. Client knows not to adjust clamp. ——— Mika Laurent, BScN student")

CHANGE = skill_open('''<p>Bags run out, and tubing gets old. Each time the system is opened, germs can enter. So change things on time, and not more often than needed. A stopcock (<a href="#fig-stopcock">{{ref:stopcock}}</a>) adds open ports, so keep a sterile cap on each one that is not in use.</p>''',
 "bags and tubing", '''<p>A new bag needs a current order, just like the first one. Changing the tubing is part of running the infusion that was ordered. Follow your agency's times: they differ, and Table 14.14 shows why.</p>''',
 ["New bag, checked against the order", "New primary set, if it is due", "Sterile caps", "Alcohol wipes", "Flush syringe with 0.9% sodium chloride", "Labels", "Clean gloves"]) + '''
{{fig:bag_level}}
<h2 id="{ID}-when">When to change the tubing</h2>
''' + table("Table 14.14 How long tubing can stay up", ["What runs in it", "Change", "Source"], [
 ("Primary set that runs without a break, with the secondary set left attached", "No sooner than every 96 hours, and <strong>at least every 7 days</strong>. Many Canadian policies say 96 hours or 7 days.", "HSE (2026); Buetti et al. (2022); Fraser Health (2023b)"),
 ("Set that is connected and disconnected (intermittent)", "Every <strong>24 hours</strong> in many Canadian policies. The research has not settled this. Ireland's guidance does not accept this practice at all: once a set is disconnected, for any time, it is thrown away.", "Fraser Health (2023b); Buetti et al. (2022); HSE (2026)"),
 ("Blood", "After <strong>4 units or 4 hours</strong>. New set for platelets.", "Berta (2020)"),
 ("Nutrition with amino acids and glucose", "Every 24 hours.", "Fraser Health (2023b)"),
 ("Lipids", "With each bag, or at least every 12 hours. Other guidelines allow 24 hours.", "Fraser Health (2023b); HSE (2026)"),
 ("Propofol", "Every 6 to 12 hours, when the vial is changed.", "HSE (2026); O'Grady et al. (2011)"),
 ("Any set that was dropped, opened, or has blood stuck in it", "Right away.", "Standard nursing practice"),
], "A Cochrane review found that sets without blood or lipids can stay for up to 96 hours with no more infection (Ullman et al., 2013). Newer studies support up to 7 days (Buetti et al., 2022). Follow agency policy.") + '''
<p>A bag is different from the tubing. Many agencies throw away a bag 24 hours after it was spiked, even if fluid is left (Doyle &amp; McCutcheon, 2015; HSE, 2026). A bag is spiked only once (HSE, 2026).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.15 Changing an IV bag and tubing (★ critical step)", [
 (False, "Plan ahead. Read the fluid line on the bag (<a href=\"#fig-bag_level\">{{ref:bag_level}}</a>), and bring the new bag when about 100 mL is left.", "A bag that runs dry lets air into the line and the catheter may clot.", "Ontario Ministry of Health (2023), which says 150 mL; Doyle &amp; McCutcheon (2015), for 100 mL"),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Check the new bag against the order, not against the old bag.</strong>", "The old bag may be the wrong one, or the order may have changed.", "CNO ({y:medication})"),
 (False, "Check the site. If it is sore, swollen or leaking, change the site and not only the bag.", "New fluid into a bad site does more harm.", HSE),
 (False, "<strong>Bag only:</strong> pause the pump or close the roller clamp. Take the old bag down and hold it upright.", "Fluid does not spill, and air does not enter.", "Island Health (2021); Queensland Ambulance Service (2020); Doyle &amp; McCutcheon (2015)"),
 (True, "Pull the spike out of the old bag. Put it into the new bag <strong>without touching the spike or the port.</strong> If it touches anything, use a new set.", "Spike and port are sterile, and they open into the blood.", "Baxter Corporation (2018b); Berta (2020), for blood bags; HSE (2026)"),
 (False, "Hang the new bag. Check the drip chamber and look for air. Start again at the ordered rate.", "Air often enters during the change.", "Ontario Ministry of Health (2023), for the rate; Queensland Ambulance Service (2020); Doyle &amp; McCutcheon (2015)"),
 (False, "<strong>Tubing too:</strong> prime the new set with the new bag (Section 14.3). Keep the cap on the end.", "The client is without fluid for only a few seconds.", "Island Health (2021); HSE (2026); Doyle &amp; McCutcheon (2015)"),
 (True, "<strong>With a central line, lay the client down first.</strong> Clamp the lumen before you take off the old tubing, and keep it clamped until the new tubing is connected.", "An open central line can pull in air.", "LHSC (2023); McCarthy et al. (2016)"),
 (False, "Pause the old line. <strong>Clean your hands and put on clean gloves.</strong> Clamp the extension set, and loosen the old tubing.", "The clamp stops bleeding and keeps air out.", "LHSC (2023), for central lines; Doyle &amp; McCutcheon (2015)"),
 (False, "Take off the old tubing.", "The new set replaces all of it.", "Standard nursing practice"),
 (True, "<strong>Scrub the cap for 15 seconds and let it dry.</strong>", "Germs on the cap go into the blood.", HSE + "; McCarthy et al. (2016)"),
 (False, "Connect the new tubing with a twist.", "Makes a firm connection.", "McCarthy et al. (2016)"),
 (True, "Open all clamps. <strong>Trace the line from the client to the bag.</strong> Start the pump, or count the drops.", "A forgotten clamp stops the flow, and a wrong join sends it to the wrong place.", MIVI),
 (False, "Label the new tubing and bag with the date and time, and the date due (<a href=\"#fig-tubing_label\">{{ref:tubing_label}}</a>).", "Without a label, nobody can tell if it is old.", "Fraser Health (2023b)"),
 (False, "Complete your after-care routine (Section 1.1). Chart the change, the fluid that went in, and the site.", "The old bag's volume belongs on the intake record.", "CNO ({y:documentation})"),
]) + '''
<p class="small">Source note: In step 1, the Ontario standard for paramedics changes the bag when about 150 mL is left. The 100 mL is from a Canadian open textbook. Follow agency policy.</p>
{{fig:stopcock}}
{{fig:tubing_label}}
''' + box("life", "bag and tubing changes", '''<ul>
<li><strong>Infants and children:</strong> small bags, and less time off the pump. A few minutes without glucose can matter to a newborn.</li>
<li><strong>Clients on drugs that hold up the blood pressure:</strong> these lines must not stop, even for seconds. Only a trained RN changes them, with a second pump ready.</li>
<li><strong>At home:</strong> teach clean hands first, and the cap on the end always.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>A wrong fluid that has already been running. Stop it, keep the vein open, assess the client, and report. Keep the bag.</li>
<li>A line that came apart: clamp first (see air embolism in Section 14.11).</li>
<li>A fever or chills soon after a new bag was hung. Keep the bag for testing.</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("2210 Bag #3, 1,000 mL 0.9% NaCl, hung at 100 mL/h by pump as ordered. Primary tubing changed (day 4, per policy), labelled. Previous bag: 1,000 mL infused. Site L forearm clear, no pain. Infusing well at 2220. ——— Keanu Stonefish, RPN")

FLUSH = skill_open('''<p>A peripheral IV with nothing running through it is "locked" (<a href="#fig-lock_photo">{{ref:lock_photo}}</a>). The catheter stays full of 0.9% sodium chloride (saline) so that blood does not clot in it. <strong>Flushing</strong> cleans the catheter and shows that it works. <strong>Locking</strong> is the last part of the flush, which stays in the catheter until next time (Gorski, 2024).</p>''',
 "flushing", '''<p>Saline that goes into a vein is a drug given by injection, so it needs an order or a directive. Many agencies call theirs a flush protocol. Check that a prescriber has authorized it, and that it covers you. Heparin is a high-alert drug: never use it to lock a peripheral IV unless it is ordered.</p>''',
 ["Prefilled 10 mL syringe of 0.9% sodium chloride, for one client and one use", "Alcohol or chlorhexidine-alcohol wipes", "Clean gloves", "Sterile cap if needed"]) + '''
<h2 id="{ID}-when">When and how much</h2>
<p>Flush before and after every drug, after blood, between drugs that do not mix, and on a schedule when the IV is not used. Canadian protocols ask for <strong>3 mL</strong> (Fraser Health, 2023b) or <strong>3 to 5 mL</strong> (Ontario Health atHome, 2025) in an adult. The schedule ranges from at least every 12 hours in hospital to every 24 hours in the community (Fraser Health, 2023b; Gorski, 2024). The volume of the catheter is tiny, about 0.03 mL (Goossens, 2015); the rest rinses the cap and the extension set.</p>
{{tab:flush}}
''' + box("deeper", "four habits, and what the research says", '''<ul>
<li><strong>Saline or heparin?</strong> For peripheral IVs, saline is enough (Gorski, 2024; WHO, 2024). For central lines, a Cochrane review of 12 studies found no clear difference (López-Briz et al., 2022).</li>
<li><strong>Push-pause.</strong> Small pushes with short stops clean the catheter wall better in the laboratory. Studies in clients have not yet shown that it makes catheters last longer (Goossens, 2015). It costs nothing, and most policies ask for it.</li>
<li><strong>A 10 mL size syringe.</strong> Smaller syringes make more pressure when something blocks the line. Use the 10 mL size for every central line, and it is a good habit for all lines. The barrel size matters, not the amount in it.</li>
<li><strong>Clamp or disconnect first?</strong> It depends on the cap. With many caps, you clamp while you push the last 0.5 mL (Western Australia Department of Health, 2025). With a positive-pressure cap, you take off the syringe first and then clamp (Doyle &amp; McCutcheon, 2015). Read the package.</li></ul>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.17 Flushing and locking a peripheral IV (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order or directive, the reason, and how long the IV has been in.", "If the client does not need the IV, remove it and do not flush it.", HSE),
 (True, "Look at and feel the site. Ask, \"Does it hurt?\"", "Pain or swelling can mean that the catheter is no longer in the vein.", "Island Health (2021); Fraser Health (2023b); HSE (2026); Western Australia Department of Health (2025)"),
 (True, "<strong>If it is red, swollen, hard or sore, do not flush.</strong> Go to Section 14.10.", "Flushing a bad site pushes fluid into the tissue.", "Island Health (2021); Fraser Health (2023b); HSE (2026)"),
 (False, "Clean your hands and put on gloves. Open the syringe. Hold it upright and push out the air (<a href=\"#fig-flush_steps\">{{ref:flush_steps}}</a>).", "Moving the plunger first also frees it, so that it does not jump.", "WHO (2024); Doyle &amp; McCutcheon (2015)"),
 (True, "<strong>Scrub the cap for 15 seconds with friction. Let it dry.</strong> If it touches anything, start again.", "Germs on the cap go straight into the blood.", "LHSC (2024); Island Health (2021); HSE (2026)"),
 (False, "Connect the syringe with a twist. Open the clamp.", "A loose syringe leaks or lets in air.", "LHSC (2023), for central lines; Doyle &amp; McCutcheon (2015)"),
 (False, "Draw back gently for blood. If you see none, and the flush goes in easily with no pain or swelling, a peripheral IV may still work. Watch it closely, and do not use it for a drug that can harm tissue.", "Small catheters often give no blood. It is one sign among several.", "Standard nursing practice"),
 (False, "<strong>Flush 3 to 5 mL, 1 mL at a time, with a short stop between.</strong> Watch the skin above the site, and ask about pain.", "Early swelling shows best while you flush.", "Fraser Health (2023b); Ontario Health atHome (2025); Goossens (2015)"),
 (True, "<strong>If you feel resistance, stop.</strong> Check for a closed clamp, a kink or a bent arm.", "The block may be outside the vein.", "HSE (2026); Goossens (2015)"),
 (True, "If it still will not flush, remove it. Never force it.", "Force can split the catheter or push a clot into the blood.", "Hoffmann-La Roche (2018); HSE (2026)"),
 (False, "Leave the last 0.5 mL in the syringe. Clamp and disconnect in the order that the cap needs.", "Pushing the plunger to the end pulls blood back into the tip.", WA + "; " + DM),
 (False, "Wipe the cap. Check the dressing. Secure the extension set.", "A catheter that moves fails sooner.", "HSE (2026); Doyle &amp; McCutcheon (2015)"),
 (False, "Complete your after-care routine (Section 1.1). Throw away the syringe, even if saline is left. Chart the site and the flush.", "A used syringe is never used again, not even for the same client.", PUSH + "; CNO ({y:documentation})"),
]) + '''
<p class="small">Source note: For steps 5 and 13, no open Ontario or Canadian guideline, standard or policy was found in December 2026. The World Health Organization, the Irish health service and a Canadian open textbook are cited instead.</p>
{{fig:flush_steps}}
{{fig:lock_photo}}
''' + box("life", "flushing", '''<ul>
<li><strong>Newborns and small children:</strong> use the volume in your pediatric policy. Count every flush as fluid intake.</li>
<li><strong>Older adults:</strong> flush slowly. Small veins burst easily.</li>
<li><strong>Fluid or sodium limits:</strong> many flushes a day add up. Chart them.</li>
<li>Some clients taste or smell salt during the flush. Tell them that this is harmless.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>An IV that will not flush or hurts, when a drug is due. Say how late the drug will be.</li>
<li>Signs of infection: pus, a fever without another cause, spreading redness.</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("2000 L forearm 22 G, day 2: clear, soft, no pain. Cap scrubbed, blood return seen, flushed with 5 mL 0.9% NaCl, no resistance, locked. Still needed: IV antibiotic q8h until tomorrow. ——— Mika Laurent, BScN student")

PIGGY = skill_open('''<p>A secondary infusion is a small bag of medication, often an antibiotic, that runs through a port on the primary line. It is called a "piggyback". When it is empty, the primary fluid starts again by itself.</p>{{fig:piggyback}}''',
 "secondary infusions", '''<p>You need an order for the drug, dose, route and time, and your IV drug manual for the volume and the rate. Do the full medication checks (Section 12.1). Ask about allergies at the bedside every time: an IV antibiotic can cause anaphylaxis within minutes (Section 19.5).</p>''',
 ["Medication bag, labelled", "Secondary set and a hanger for the primary bag", "IV drug manual, and a compatibility chart", "Alcohol wipes", "Pump", "Flush syringes with 0.9% sodium chloride", "Labels"]) + '''
<h2 id="{ID}-why">Why the set-up matters</h2>
<p>Most pumps cannot tell which bag the fluid is coming from. In a Canadian simulation with 40 nurses, 11% of secondary infusions were started with the secondary clamp still closed. The pump then gave the primary fluid at the drug's rate, with <strong>no alarm</strong> (Pinkney et al., 2014). The client got no antibiotic, and the screen said "complete".</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.18 Giving a secondary (piggyback) medication (★ critical step)", [
 (True, "<strong>Check the order against the MAR,</strong> and do the first two medication checks as you prepare (Section 12.1).", "The checks catch a wrong drug, dose or rate.", "CNO ({y:medication}); " + RL),
 (True, "<strong>Look up if the drug can mix</strong> with the primary fluid and every drug in it. No information means not compatible: use another line, or stop, flush, give, and flush.", "Some pairs form crystals. Ceftriaxone must never meet Ringer's lactate in the line, for example, because the calcium binds to it.", ISL + "; " + RL),
 (False, "Read the label: drug, dose, volume, expiry. Check the bag for leaks and bits. Find the rate in the manual.", "Some drugs, such as vancomycin, cause flushing and low blood pressure if they run too fast.", STD),
 (False, "Clean your hands. Prepare in a quiet place, for one client at a time. Close the clamp on the secondary set, spike the bag, prime the line, and label it.", "Drug on the floor is a lost dose. A line with no label could hold anything.", STD),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Confirm two identifiers against the MAR, ask about allergies and what happened, and do the third check:</strong> the label on the bag against the MAR.", "IV drugs act at once. A severe allergy can kill within minutes, and nothing later will show that the bag went to someone else.", "Accreditation Canada (2020), for the two identifiers; Baxter Corporation (2018a); Island Health (2021)"),
 (False, "Clean your hands. Put on gloves if your risk assessment or policy calls for them.", "You have handled the pump, the bags and the labels. Germs on your hands can get into the line.", "Section 1.1; HSE (2026)"),
 (True, "Look at the site. Scrub the cap for 15 seconds, let it dry, and check the blood return and the flush.", "Many antibiotics irritate tissue.", ISL + "; " + HSE),
 (True, "<strong>Trace the primary line.</strong> Find the port <strong>above the pump</strong> and below the back-check valve (<a href=\"#fig-back_check\">{{ref:back_check}}</a>). Scrub it for 15 seconds, let it dry, and connect.", "Below the pump, the drug would run by gravity. Never use a line that carries insulin, heparin or blood.", MIVI + "; " + ISL),
 (False, "<strong>Hang the primary bag lower,</strong> on its hanger. The drug bag hangs higher (<a href=\"#fig-piggyback\">{{ref:piggyback}}</a>).", "The higher bag runs first. If the gap is too small, both run together.", MIVI + "; " + ISL),
 (True, "Program the pump for the <strong>secondary</strong> infusion: drug, rate and volume. Check that the primary rate is still right.", "A wrong rate can do harm. The pump goes back to the primary rate when the volume is done.", "ISMP Canada (2021), for programming errors; Manufacturer's instructions"),
 (True, "<strong>Open the secondary clamp all the way.</strong> Press start. <strong>Look at both drip chambers:</strong> the drug drips, and the primary is still.", "This 5-second look finds a closed clamp, the error that the pump cannot see.", MIVI),
 (False, "Stay for the first few minutes of a first dose. Come back in 15 minutes. Teach the client to call for itching, tight breathing or pain in the arm.", "Anaphylaxis usually starts early.", STD),
 (False, "When it ends, check that the bag is empty and that the primary runs at its own rate. Leave the empty secondary set attached.", "A set that stays connected has fewer chances to be contaminated.", "Fraser Health (2023b)"),
 (False, "Complete your after-care routine (Section 1.1). Chart the drug, dose, volume, start and end.", "Late or missed antibiotic doses matter.", "CNO ({y:documentation})"),
]) + '''
{{fig:back_check}}
<h2 id="{ID}-back">The next dose: back-priming</h2>
<p>You do not need a new secondary set for each dose. Lower the empty drug bag below the primary bag, and open its clamp. Primary fluid runs backward and washes the line. Island Health (2021) lets at least 30 mL flow back. Close the clamp, take off the old bag, and spike the new one. Do this only if the drugs can mix, or after the wash if your policy accepts it. Otherwise prime a new set. If the set is disconnected between doses, put a <strong>new sterile cap</strong> on the end. Do not loop it into its own port (Island Health, 2021).</p>
''' + box("judge", "\"complete\", but the bag is full", '''<p>The pump says that the 0900 antibiotic is complete. The drug bag is still full, and the clamp on its line is closed. The client received 100 mL of primary fluid too fast, and no drug. What do you do? Check the client, tell the prescriber, and ask when to give the dose. Do not just open the clamp and say nothing. Report the error. It is a known design trap, so others will fall into it too.</p>''') + box("life", "secondary infusions", '''<ul>
<li><strong>Children:</strong> drugs are often given by syringe pump, because the fluid in a small bag may be too much.</li>
<li><strong>Newborns (28 days or younger):</strong> ceftriaxone must not be given if they need any IV fluid that contains calcium, including parenteral nutrition, even through another line (Fresenius Kabi Canada, 2023).</li>
<li><strong>Older adults:</strong> check kidney function before some antibiotics. Ask about dizziness and hearing changes.</li>
<li><strong>Leftover drug:</strong> a secondary line can hold part of the dose. With a small bag, ask pharmacy how to flush it through.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>Any sign of allergy: stop the drug, keep the vein open with new tubing, call for help, and follow Section 19.5.</li>
<li>Cloudy fluid or bits in the line: stop, and change the line. Do not flush it through.</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("0900 Cefazolin 1 g in 50 mL IV over 30 min started by pump as secondary, above pump, primary bag lowered. Allergies: none, confirmed with client. Compatible with 0.9% NaCl. Drug chamber dripping, primary still. 0932 bag empty, primary at 75 mL/h. No itching or rash, site clear. ——— Daniela Moretti, RN")

IVPUSH = skill_open('''<p>An IV push is a dose of medication that you inject by hand, through a port or a lock, over a set time. It works in seconds to minutes. There is no bag to stop and no time to change your mind.</p>''',
 "IV push", '''<p>IV push is a controlled act, and the order must name the drug, dose, route and frequency. Who may do it depends on the employer. Many limit it to RNs, to certain units, or to a list of drugs. An RPN may give it where the employer allows it, the drug is on the list, and the client is less complex and more predictable (CNO, {y:rpn}). Students need to know their school's rule, which is often "no", or "only beside the RN".</p>''',
 ["Medication, in ready-to-use form if you can get it", "IV drug manual", "Two or three prefilled saline flush syringes", "Labels for syringes", "Filter needle for an ampule (Section 13.2)", "Alcohol wipes", "Watch or clock with seconds", "Monitoring and reversal drugs that the manual asks for"]) + box("safety", "Never by IV push", '''<ul>
<li><strong>Potassium chloride, at any strength.</strong> It can stop the heart (Baxter Corporation, 2018b; ISMP Canada, 2005).</li>
<li>Any drug for which your manual does not list IV push.</li>
<li>Anything through a line that carries blood, insulin, heparin, nutrition or chemotherapy (Doyle &amp; McCutcheon, 2015).</li>
<li>Anything drawn into a saline flush syringe (ISMP, 2015).</li></ul>''') + '''
<h2 id="{ID}-dilute">To dilute, or not?</h2>
<p>In a United States survey, more than 8 in 10 nurses said that they dilute IV push drugs, often by habit. Dilute only when the manual, the maker or pharmacy says so (ISMP, 2015). Extra steps bring errors and germs. If you must dilute, use a new empty syringe, and <strong>label it right away</strong>: drug, dose, total volume and time. Never draw a drug into a prefilled saline flush syringe. Its printed label still says saline, and the next person may believe it.</p>
{{tab:push_time}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 14.20 Giving an IV push medication (★ critical step)", [
 (True, "<strong>Look up the drug first:</strong> may it be pushed here, by you? What dose, strength, dilution, rate, and monitoring?", "\"Slowly\" means something different to everyone.", "Sandoz Canada (2026), for phenytoin; Island Health (2021); ISMP (2015)"),
 (True, "<strong>Check the order against the MAR,</strong> and do the first two medication checks as you prepare (Section 12.1).", "The checks catch a wrong drug, dose or route.", "CNO ({y:medication})"),
 (True, "<strong>If fluid is running, look up if the drug can mix with it</strong> and with every drug in it. No information means not compatible.", "Some pairs form crystals in the line. Phenytoin does this in glucose.", "Sandoz Canada (2026), for phenytoin; Island Health (2021)"),
 (False, "Clean your hands. Prepare one drug at a time, for one client, in a quiet place. <strong>Label the syringe right away.</strong>", "Clear fluids all look the same.", PUSH),
 (True, "<strong>For a high-alert drug, get an independent double check</strong> of the drug, the dose and the syringe (Section 12.2).", "A second person who works it out alone can catch your error.", "ISMP Canada (2024)"),
 (False, "Work out the pace. Dose in mL ÷ minutes = mL a minute. Then split it into small parts, such as every 15 or 30 seconds.", "Small parts are easier to keep even.", "ISMP (2015); Doyle &amp; McCutcheon (2015)"),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Confirm two identifiers against the MAR, ask about allergies, and do the third check:</strong> the label on the syringe against the MAR.", "There is no bag to stop. Nothing later will show that the drug went to someone else.", "Accreditation Canada (2020), for the two identifiers; CNO ({y:medication})"),
 (True, "Check the vital signs or laboratory result that the drug needs. <strong>If it is outside the limits in the order, hold the dose and call.</strong>", "For example, check the breathing rate and sedation before an opioid (Section 7.5).", "CNO ({y:medication})"),
 (False, "Clean your hands. Put on gloves if your risk assessment or policy calls for them.", "You have handled the client, the equipment and the labels. Germs on your hands can get into the line.", "Section 1.1; HSE (2026)"),
 (False, "Look at the site.", "A sore or swollen site is not safe for a drug.", "Island Health (2021); ISMP (2015)"),
 (False, "Use the <strong>port closest to the client</strong>. If the fluid cannot mix with the drug, stop it before you flush.", "From a far port, the drug arrives late, and perhaps when nobody is watching.", PUSH),
 (True, "Scrub the cap for 15 seconds and let it dry.", "Germs on the cap go into the blood.", "Sandoz Canada (2026), for phenytoin; Island Health (2021); ISMP (2015); HSE (2026)"),
 (True, "<strong>Check for a blood return, and flush with saline.</strong> Stop if there is pain, swelling or resistance.", "Some drugs destroy tissue if they leak.", "Sandoz Canada (2026), for phenytoin; Island Health (2021); ISMP (2015)"),
 (True, "Scrub again. Connect the drug (<a href=\"#fig-iv_push\">{{ref:iv_push}}</a>).", "Germs on the cap go into the blood.", "ISMP (2015)"),
 (True, "<strong>Inject at the rate in the manual, and watch the clock.</strong>", "Without a clock, nurses push faster than they think.", "Sandoz Canada (2026), for phenytoin; ISMP (2015)"),
 (True, "Look at the client's face, breathing and arm.", "A reaction or a leak can show there first.", "Sandoz Canada (2026), for phenytoin; ISMP (2015)"),
 (True, "<strong>Stop at once</strong> if the client has pain, flushing, chest tightness, dizziness, trouble breathing, or \"does not feel right\".", "This may be speed shock or an allergy.", "Baxter Corporation (2018a); Doyle &amp; McCutcheon (2015)"),
 (True, "Scrub, connect the saline, and give the <strong>first part of the flush at the same rate as the drug</strong>. About 1 mL of drug is still in the extension set. Then finish with push-pause.", "A fast flush pushes the rest of the drug in all at once.", "ISMP Canada (2014); ISMP (2015)"),
 (False, "Lock the line, or start the fluid again at its own rate.", "It is easy to forget to restart.", STD),
 (False, "Complete your after-care routine (Section 1.1). Check the client again when the drug should peak. Chart the dose, the time taken and the effect.", "The drug is not finished when the syringe is empty.", "CNO ({y:documentation}, {y:medication})"),
]) + '''
<p class="small">Source note: For step 6, no open Ontario or Canadian guideline, standard or policy was found in December 2026. A United States guideline and a Canadian open textbook are cited instead. Phenytoin is one example of a drug label that gives a top speed and a saline flush. Look up the label or manual for your own drug.</p>
<p><strong>Worked example.</strong> Order: furosemide 40 mg IV. The vial holds 10 mg/mL, so the dose is 4 mL. If the manual says "over 2 minutes", Table 14.19 shows the pace. Look up the rate in your own manual. It may be slower for larger doses.</p>
{{fig:iv_push}}
''' + box("safety", "Speed shock", '''<p>Speed shock is a sudden reaction to a drug that enters the blood too fast. Signs are a red face, headache, tight chest, irregular pulse, fainting and shock (Doyle &amp; McCutcheon, 2015). <strong>Stop the drug. Keep the vein open. Call for help. Take vital signs.</strong> Start resuscitation if there is no pulse (Section 19.2).</p>''') + box("life", "IV push", '''<ul>
<li><strong>Children:</strong> doses are by weight, and volumes are tiny. The drug left in the cap can be a large part of the dose. Only trained nurses do this.</li>
<li><strong>Older adults:</strong> a slower rate and a smaller dose are often ordered, above all for opioids and sedatives. Falls can follow.</li>
<li><strong>Pregnancy and breastfeeding:</strong> check the drug with pharmacy.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li>Any reaction, a drug that was pushed too fast, or a leak at the site.</li>
<li>No effect by the time that you expected one. Do not repeat the dose without an order.</li></ul>
<h2 id="{ID}-document">Documentation example</h2>
''' + doc("1120 BP 148/86, crackles to both bases, K 4.1. Furosemide 40 mg (4 mL) IV push over 2 min to L forearm lock as ordered. Blood return before, site clear after. Flushed: first 1 mL over 30 s, then 4 mL. 1150 voided 450 mL, resps 20, BP 136/80. ——— Daniela Moretti, RN")
