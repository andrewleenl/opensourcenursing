from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE_SHORT

STD = "Standard nursing practice"
RCN = "Royal College of Nursing (2026)"
HCA = "Alberta Health Services (2023)"
NBD = "Alberta Health Services (2022)"
ORN = "Ernstmeyer &amp; Christman (2023)"
FDA = "U.S. Food and Drug Administration (2023)"
GALE = "Martelli (n.d.)"
SCIP = "KITE Research Institute (2021)"
AD = "Krassioukov et al. (2021)"
NIV = "Niv et al. (2013)"

ENEMA = skill_open('''<p>An enema puts fluid into the rectum and lower colon. It may be given to empty the bowel, to soften hard stool, to prepare for a test or surgery, or to deliver a drug. It is <strong>not</strong> the first treatment for constipation. Toileting, fluids, food and laxatives by mouth come first, then a suppository, then a small-volume enema, and only then a large one (Royal College of Nursing, 2026).</p>
<p>Take enemas seriously. At one hospital's emergency department, all the enemas for severe constipation were sodium phosphate. The rate of perforated (torn) bowel was 1.4%, and 3.9% of the clients died within 30 days. The hospital then wrote guidelines, gave fewer enemas, kept each one to 250 mL or less, and stopped using phosphate. There were no perforations in the next period, and deaths fell to 0.7% (Niv et al., 2013). This was one small before-and-after study, but the warning is clear.</p>''',
 "enemas", f'''<p>Putting an instrument beyond the anal verge is a controlled act (CNO, {{y:scope}}). {INITIATE_SHORT}</p>
<p>Many enemas are also medications, so check the order against the medication administration record (MAR) and the label (CNO, {{y:medication}}). Giving an enema through a stoma is a different act. It needs its own order and added training.</p>''',
 ["Ordered enema, checked against the MAR and the expiry date", "For a large volume: container, tubing with a clamp, rectal tip, and a bath or solution thermometer", "Water-based lubricant, gloves, gown if splashing is likely", "Waterproof pad, drape, tissues", "Commode, bedpan or a clear path to the toilet", "Call bell and non-slip footwear"]) + '''
{{fig:enema_small}}
''' + table("Table 10.9 Types of enema", ["Type", "Amount for an adult", "Time", "Know before you give it"], [
  ("Micro-enema (such as sodium citrate)", "About 5 mL", "Works in 5 to 15 minutes", "Small and gentle, so it is often tried first."),
  ("Sodium phosphate, ready to use", "One bottle, as on the label", "Works in 1 to 5 minutes", "<strong>One in 24 hours at most.</strong> See the safety box below."),
  ("Mineral oil", "120 mL", "2 to 15 minutes. Held for 30 to 60 minutes to soften hard stool.", "Often given before stool is removed by hand. Some other oils contain peanut: check the label and the allergies."),
  ("Normal saline (0.9%)", "750 to 1000 mL", "Held for 5 to 10 minutes, as tolerated", "About as salty as blood, so it upsets fluid and electrolytes less than tap water. Frequent ones can still cause fluid overload."),
  ("Tap water", "500 to 1000 mL", "Held for 5 to 10 minutes, as tolerated", "A last resort or for bowel preparation. Repeated ones can upset fluid and electrolytes."),
  ("Soapsuds", "5 mL of mild liquid soap in 1000 mL", "As above", "Irritates the bowel lining. Not recommended, except as ordered for bowel preparation."),
  ("Medicated (retention)", "As ordered", "Held for as long as the label says", "Ask the client to empty the bowel first, so that the drug can touch the lining."),
 ], "Sources: Alberta Health Services (2022); Bokova et al. (2023); Martelli (n.d.); Royal College of Nursing (2026); U.S. Food and Drug Administration (2023). Use the amount that is ordered.") + '''
{{tab:enema_bag}}
''' + box("safety", "Sodium phosphate enemas", '''<p>The phosphate pulls water into the bowel, and some of it is absorbed. If the enema is not passed, or the kidneys cannot clear it, phosphate and sodium rise, calcium falls, and the client can go into shock. One hospital reported 11 older adults who became gravely ill after these enemas. Eight of them had received 250 mL. That was a standard dose there, but it is about twice the 118 mL on the label in <a href="#fig-phosphate_label">{{ref:phosphate_label}}</a>. Five of the 11 died (Ori et al., 2012).</p>
<p>Labels in the United States must carry the following rules (U.S. Food and Drug Administration, 2023). We found no Canadian notice that says otherwise, so read the Canadian label and follow your agency's policy.</p>
<ul>
<li>More than <strong>one enema in 24 hours</strong> can be harmful, even if the first one did not work.</li>
<li>Do not use it, without asking a doctor, in <strong>kidney disease, heart problems or dehydration</strong>.</li>
<li>Do not use it in <strong>children under 2 years</strong>.</li>
<li>If there is <strong>no urge after 5 minutes,</strong> the client should try to empty the bowel.</li>
<li>If <strong>no fluid has come out after 30 minutes, call</strong> the prescriber promptly.</li></ul>
<p>Canadian advice for older adults is also to avoid it when there is dehydration, kidney or heart disease, or an electrolyte problem (Schuster et al., 2015). A client over 55, or one who takes a diuretic, a nonsteroidal anti-inflammatory drug (NSAID), or an angiotensin-converting enzyme (ACE) inhibitor or similar blood pressure drug, may also be at higher risk (U.S. Food and Drug Administration, 2018). Ask for another product.</p>''') + '''
{{fig:phosphate_label}}
{{tab:lax_caution}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 10.12 Giving an enema (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order, the product (see <a href=\"#fig-phosphate_label\">{{ref:phosphate_label}}</a> for the active ingredient on a label), the last enema given and the last bowel movement.", "A second phosphate enema on the next shift is a real and preventable error.", "CNO ({y:medication}); " + STD),
  (True, "<strong>Do the rectal safety screen</strong> (see the <a href=\"#rectal-screen\">Introduction</a>).", "Perforation, bleeding and severe electrolyte changes are rare, but can kill. Pain with fever or vomiting can mean appendicitis.", "Health Canada (2009); Niv et al. (2013); Royal College of Nursing (2026)"),
 (True, "For a phosphate enema, also check age, kidney function, heart disease, hydration, medications, and <strong>when the last one was given</strong>.", "A second phosphate enema within 24 hours adds to the first.", "U.S. Food and Drug Administration (2023); Niv et al. (2013)"),
 (True, "If there is a risk, do not give it. Call the prescriber.", "The prescriber can choose something else.", "U.S. Food and Drug Administration (2023); Royal College of Nursing (2026)"),
  (False, "Assess the abdomen (Section 6.5). Take a baseline pulse if the client is frail or has heart disease. Offer the toilet to empty the bladder.", "You will need something to compare with if the client feels faint.", RCN + "; " + STD),
  (True, "<strong>Large volume: warm the solution to about 40 °C and measure it.</strong> Use a thermometer. Do not use a microwave.", "Hot fluid burns tissue that the client cannot see. Cold fluid causes cramps.", HCA),
 (False, "Give ready-to-use products as the label says, most often at room temperature.", "Each product has its own directions.", HCA),
  (False, "Run the fluid through to clear the air from the tubing, then clamp. For a bottle (<a href=\"#fig-enema_small\">{{ref:enema_small}}</a>), squeeze out the extra air. Lubricate the whole length of the tip.", "Air causes cramps. A dry tip can tear the lining.", RCN),
  (True, "<strong>Position the client on their left side, hips and knees bent.</strong> If the spine is unstable, use a team logroll instead. Drape them, with a pad underneath. Never give an enema to a client who is sitting on the toilet or standing.", "Fluid flows with the curve of the bowel. Inserting a tip while the client sits or stands can damage the lining.", HCA + "; " + RCN),
  (False, "Clean your hands and put on gloves. Lift the upper buttock and look for bleeding, tears and hemorrhoids (<a href=\"#fig-hemorrhoids\">{{ref:hemorrhoids}}</a>). Tell the client that you are about to start, and ask for a slow breath out.", "Seeing the opening prevents injury.", RCN),
  (True, "<strong>Insert the tip gently toward the navel: 7.5 to 10 cm in an adult, and never more than 10 cm.</strong> For a ready-to-use bottle, go only as far as its label says.", "Too shallow and it leaks. Too deep and it can tear the bowel.", HCA),
  (True, "<strong>Never push against resistance.</strong> If the tip will not go in easily, stop, take it out and call the prescriber. If the tip is in but the fluid will not flow, turn it gently or draw it back a little.", "Resistance may be stool, a narrow place, or the bowel wall. Force can tear it.", FDA + "; " + HCA),
  (False, "<strong>Large volume: hold the tip in place, and open the clamp with the bag at hip level. Raise the bag slowly to no more than 30 cm above the hip.</strong> If a high enema is ordered, 46 cm is the limit. Squeeze a bottle slowly and steadily.", "The tip can slip out if you let go. Height is pressure. High pressure causes cramps and can injure the bowel.", GALE + "; agency policy"),
  (True, "<strong>For cramps, clamp and wait.</strong> Lower the bag, and ask for slow breaths. <strong>Stop for good</strong> if there is severe pain, bleeding, a hard abdomen, dizziness, sweating or a slow pulse.", "When the cramps pass, open the clamp again and run the fluid more slowly. The other signs can mean perforation or a vagal response.", FDA + "; " + NIV + "; " + ORN),
  (False, "Clamp, and take the tip out slowly. Hold the buttocks together gently if it helps. <strong>Take off your gloves and clean your hands.</strong>", "Slow withdrawal avoids setting off the urge to push.", RCN + "; " + STD),
  (False, "Ask the client to hold the fluid for as long as the label says, often 5 to 15 minutes. <strong>Do not ask for a long hold with a phosphate enema:</strong> if there is no urge after 5 minutes, help the client to try to empty the bowel.", "Most enemas need a little time to work. Phosphate is absorbed for as long as it stays inside.", ORN + "; " + FDA),
  (True, "<strong>Lower the bed so that the client's feet will rest flat on the floor, and check the brakes. Stay close, or leave the call bell in their hand.</strong> Help them to the toilet.", "A rushed walk causes falls. The bed is still at your working height.", "Hamilton Health Sciences (2018); " + ORN + "; Tzeng (2010)"),
  (True, "<strong>Look at what comes out. If nothing has come out within 30 minutes of a phosphate enema, call the prescriber.</strong>", "Phosphate that stays inside is absorbed.", FDA),
  (False, "Complete your after-care routine (Section 1.1). Chart the product, amount, amount returned, stool, and how the client felt.", "The time of the enema protects the client from a second dose.", "CNO ({y:documentation})"),
 ]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for calling when a phosphate enema has not worked within 30 minutes (step 19), or for trying to empty the bowel after 5 minutes (step 17). The U.S. label rules are cited instead. Health Canada's labelling standard for laxatives (2009) does not give a time.</p>
<p class="small">About these numbers: the 10 cm limit and the temperature are from Alberta Health Services (2023). The 7.5 cm and the bag heights come only from a teaching text (Martelli, n.d.). We found no guideline that sets them and no trial that tested them, so know your agency's numbers.</p>
{{fig:hemorrhoids}}
''' + box("judge", "\"Enemas until clear\"", '''<p>You may meet an old order like this one before a test or surgery. Ask for a limit in the order: which product, how much, and how many at most. Repeated tap water enemas can upset fluid and electrolytes (Alberta Health Services, 2022), and repeated phosphate enemas are never acceptable. If the fluid still is not clear, call the prescriber.</p>''') + box("life", "enemas at every age", '''<ul>
<li><strong>Infants and children:</strong> only with an order for this child. No phosphate under 2 years, and no tap water without expert advice, because it can lower a small child's sodium. A large enema for a child under 3 is saline, in an amount set for that child (Bokova et al., 2023). The tip goes in less far than in an adult. Follow the product label and your pediatric policy for the depth and the amount.</li>
<li><strong>Pregnancy:</strong> check with the prescriber before any enema.</li>
<li><strong>Older adults:</strong> think about kidneys, heart, dehydration, falls and weak sphincters. If the client cannot hold fluid, give it with the bed flat and a bedpan in place.</li>
<li><strong>Spinal cord injury:</strong> phosphate and soapsuds enemas are not part of a routine program (KITE Research Institute, 2021). Watch for autonomic dysreflexia.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> severe or lasting abdominal pain, a hard or swollen abdomen, bleeding, fever, fainting, or a fall in blood pressure. These can appear hours later.</li>
<li><strong>Right away:</strong> a phosphate enema that has not come out in 30 minutes, or new weakness, confusion, muscle spasms or a fast pulse afterward.</li>
<li><strong>The same shift:</strong> poor result, or a client who cannot tolerate it.</li></ul>
''' + sbar("\"This is Imani Charles, RN on 5 West. I am holding the sodium phosphate enema that is ordered for Mrs. Haddad, and I need a different plan.\"",
 "\"She is 81, with stage 4 kidney disease and heart failure. She takes furosemide and ramipril. Her last bowel movement was 5 days ago.\"",
 "\"Her abdomen is soft, with bowel sounds, and she has no vomiting. There is soft stool in her rectum. She is at high risk of phosphate toxicity.\"",
 "\"Could we use a bisacodyl suppository tonight and start polyethylene glycol? I would also like the phosphate enema taken off her order set.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1930 No BM x 5 days. Abdomen soft, BS present x 4, no N/V. Consent given. No blood thinners, CBC normal. Positioned L side. Mineral oil enema 120 mL PR given as ordered, tip inserted without resistance. No bleeding or pain. Held 30 min. 2005 Commode with assist x 1: large amount of hard, then soft, brown stool. Pulse 78 before, 80 after. States relief. ——— I. Charles, RN")

IMPACT = skill_open('''<p>A fecal impaction is a large mass of hard stool that the client cannot pass. It can cause pain, confusion, urinary retention, pressure injury of the bowel wall and even perforation. The commonest trap is <strong>overflow</strong>: liquid stool leaks around the mass and is charted as diarrhea (<a href="#fig-impaction">{{ref:impaction}}</a>).</p>
<p>This section covers the digital rectal examination (DRE), a check with one finger, and the digital removal of feces (DRF), sometimes called manual disimpaction. For most clients DRF is used only after other measures have failed, because it is painful and can injure. For some clients with a spinal cord injury, it is part of everyday care.</p>{{fig:xray}}''',
 "rectal checks and stool removal", f'''<p>Both put a finger beyond the anal verge, which is a controlled act (CNO, {{y:scope}}). {INITIATE_SHORT}</p>
<p>Employers often add limits: which nurses may do this, whether an order is needed every time, and what training you must have. Students do it only with their instructor or preceptor beside them. If you are not competent, the client still needs the care. Find a nurse who is (Royal College of Nursing, 2026).</p>''',
 ["Gloves, nitrile if possible (you may double-glove the hand you use), and a gown", "Plenty of water-based lubricant, or lidocaine 2% gel if ordered", "Waterproof pad, drape, tissues, cleanser", "Bedpan or lined container", "Pulse oximeter or watch, and a blood pressure cuff", "Call bell, and a second staff member"]) + '''
{{fig:impaction}}
{{fig:anal_canal}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 10.13 Checking for and relieving an impaction (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order and policy. Review the stool record. Offer a chaperone and agree on a stop signal.", "Days without formed stool, followed by leaking liquid, suggest impaction.", RCN),
  (True, "<strong>Do the rectal safety screen</strong> (see the <a href=\"#rectal-screen\">Introduction</a>). Do not do a DRE if the client has low platelets or low white cells, or signs of obstruction or perforation. Call.", "Risks here are bleeding, infection and a torn bowel.", "BC Cancer (2018); " + RCN),
  (True, "<strong>Ask about spinal cord injury. If it is at T6 or above,</strong> take a baseline blood pressure, and keep the cuff on. Know the steps for autonomic dysreflexia before you start.", "A finger in the rectum can set off a dangerous rise in blood pressure. You will need to know the client's usual pressure to see it.", AD + "; " + NBD + "; " + RCN),
  (False, "Take a baseline pulse. Offer the toilet to empty the bladder. Position the client on their left side, hips and knees bent, with a pad and a drape. If the spine is unstable, use a team logroll instead.", "A slow pulse later will mean something only if you know the first one.", RCN),
  (False, "Clean your hands and put on gloves. Look at the area for tears, swelling, bleeding, skin damage or leaking stool.", "What you see may be a reason to stop.", RCN),
  (True, "<strong>Use one finger, and plenty of lubricant.</strong> Say what you are about to do.", "Two fingers stretch the sphincter.", RCN + "; " + NBD),
 (True, "Rest the pad of your finger on the anus, and wait for it to tighten and then let go (see <a href=\"#fig-anal_canal\">{{ref:anal_canal}}</a> for the sphincter muscles). Slide in slowly as the client breathes out.", "Working with the reflex avoids pain and tearing.", RCN + "; " + NBD),
  (False, "Feel gently all the way round. Is there stool? Is it hard, soft or a solid mass? Is anything tender or unusual?", "This tells you what to do next.", RCN),
  (False, "<strong>If there is a hard mass, soften it first.</strong> Stop here and get orders, such as a mineral oil enema or a softening suppository, lidocaine gel and pain medication. Allow time for them to work. If you leave, take off your gloves, clean your hands, lower the bed and give the client the call bell. Use new gloves when you return.", "Pulling out hard, dry stool is painful and can tear. Often DRF is no longer needed.", "Schuster et al. (2015); " + NBD),
  (True, "<strong>To remove stool, keep the finger pad against the mass, turn it slowly, and ease out small pieces. Do not hook your finger.</strong>", "A hooked finger scratches the lining and overstretches the sphincter.", NBD + "; " + RCN),
  (True, "<strong>Watch the face, and check the pulse often. Stop at once</strong> for dizziness, sweating, paleness, a slow pulse, chest pain, bleeding or severe pain, for a headache in a client with a spinal cord injury, or <strong>if the client says stop</strong>.", "These are signs of a vagal response, injury or autonomic dysreflexia. \"Stop\" means that consent has ended.", RCN + "; " + NBD + "; " + AD),
  (False, "Rest often. Do not try to clear everything in one session. An enema or suppository may finish the job later.", "Long sessions exhaust the client and swell the tissue.", STD),
  (False, "When the rectum feels empty, wait 5 minutes and check once more. Look at your glove for blood.", "More stool may move down.", RCN),
  (False, "Wash and dry the skin. <strong>Take off your gloves and clean your hands.</strong> Help the client to a comfortable position, lower the bed, and offer the toilet. Recheck the pulse and, if taken, the blood pressure.", "The urge to pass more stool is common.", RCN + "; " + STD),
  (False, "Complete your after-care routine (Section 1.1). Chart what you found and removed. <strong>Fix the cause</strong> with a new bowel plan (Section 10.1).", "Without a plan the impaction comes back.", "CNO ({y:documentation}); " + STD),
 ]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for keeping the finger straight and not hooking it (step 11). An Alberta guideline supports using one gloved, lubricated finger, and a United Kingdom guideline gives the rest.</p>
<p><strong>An empty rectum does not rule out an impaction.</strong> The mass may be higher than your finger can reach (Schuster et al., 2015), as in <a href="#fig-xray">{{ref:xray}}</a>. Report what you found and ask for an assessment. The treatment is then usually by mouth, with large amounts of polyethylene glycol. Bulk laxatives are avoided. None of this is safe if the bowel is obstructed.</p>
''' + box("judge", "Faint or headache: opposite actions", '''<p>Two emergencies can happen during a rectal check, and the first steps are opposite.</p>
<ul>
<li><strong>Vagal response:</strong> pale, sweaty, dizzy, <em>slow pulse and low blood pressure</em>. Take your finger out, <strong>lay the client flat</strong>, check the pulse and blood pressure, call for help, and do not start again.</li>
<li><strong>Autonomic dysreflexia:</strong> spinal cord injury at T6 or above, pounding headache, flushed or sweating above the injury, <em>high blood pressure</em>. Take your finger out, <strong>sit the client up with the legs down</strong>, loosen everything tight, and call for help (Table 10.14).</li></ul>
<p><strong>The pulse can be slow in both</strong> (Royal College of Nursing, 2026). If a client with a spinal cord injury at T6 or above feels unwell, treat it as autonomic dysreflexia first: sit them up, and check the blood pressure at once. If it is low, lay them flat.</p>
<p>On brown or black skin, paleness may look grey, and flushing may not show (Table 6.3). Do not wait for a colour change: check the pulse and blood pressure.</p>''') + '''
{{tab:ad}}
<h2 id="{ID}-sci">Bowel care after a spinal cord injury</h2>
<p>A spinal cord injury or other nervous system disease can leave a person unable to feel or pass stool. This is <strong>neurogenic bowel dysfunction</strong>. The person follows a set routine, often daily or every second day, at the same time, soon after a meal. It may include a suppository, gentle circling with a gloved finger (digital stimulation) and DRF.</p>
<ul>
<li><strong>Do not stop the routine because the client has been admitted.</strong> Missing it can cause impaction, incontinence and autonomic dysreflexia. Guidance for nurses calls it an omission of care (Royal College of Nursing, 2026). If your policy says that nurses on your unit do not do DRF, go to the charge nurse on the same day, find someone who can, and get an order for it.</li>
<li><strong>Ask the client to direct you.</strong> They usually know what works (Alberta Health Services, 2022).</li>
<li><strong>In autonomic dysreflexia, suspect impaction</strong> if the pressure stays high after the bladder has been checked. Do not simply start to remove stool, because that can drive the pressure higher. Canadian guidance is to treat a high pressure first, put lidocaine 2% gel in the rectum, and wait 3 to 5 minutes if possible before checking. Stop if it gets worse (KITE Research Institute, 2021; Krassioukov et al., 2021). This needs orders and an experienced team.</li>
<li>Use only a padded commode seat, and limit sitting time. The client may not feel pressure on the skin.</li></ul>
<p>The sources do not agree about everything. The British guidance allows abdominal massage as part of a plan (Royal College of Nursing, 2026). The Canadian guideline says that massage and bearing down should not be used in neurogenic bowel (KITE Research Institute, 2021). Follow the client's plan and your team.</p>
''' + box("life", "impaction at every age", '''<ul>
<li><strong>Children:</strong> leaking liquid stool in a toilet-trained child is often overflow, not bad behaviour. Nurses do not remove stool by hand from a child without specialist direction. Treatment is usually by mouth.</li>
<li><strong>Older adults:</strong> new confusion, agitation, poor appetite or trouble passing urine may be the only signs. Think of impaction before you think of "just dementia".</li>
<li><strong>Dementia:</strong> if the client resists or is frightened, stop. Try again later with a trusted person, or treat by mouth. Consent comes from the substitute decision-maker, but the client's "no" still counts.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Emergency:</strong> signs of autonomic dysreflexia; fainting; severe abdominal pain; a hard, swollen abdomen; more than a streak of blood.</li>
<li><strong>The same day:</strong> an impaction found, or an empty rectum with a full abdomen and no stool; a lump or anything unusual.</li>
<li><strong>To the team:</strong> why it happened, and the new plan.</li></ul>
''' + sbar("\"This is Jun Takeda, RN on rehab. I need you now. Mr. Wolfe has autonomic dysreflexia. His blood pressure is 182 over 98.\"",
 "\"He has a T4 spinal cord injury. His usual systolic is about 105. It started 3 minutes ago, during his bowel care. I have stopped.\"",
 "\"He has a pounding headache and is sweating above the injury. He is sitting up with his legs down and his binder off. His catheter is draining, with no kinks. There is hard stool in his rectum.\"",
 "\"Please come now and order medication for his blood pressure, and lidocaine gel. I am checking the pressure every 2 minutes.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1420 Last formed stool 7 days ago, small liquid leaks x 2 today. Abdomen soft, full LLQ. Explained DRE, consent given, declined chaperone. HR 76 before. Perianal skin red, intact. DRE: large hard mass, no bleeding. No stool removed. Dr. Anand notified 1430, mineral oil enema ordered and given 1445. 1530 Repeat DRE: stool softer, moderate amount removed in small pieces, HR 74 to 78 throughout. Stopped x 1 at client request, then resumed with consent. Skin cleansed, barrier cream applied. Bowel plan revised. ——— J. Takeda, RN")
