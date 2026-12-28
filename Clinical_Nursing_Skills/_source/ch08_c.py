from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE, INITIATE_SHORT

NG = skill_open(
 '<p>A <strong>nasogastric (NG) tube</strong> goes through the nose and down the esophagus into the stomach (<a href="#fig-ng_route">{{ref:ng_route}}</a>). It is used to drain the stomach, for example when the bowel is blocked, or to give formula, water and medication for a short time. If feeding will last 4 weeks or longer after a stroke, a gastrostomy tube is recommended instead (Heart and Stroke Foundation of Canada, 2025). Insertion is unpleasant for the client. Your calm voice and good preparation make a real difference.</p>',
 "A controlled act, and not for every client", '''<p>Putting an instrument past the point in the nose where the passages normally narrow, or beyond the larynx, is a <strong>controlled act</strong>. Both RNs and RPNs are authorized to do it when they have the competence (College of Nurses of Ontario [CNO], {y:scope}). ''' + INITIATE + '''</p>
<p>That list includes putting an instrument past the nasal passages or the larynx to help a person with health management activities (O. Reg. 275/94). In practice, the X-ray still needs an order, so plan the two together. Many agencies let only specially trained staff place small-bore tubes with a wire stylet. Students insert an NG tube only with direct supervision.</p>''',
 ["Order: type of tube, size and purpose", "NG tube (<a href=\"#fig-levin_tube\">{{ref:levin_tube}}</a> or <a href=\"#fig-fine_tube\">{{ref:fine_tube}}</a>)", "Water-soluble lubricant, or water if the tube has a built-in lubricant", "Measuring tape, marker and tape or a nose fixation device", "Penlight and tongue depressor", "Cup of water and a straw, <strong>only</strong> if the client is allowed to drink", "Enteral syringe, and pH strips for gastric fluid if your agency uses them", "Towel, tissues and a basin", "Suction and oxygen, checked", "Pulse oximeter", "Gloves, and a mask and eye protection: clients often gag, cough or sneeze"]) + '''
{{fig:ng_route}}
<h2 id="{ID}-types">Two kinds of tube</h2>
''' + table("Table 8.11 Large-bore and small-bore nasogastric tubes", ["Feature", "Large-bore (drainage) tube", "Small-bore (feeding) tube"], [
 ["Main use", "To drain air and fluid from the stomach", "To give formula, water and medication"],
 ["Feel", "Firm. Irritates the nose and throat more", "Soft and thin. More comfortable, but blocks easily"],
 ["Stylet", "None", "Often a wire stylet, to stiffen the tube for insertion"],
 ["Special points", "A double-lumen (sump) tube has a small second lumen that lets in air. Keep it open to the air, with its end above the level of the stomach", "It can slip into a lung with few signs. Never put the stylet back in while the tube is in the client"]],
 "Based on Ernstmeyer and Christman (2023), American Association of Critical-Care Nurses (AACN, 2020) and NSW Health (2023a).") + '''
{{fig:levin_tube}}
{{fig:fine_tube}}
''' + box("safety", "Stop and check before you put anything in the nose", '''<p>Do not insert a nasal tube, and call the physician, if the client has any of these (London Health Sciences Centre [LHSC], 2025; NSW Health, 2023a):</p>
<ul>
<li>a <strong>basal skull fracture</strong>, or a head or face injury where this has not been ruled out: the tube can pass into the brain (AACN, 2020)</li>
<li>a nasal or facial fracture, sinusitis or a nosebleed</li>
<li>esophageal varices, or liver cirrhosis even if no varices are known, a narrowing (stricture) of the esophagus, or recent bleeding from the stomach or esophagus</li>
<li>recent surgery on the nose, throat, esophagus or stomach, or any past surgery there, such as weight-loss surgery</li>
<li>a neck injury that is not stable</li>
<li>a bleeding problem, a blood thinner (such as warfarin, heparin, apixaban or rivaroxaban), or a clot-dissolving drug in the last 24 hours. An INR (a blood clotting test) above 2.0 is the point at which nurses in one Ontario intensive care unit ask the physician first (LHSC, 2025). Your agency may set a lower limit. A normal INR does not show that a client on apixaban or rivaroxaban is safe, because the test does not measure these drugs (BC Guidelines, 2024)</li>
<li>less alertness, or a weak cough or gag. The tube can enter the airway with no warning, so ask first</li>
</ul>
<p>These clients may need a tube through the mouth, or one that is placed by a specialist who can see where it goes.</p>''') + '''
<h2 id="{ID}-measure">How long should the tube be?</h2>
<p>Nurses were taught to measure from the tip of the <strong>n</strong>ose to the <strong>e</strong>arlobe to the <strong>x</strong>iphoid. This is the <strong>NEX</strong> method (<a href="#fig-tube_length">{{ref:tube_length}}</a>). It is the method in many older books, and it is often too short. In a 2023 review it was correct in no more than 72% of cases, and the authors said that it should no longer be used (Boeykens et al., 2023). A tube that is too short can end in the esophagus, where feed easily comes back up (<a href="#fig-tube_holes">{{ref:tube_holes}}</a>).</p>
{{fig:tube_length}}
{{fig:tube_holes}}
<ul>
<li><strong>NEX plus 10 cm, or XEN plus 10 cm</strong> (the same path, measured from the xiphoid up). Few tubes are too short, and up to 97% were in the right place in one review (Torsy et al., 2022). In a recent study of 108 clients in a neuro-intensive care unit, though, NEX plus 10 cm was too long in 91% (Deng et al., 2026).</li>
<li><strong>Corrected NEX (CoNEX):</strong> (NEX × 0.38696) + 30.37 + 6 cm. In a review it reached the right place in up to 99% of cases (Torsy et al., 2022), and in a study of 358 adults, all the tubes were well placed (De Lange et al., 2024). In the neuro-intensive care study, its results were between those of NEX and NEX plus 10 cm.</li>
</ul>
<p>The 2023 review recommends XEN plus 10 cm or CoNEX, but the best method is not settled. Use the one in your agency's policy, and tell your instructor if the policy still says plain NEX. No method can show that a tube has missed the lungs (Torsy et al., 2022).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 8.12 Inserting a nasogastric tube in an adult (★ critical step)", [
 (False, "Do the routine in Section 1.1.", "Sets up safe care.", "Section 1.1"),
 (True, "Check the order, the purpose and the safety list above. Ask about past nose injuries, surgery and blood thinners.", "A tube can go into the brain through a skull fracture, or can cause serious bleeding.", "AACN (2020); NSW Health (2023a); LHSC (2025)"),
 (True, "Look at and feel the abdomen. Do not start if you find a contraindication.", "What you find may rule the tube out.", "AACN (2020); NSW Health (2023a); LHSC (2025)"),
 (False, "Explain each part. Agree on a signal, such as a raised hand, that means \"pause\". Ask about a numbing medication if one can be ordered.", "A signal gives the client control. Lidocaine in the nose lowers pain.", "Doyle &amp; McCutcheon (2015); Lor et al. (2018)"),
 (False, "Sit the client up at 45° to 90°, with a pillow behind the head. Put the towel on the chest and the basin within reach. Put on the pulse oximeter. Suction is ready.", "Sitting up helps the tube to pass and lowers the risk of aspiration if the client vomits.", "LHSC (2021); NSW Health (2023a); Doyle &amp; McCutcheon (2015)"),
 (False, "Put on gloves, a mask and eye protection. Look in both nostrils. Close one at a time and ask the client to sniff. Choose the clearer side.", "Air moves better through the more open side.", "LHSC (2021); NSW Health (2023a)"),
 (False, "Measure with your agency's method. Mark the length on the tube.", "Too short leaves the tip in the esophagus. Too long lets the tube kink or enter the small bowel.", "Boeykens et al. (2023); Torsy et al. (2022)"),
 (False, "Lubricate the tip with water-soluble gel, or wet the tube if it has a built-in lubricant. Never use petroleum jelly.", "Petroleum jelly does not dissolve, and can harm the lungs.", "LHSC (2021); NSW Health (2023a); Doyle &amp; McCutcheon (2015), for petroleum jelly"),
 (False, "Slide the tube gently along the <strong>floor</strong> of the nose, straight back toward the spine. Do not point it up.", "The passage runs straight back, not up toward the eyes.", "NSW Health (2023a); Doyle &amp; McCutcheon (2015)"),
 (True, "If it does not pass, rotate it gently or try the other nostril. <strong>Never force it.</strong> After 2 tries that fail, or the number in your policy, stop and get someone with more experience.", "Force causes bleeding and can tear tissue.", "LHSC (2021); NSW Health (2023a), for two tries"),
 (False, "When the tube reaches the back of the throat, ask the client to tip the head forward and swallow. Let them sip water through a straw only if drinking is allowed. If not, ask for dry swallows.", "Swallowing closes the airway and opens the esophagus.", "LHSC (2021); NSW Health (2023a)"),
 (False, "Move the tube forward with each swallow until the mark is at the nostril. If the client gags, pause and let them breathe. Look in the mouth for a coiled tube.", "The tube moves most easily during a swallow. Gagging often means that it is coiled.", "LHSC (2021); NSW Health (2023a); Doyle &amp; McCutcheon (2015), for the coiled tube"),
 (True, "If the client coughs hard, cannot speak, is short of breath or turns blue or grey (look at the lips and tongue), or if the oxygen saturation falls, <strong>pull the tube back at once</strong>. If breathing does not settle right away, take the tube out and call for help. Let the client recover before anyone tries again.", "The tube may be in the airway. A small tube, or a client with a weak cough, may give no sign at all.", "NSW Health (2023a); AACN (2016)"),
 (False, "Tape the tube in place for now. Do the bedside checks in your policy, such as pH and the look of the fluid (Section 8.5). Connect a carbon dioxide detector if your agency uses one.", "These help you to decide whether to send the client for an X-ray or to start again.", "AACN (2016)"),
 (True, "<strong>Put nothing down the tube</strong>: no water, formula or medication.", "In one large study, about 2 in 100 narrow tubes went into the airway.", "AACN (2016, 2020); NSW Health (2023a)"),
 (True, "Get an X-ray that shows the whole tube, and wait for a qualified person to confirm it in writing.", "An X-ray is the best proof for a tube placed blindly.", "AACN (2016, 2020); NSW Health (2023a)"),
 (True, "Leave a stylet in or take it out as policy says. It must be out before the tube is used, and it never goes back in.", "A stiff wire that comes out past the end of the tube can injure the esophagus or the stomach.", "AACN (2016, 2020); NSW Health (2023a); Malik (2025), for the injury"),
 (True, "After it is confirmed, mark the tube where it leaves the nostril. Record the mark in centimetres.", "The mark shows whether the tube moves later.", "AACN (2016); NSW Health (2023a); LHSC (2025)"),
 (True, "Secure the tube (<a href=\"#fig-ng_secured\">{{ref:ng_secured}}</a>) so that it does not press on the nostril, and fasten it to the gown.", "A loose tube can slide up, and the next feed could go into the lungs. Pressure on the nostril causes injury.", "AACN (2016); NSW Health (2023a); LHSC (2025)"),
 (False, "Complete the closing routine.", "Leaves the client safe.", "Section 1.1")]) + '''
<p class="small">Source note: LHSC (2021) is the procedure of one Ontario intensive care unit. No Ontario or Canadian guideline was found in December 2026 for the direction of the tube in the nose (step 9) or for stopping after two tries (step 10). An Australian guideline, NSW Health (2023a), is cited for these.</p>
{{fig:ng_secured}}
<p>Some Ontario hospitals use two steps and two X-rays for a feeding tube. At London Health Sciences Centre, the tube stops at about 30 to 35 cm for a chest X-ray that rules out the airway. It then goes on to the stomach, and a second X-ray checks the final place (LHSC, 2021). Follow your agency's policy.</p>
''' + box("judge", "If the tube is only for drainage", '''<p>A large tube that only drains the stomach is sometimes connected to suction before an X-ray, if the fluid that comes back is clearly from the stomach and the policy allows it. The moment anyone wants to put something <strong>into</strong> that tube, the rule changes: it needs an X-ray first (AACN, 2016). Use the suction setting in the order. Suction that is too strong damages the stomach lining.</p>
<p>Check every 4 hours, or as ordered, that the tube still drains. Record the amount and the colour as output, and report blood or a sudden change. Follow the fluid balance and the electrolytes. Flush the tube only as ordered. The small vent lumen is for air only, so put nothing into it. Keep its open end above the level of the stomach, or use an anti-reflux valve, so that stomach fluid does not run back out through it (NSW Health, 2023a).</p>''') + box("life", "Children, older adults and clients who are confused", '''<ul>
<li><strong>Infants and children:</strong> the methods and formulas on this page are for adults. Pediatric units use their own measurements, smaller tubes and their own rules for checks. Follow them.</li>
<li><strong>Older adults:</strong> the skin of the nostril is thin. Change the tape and look at the skin every shift.</li>
<li><strong>Confusion:</strong> a client who pulls at the tube may be in pain, or may not know what it is. Cover it, distract, and bring in family. Restraints are a last resort (Chapter 18).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("This is Tamar, student nurse on 6 West, with my instructor. We could not place the NG tube for Ms. Colette Marchand.",
 "She is 58 and has a bowel obstruction. The order is for an 18 French tube to low suction. She takes no blood thinners.",
 "We tried once on the right and once on the left. She coughed hard on the second try and her SpO<sub>2</sub> fell to 89%. We took the tube out, and it came back to 96% on room air in one minute. She has a small nosebleed that has stopped. She vomited 200 mL of green fluid.",
 "Could you see her now? We think that she needs someone with more experience to place it. Do you want anything for nausea and pain first?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-14 1040 Size 8 Fr small-bore NG tube inserted via left nostril, with consent, on first attempt; CoNEX length 56 cm. SpO2 97 to 98% on room air throughout. No coughing. No fluid or medication given through tube. Chest/upper abdominal X-ray done 1105. 1140 Placement in stomach confirmed by Dr. S. Szalai; report in chart. Stylet removed per policy. Tube marked at nostril: 56 cm. Secured to nose and gown; nostril skin intact. — T. Student, RN student, with M. Brandvold, RN")

VERIFY = skill_open(
 '<p>Formula in a lung can kill. That is why you check a feeding tube every time, even if it worked an hour ago. There are two separate questions. <strong>Was it ever confirmed?</strong> A new tube needs an X-ray. <strong>Is it still there?</strong> A tube that was confirmed can move when the client coughs, vomits or pulls on it (Table 8.13).</p>{{fig:xray}}',
 "Everyone who uses the tube checks the tube", '''<p>Checking placement is an assessment. RNs and RPNs both do it, and whoever gives the next feed or medication is responsible for the check. An X-ray needs an order. A nurse does not decide placement from an X-ray alone, unless the agency has trained and authorized nurses to do so. Wait for the written result from a physician, radiologist or other authorized person.</p>''',
 ["The chart: the X-ray result, the tube size and the centimetre mark", "Penlight", "Measuring tape, if the tube has no marks", "60 mL enteral syringe", "pH strips made for gastric fluid, with clear steps between 5 and 6, in date (<a href=\"#fig-ph_strips\">{{ref:ph_strips}}</a>)", "Gloves"]) + '''
{{tab:placement_path}}
<h2 id="{ID}-methods">Which methods can you trust?</h2>
''' + table("Table 8.14 Methods for checking where a tube is", ["Method", "What it can tell you", "Use it?"], [
 ["X-ray of the whole tube", "Where the tube goes and where the tip is. It can be misread (<a href=\"#fig-xray\">{{ref:xray}}</a>), so a qualified person must read it", "<strong>Yes.</strong> Before the first use of every tube that was placed blindly"],
 ["Mark at the nostril and length outside", "Whether the tube has moved since the X-ray. It cannot show a tube that has curled up inside", "<strong>Yes.</strong> Every time"],
 ["pH of fluid from the tube", "pH 5.5 or lower fits with the stomach. Some agencies set the limit at 5.0. A high pH does not prove that the tube is wrong", "<strong>Yes, as one part</strong> of the check, where policy says so"],
 ["Look of the fluid", "Stomach fluid is often clear, pale yellow or green. Fluid from a lung can look the same", "Supports other checks. Never alone"],
 ["Carbon dioxide detector", "Suggests that a tube is in the airway during insertion", "Supports other checks. Never alone"],
 ["Air and a stethoscope (\"whoosh test\")", "Nothing reliable. The sound carries from the lung or the esophagus", "<strong>No. Never</strong>"],
 ["End of the tube in water, to look for bubbles", "Nothing reliable", "<strong>No. Never</strong>"]],
 "Based on American Association of Critical-Care Nurses (AACN, 2016), Boeykens et al. (2023), McGill University Health Centre (2016) and National Institute for Health and Care Excellence (NICE, 2017).") + '''
''' + box("safety", "A gastrostomy tube has its own checks", '''<p>Table 8.15 is for tubes that go in through the nose. A gastrostomy tube goes through the wall of the abdomen (Section 8.8). Check it in this way before each use:</p>
<ul>
<li>Compare the number at the skin, or the length outside, with the chart (National Institute for Health and Care Excellence [NICE], 2017; Nova Scotia Health, 2023).</li>
<li>Look at the site for leaking, and check that the outer disc has not moved.</li>
<li>Ask about pain, now and as you flush.</li>
</ul>
<p><strong>Do not use the tube, and report,</strong> if the number has changed, if flushing hurts or the tube is hard to flush, or if the tube was replaced and no confirmation is recorded. The X-ray rule in Table 8.15 is for tubes that were placed blindly (AACN, 2016). It does not apply to a gastrostomy tube that is in a healed tract and has not moved.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 8.15 Checking a nasal feeding tube before each use (★ critical step)", [
 (True, "Find the X-ray result in the chart. It must say that <strong>this</strong> tube is in the right place for feeding. If it is not there, do not use the tube.", "A new or replaced tube starts again: it needs its own X-ray.", "AACN (2016); NSW Health (2023a)"),
 (False, "Do the routine in Section 1.1.", "Sets up safe care.", "Section 1.1"),
 (False, "Ask, \"Does the tube feel different? Any coughing, choking or vomiting?\"", "The client may feel the change first.", "Agency policy"),
 (False, "Look at the client. Check breathing, oxygen saturation (SpO<sub>2</sub>) and voice. If the client has new coughing, shortness of breath or a drop in SpO<sub>2</sub>, stop any feed and do not use the tube.", "These may be signs of a tube in the airway, or of aspiration.", "McGill University Health Centre (2016); Doyle &amp; McCutcheon (2015)"),
 (True, "Compare the mark at the nostril with the number in the chart. Check it before each use, and every 4 hours during a continuous feed. Check it again after vomiting, retching, hard coughing or trouble breathing, after the client is repositioned or moved to another unit, and whenever the tape is loose.", "A longer piece outside means that the tip has moved up.", "AACN (2016); NSW Health (2023a); McGill University Health Centre (2016)"),
 (False, "Clean your hands and put on gloves. Look in the mouth with a penlight. Check the tape and the nostril.", "A tube can coil in the throat while the mark at the nose stays the same.", "NSW Health (2023a)"),
 (False, "If policy includes pH: stop the feed and wait for the time in the policy, often 1 hour. Do not stop a continuous feed only to test pH, unless policy says so.", "Formula and water raise the pH, so a test done too soon is misleading. Stopping often means that the client gets less food.", "McGill University Health Centre (2016)"),
 (False, "Draw back fluid slowly with a 60 mL enteral syringe (<a href=\"#fig-sump_syringe\">{{ref:sump_syringe}}</a>). If nothing comes, push in a little air to clear the tube, turn the client onto the left side, wait, and try again. If there is still no fluid, go to step 10.", "A small syringe can pull too hard. The tip may be against the stomach wall or above the fluid.", "NSW Health (2023a); Hospital for Sick Children (2026a)"),
 (False, "Put a few drops on the strip and read it against the chart, at the time stated on the pack. <strong>5.5 or lower</strong> fits with the stomach. If your agency's limit is lower, such as 5.0, use that.", "Stomach fluid is acidic, and fluid from the lungs usually is not. Values between 5 and 6 are hard to read, so ask a second person.", "NICE (2017); Hospital for Sick Children (2026a); Boeykens et al. (2023)"),
 (True, "If the pH is higher than the limit, or if <strong>any</strong> check is not as expected, do not use the tube. Think about the cause (below), repeat once if policy allows, and ask for an X-ray.", "When there is doubt, an X-ray gives the answer.", "NSW Health (2023a); McGill University Health Centre (2016)"),
 (True, "Never use air and a stethoscope, or bubbles in water, to settle the doubt.", "These tests have missed tubes that were in the lung, and people have died.", "AACN (2016); Boeykens et al. (2023)"),
 (False, "If everything is as expected, flush and use the tube. Record the mark, the pH if tested, and how the client is. Complete the closing routine.", "The next nurse needs your numbers.", "College of Nurses of Ontario (CNO, {y:documentation})")]) + '''
{{fig:sump_syringe}}
{{fig:ph_strips}}
<h2 id="{ID}-ph">Why the pH may be high in a tube that is in the right place</h2>
<ul>
<li>The client was fed in the last hour, or the feed runs all the time.</li>
<li>Water or medication has just gone down the tube.</li>
<li>The client takes a medication that lowers stomach acid, such as omeprazole, lansoprazole or calcium carbonate (Hospital for Sick Children, 2026a).</li>
<li>The tip is in the small bowel, where the fluid is not acidic.</li>
</ul>
<p>In one review, about half of the pH checks done at the end of insertion were above the limit (Boeykens et al., 2023). So pH gives a useful "yes", but a poor "no". And a low pH cannot rule out every problem: the tip may be in the esophagus with acid around it, or the client may have breathed in stomach fluid.</p>
<p><strong>Some clients always have a high pH, or a tube that gives no fluid.</strong> Do not decide alone that this is normal. Ask the prescriber for a written plan that says which checks to use. Without a plan, do not use the tube, and ask for an X-ray.</p>
''' + box("deeper", "Sources do not fully agree", '''<ul>
<li><strong>What pH?</strong> A national guideline for adults in England (NICE, 2017) and the Hospital for Sick Children (2026a) in Toronto use 5.5 or lower. A guideline for adults in Australia (NSW Health, 2023a) uses 5 or lower, and so does a 2023 review, which warns that strips are hard to read between 5 and 6 (Boeykens et al., 2023). The lower limit is stricter: it misses fewer tubes that are in the wrong place, and sends more clients for an X-ray. This book uses 5.5 or lower, unless your agency's limit is lower.</li>
<li><strong>Is pH enough for a new tube?</strong> In England and in New South Wales, a good pH result can be enough for a new tube in many clients (NICE, 2017; NSW Health, 2023a). The AACN says that every tube placed blindly needs an X-ray before first use, and a hospital order set in Alberta includes an X-ray to confirm placement (Alberta Health Services [AHS], 2025). This book teaches the X-ray.</li>
<li><strong>How often?</strong> Published advice ranges from every 4 hours to once a shift, and often adds a check before each feed or medication (McGill University Health Centre, 2016). Do both: before every use, and every 4 hours during a continuous feed. Add a check after anything that can move the tube, such as vomiting, hard coughing, repositioning or a move to another unit (NSW Health, 2023a).</li>
</ul>''') + box("life", "At home and in children", '''<ul>
<li><strong>Children:</strong> many children have nasogastric (NG) tubes that are changed at home. Families are taught to check the pH before each use. SickKids teaches them to check every 8 hours during a continuous feed, and after coughing, choking, vomiting or a change in breathing (Hospital for Sick Children, 2026a).</li>
<li><strong>Long-term care and home:</strong> an X-ray means a trip to hospital, so prevent the problem. Secure the tube well and check the mark at every visit.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("I am calling about Mr. Luis Figueroa, 77, on the stroke unit. His feeding tube may have moved. I have stopped the feed.",
 "He has an 8 French NG tube. It was confirmed by X-ray two days ago with the mark at 55 cm. His feed was running at 60 mL/h.",
 "He vomited at 1410. The mark is now at 48 cm, so 7 cm has come out. Respirations 24, SpO<sub>2</sub> 93% on room air; it was 96%. He has a wet cough. The feed has been off since 1411 and he is sitting up.",
 "Could you assess him now? I would like an order for an X-ray. He had insulin at 1200, so what should we do about his blood glucose while the feed is off?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-17 1600 Before feed: small-bore NG tube, left nostril, mark at 56 cm (same as X-ray confirmation 2026-08-14 1140). Not coiled in mouth. Aspirate 5 mL, pale green, pH 4.5. Respirations 16, SpO2 97% on room air, no cough. Nostril skin intact. Tube used. — T. Student, RN student")

FEED = skill_open(
 '<p><strong>Enteral feeding</strong> gives formula through a tube into the stomach or small bowel. It is used when the gut works but the client cannot eat enough safely. It can be given as a few larger feeds each day or slowly by pump.</p>{{fig:pump}}',
 "An order for the formula, the route and the rate", '''<p>A feed needs an order that names the client, the formula, the tube, the method, the volume or rate, and the water flushes. RNs and RPNs both give enteral feeds. Giving a feed through a tube that goes past the nasal passages or into an artificial opening in the body is part of a <strong>controlled act</strong> (College of Nurses of Ontario [CNO], {y:scope}). ''' + INITIATE_SHORT + ''' A dietitian often plans the feed. Family members can be taught to give feeds at home.</p>''',
 ["Order and the chart record of placement", "Formula, in date and at room temperature (<a href=\"#fig-formula\">{{ref:formula}}</a>)", "Feeding set or 60 mL enteral syringe, and an enteral feeding pump if ordered (<a href=\"#fig-pump\">{{ref:pump}}</a>)", "Label: name, formula, rate, date and time hung, your initials", "Water for flushes: drinking water, or sterile water if policy or the client's condition calls for it", "Equipment to check placement (Section 8.5)", "Gloves and a towel"]) + '''
{{fig:formula}}
<h2 id="{ID}-ways">Three ways to give a feed</h2>
''' + table("Table 8.16 Bolus, gravity and pump feeding", ["Method", "How it works", "Points to remember"], [
 ["Bolus by syringe", "A set volume, often 200 to 400 mL, 4 to 6 times a day, over 15 to 60 minutes", "Only into the stomach, never into the small bowel. Let it flow by gravity; do not push it"],
 ["Gravity (intermittent)", "Formula runs from a bag or container through a roller clamp", "Simple, but the rate changes when the client moves"],
 ["Pump (continuous or at night)", "A set rate in mL/h", "Steadier. Used for the small bowel, for clients who are very ill, and for those who do not tolerate a bolus"]],
 "Based on Bischoff et al. (2022) and Ernstmeyer and Christman (2023).") + '''
<h2 id="{ID}-hang">How long can formula hang?</h2>
<p>Formula is an ideal place for bacteria to grow. The time starts when you open or spike the container.</p>
''' + table("Table 8.17 Hang times at room temperature in hospital", ["Type of feed", "Longest hang time"], [
 ["<strong>Closed system:</strong> a sealed, ready-to-hang container", "24 hours in many hospitals; up to 48 hours if the manufacturer and policy allow"],
 ["<strong>Open system:</strong> ready-to-use formula poured from a can or carton into a bag", "8 hours"],
 ["Formula mixed from powder, or with something added", "4 hours"],
 ["Home-made blended food", "2 hours"]],
 "Based on American Society for Parenteral and Enteral Nutrition (ASPEN, 2024) and Alberta Health Services (AHS, n.d.-b). The AHS times are for children. Newborns, babies born early and clients with weak immune systems need shorter times. Never top up old formula with new.") + '''
<p><strong>Change the bag and the tubing too:</strong> every 24 hours for an open system, and often up to 48 hours for a closed one (ASPEN, 2026). Follow the manufacturer and your policy.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 8.18 Giving an enteral feed (★ critical step)", [
 (False, "Do the routine in Section 1.1.", "Sets up safe care.", "Section 1.1"),
 (False, "Compare the label on the formula with the order: client, formula, strength, route, rate or volume, and expiry.", "The wrong formula can cause harm, for example in kidney disease or an allergy.", "ASPEN (2024)"),
 (True, "Raise the head of the bed to 30° to 45° (<a href=\"#fig-bed_angle\">{{ref:bed_angle}}</a>), and aim for 45° if the client can manage it. If the client must lie flat, tilt the whole bed with the head up, if allowed.", "Lying flat raises the risk that feed will come up and be aspirated.", "Critical Care Nutrition (2015a); NSW Health (2023a); London Health Sciences Centre (LHSC, 2025)"),
 (True, "Clean your hands, put on gloves and check the position of the tube (Section 8.5: use Table 8.15 for a nasal tube, and the gastrostomy checks for a gastrostomy tube). Look at and feel the abdomen. Ask about nausea, pain and the last bowel movement.", "Never feed through a tube that you have not checked.", "American Association of Critical-Care Nurses (AACN, 2016); NSW Health (2023a)"),
 (False, "Take off your gloves, clean your hands and put on new gloves. Set up without touching the inside of the connections. Use clean equipment for each client, and write the date and time on the container and the set.", "Poor hand washing and extra handling let bacteria into the formula.", "AHS (n.d.-b); ASPEN (2024)"),
 (False, "Fill the line with formula before you connect it. Close the roller clamp of a gravity set before you fill the bag, and again when the line is full.", "Air in the stomach causes bloating.", "Nova Scotia Health (2023); Memorial Sloan Kettering Cancer Center (2023), for the clamp"),
 (False, "Flush the tube with water: 30 mL for most adults, or the amount ordered. Pinch or clamp the tube each time you open it.", "Water shows that the tube is open and helps to keep it open. An open tube leaks.", "Bischoff et al. (2022); LHSC (2025); Nova Scotia Health (2023)"),
 (True, "<strong>Trace the line</strong> with your hand from the container to the client's tube, and then connect. Use enteral connectors only. Do this again at each handover and after each move.", "Formula that goes into a vein can kill. In one review of 116 such errors, 21 people died.", "Institute for Safe Medication Practices Canada (2011); Institute for Safe Medication Practices (2024)"),
 (False, "<strong>Bolus:</strong> pinch the tube, attach the syringe without its plunger, and pour in the formula. Release the tube, and let it run in by gravity. Raise the syringe to speed it up, and lower it to slow it down. Refill before it is empty.", "A slow flow causes less cramping. An empty syringe lets in air.", "Bischoff et al. (2022); Ernstmeyer &amp; Christman (2023)"),
 (False, "<strong>Gravity:</strong> hang the bag above the client, as policy says. Open the roller clamp slowly. Count the drops, and adjust the clamp so that the feed ends in the time ordered. Check it often, and after the client moves.", "With the clamp wide open, the whole feed can run in at once.", "Memorial Sloan Kettering Cancer Center (2023); Standard nursing practice"),
 (True, "<strong>Pump:</strong> set the rate and the volume. Read them back against the order before you press start.", "A wrong rate can run for hours before anyone sees it.", "ASPEN (2024)"),
 (True, "Stay at the start, and then check often. Stop the feed if the client vomits, coughs, chokes or is short of breath, or if the abdomen is hard and swollen. Turn off the feed <strong>before</strong> you lay the bed flat.", "Stopping at once limits how much goes into the airway.", "LHSC (2025), for vomiting; NSW Health (2023a); Nova Scotia Health (2023), for not lying flat"),
 (False, "Flush after each bolus or gravity feed, and then clamp and cap the tube. During a continuous feed, flush every 4 to 6 hours, as ordered.", "Formula that sits in the tube blocks it.", "Bischoff et al. (2022); LHSC (2025); Nova Scotia Health (2023)"),
 (False, "After a bolus or gravity feed, keep the head up for at least 30 to 60 minutes.", "The stomach needs time to empty.", "Nova Scotia Health (2023); Ernstmeyer &amp; Christman (2023)"),
 (False, "Record the formula, the volume, the flushes, the mark, the position of the bed and how the client is. Add all the fluid to the intake. Give mouth care often, even if the client does not eat. Complete the closing routine.", "A dry, dirty mouth is uncomfortable and adds to the risk of pneumonia.", "CNO ({y:documentation}); Heart and Stroke Foundation of Canada (2021)")]) + '''
<p class="small">Source note: no Ontario or Canadian guideline was found in December 2026 for reading the pump settings back against the order (step 11). An American guideline, ASPEN (2024), is cited. No source was found that tells you in so many words to turn off the feed before you lay the bed flat (step 12). It follows from the advice not to lie flat during a feed.</p>
{{fig:bed_angle}}
<h2 id="{ID}-grv">Should you check what is left in the stomach?</h2>
<p>The <strong>gastric residual volume (GRV)</strong> is the amount you can draw back from the stomach. Nurses used to check it every 4 hours and stop the feed for small amounts. Clients then went hungry, and tubes blocked. The advice has changed, but the sources do not all say the same thing:</p>
<ul>
<li><strong>ASPEN (2024)</strong> says not to use GRV as part of routine care to monitor intensive care clients.</li>
<li><strong>The Canadian critical care guidelines (2015)</strong> are older. They found too little evidence to say that checks should be dropped. They suggest a limit of 250 mL or 500 mL, or somewhere between, checked every 4 or 8 hours (Critical Care Nutrition, 2015b).</li>
<li><strong>A hospital example from Ontario:</strong> check every 12 hours until the client has tolerated the full rate for 24 hours, and then stop. Above 300 mL, tell the physician. Keep feeding up to 500 mL if there are no other signs of trouble (LHSC, 2025).</li>
<li><strong>A Cochrane review (2021)</strong> of 8 trials found the evidence very uncertain. With no checks there was more vomiting, but there was no clear rise in pneumonia (Yasuda et al., 2021).</li>
</ul>
<p><strong>What this means for you:</strong> check GRV only if your policy or an order says so. If you do check it, put the fluid back, because it is food, and then flush. Some policies discard a volume above 300 mL (LHSC, 2025). Do not stop a feed for a small amount alone. Look at the whole client: vomiting, a swollen or hard abdomen, pain, and no gas or stool. Never draw back from a tube in the small bowel to check GRV (LHSC, 2025).</p>
<h2 id="{ID}-problems">Solving problems</h2>
''' + table("Table 8.19 Common problems during tube feeding", ["Problem", "What to do first", "Then"], [
 ["Vomiting, choking, shortness of breath", "Stop the feed. Sit the client up. Suction if needed. Check oxygen saturation (SpO<sub>2</sub>)", "Call for help. Do not restart until the client and the tube have been assessed"],
 ["Diarrhea", "Check hand hygiene, hang time and new medications, such as antibiotics or liquid medications that contain sorbitol", "Report it. A stool test may be needed. Do not stop the feed on your own"],
 ["Blocked tube", "Try warm water in a 60 mL enteral syringe, with gentle push and pull. Never force it, and never use a wire", "Report it. An enzyme mixture needs an order. Do not use juice or cola"],
 ["Feed stopped, and the client has had insulin or a diabetes pill", "Check the blood glucose now. Call the prescriber at once", "Intravenous (IV) dextrose may be needed to prevent hypoglycemia (Malcolm et al., 2018; Section 19.7)"],
 ["Weakness, confusion, swelling or an irregular pulse in the first days of feeding", "Check the vital signs. Call the prescriber <strong>now</strong>. If the client has chest pain, faints, is very short of breath or is hard to wake, call the emergency team first", "This could be refeeding syndrome in a client who was malnourished. Blood tests are needed (da Silva et al., 2020). Ask about heart monitoring and a slower feed"]],
 "Based on AHS (n.d.-c), Bischoff et al. (2022), Ernstmeyer and Christman (2023), Malcolm et al. (2018) and NSW Health (2023a).") + '''
<p>People on continuous feeds who have diabetes usually need a blood glucose check every 4 to 6 hours (Malcolm et al., 2018).</p>
''' + box("rn", "The first week of feeding a malnourished client", '''<p>When a starved person is fed again, phosphate, potassium and magnesium move from the blood into the cells, and the blood levels can fall fast (Crook, 2014). This is <strong>refeeding syndrome</strong>. It can harm the heart, the lungs, the nerves and the muscles (Kraft et al., 2005). It shows within 5 days of starting to feed (da Silva et al., 2020).</p>
<p><strong>Find the risk before the first bag.</strong> One British guideline calls the risk high if the client has any <strong>one</strong> of these (National Institute for Health and Care Excellence [NICE], 2017):</p>
<ul>
<li>body mass index below 16 kg/m<sup>2</sup></li>
<li>weight loss of more than 15% in 3 to 6 months, without trying</li>
<li>little or no food for more than 10 days</li>
<li>low potassium, phosphate or magnesium before feeding starts.</li>
</ul>
<p>The risk is also high with <strong>two</strong> milder signs: body mass index below 18.5 kg/m<sup>2</sup>, weight loss of more than 10%, little or no food for more than 5 days, or a history of heavy alcohol use or of medications such as insulin, chemotherapy or diuretics.</p>
<p><strong>What the RN does:</strong></p>
<ul>
<li><strong>Question a feed ordered at the full rate</strong> for a client at high risk. The same guideline suggests no more than 10 kcal/kg a day at first, rising over 4 to 7 days. For a 50 kg client, that is 500 kcal a day. With a 1 kcal/mL formula, it is about 21 mL/h over 24 hours. The dietitian and the prescriber set the rate.</li>
<li><strong>Ask about thiamine.</strong> The first dose is given before feeding starts.</li>
<li><strong>Follow the trend</strong> in phosphate, potassium and magnesium every day. One normal result on day 1 does not clear the client. A drop of 10% or more in the first 5 days already meets the definition (da Silva et al., 2020).</li>
<li><strong>Join the signs together.</strong> New swelling, a fast pulse, more oxygen needed and a falling phosphate on day 3 may be one problem, not four. Call the prescriber now, and ask whether to slow the feed and start heart monitoring.</li>
<li><strong>Do not "catch up" a missed feed</strong> by raising the rate, unless an order or a volume-based protocol says how.</li>
</ul>''') + '''
''' + box("life", "Children, older adults and home", '''<ul>
<li><strong>Children:</strong> rates, flush volumes and hang times are smaller. Hold and talk to a baby during a feed, and offer a soother if the plan allows. Feeding is also a time to bond.</li>
<li><strong>Older adults:</strong> watch for fluid overload in heart or kidney disease. Count every flush.</li>
<li><strong>Home:</strong> ask what the family already does well. Some people use blended home food. This needs a dietitian's plan, a large enough tube and careful food safety.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("I am calling about Mrs. Anneke de Wit, 69, on 2 South. She is not tolerating her tube feed.",
 "She has had a nasogastric feed at 70 mL/h since yesterday. The X-ray confirmed the tube, and the mark has not moved.",
 "She has vomited twice since 1300. Her abdomen is hard and swollen. She has passed no gas or stool for three days. SpO<sub>2</sub> is 95% on room air. I stopped the feed at 1315 and she is sitting at 45°.",
 "Could you assess her now? She is on long-acting insulin, and her glucose is 6.2 mmol/L. Do you want IV dextrose and more glucose checks while the feed is off?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-20 2000 Continuous feed via NG tube, 60 mL/h by enteral pump, as ordered. Closed-system container hung 1200, due to change 2026-08-21 1200. Mark 56 cm, unchanged. Head of bed 40°. Abdomen soft, no nausea; bowel movement this morning. Flushed with 30 mL water. Intake 1600 to 2000: formula 240 mL, water 30 mL. Mouth care given. — T. Student, RN student")
