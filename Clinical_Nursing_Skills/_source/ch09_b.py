from lib import steps, box, table, doc, sbar, skill_open

HCA = "Christianson &amp; Morris (2024)"
PID = "Provincial Infectious Diseases Advisory Committee (2025)"
SNP = "Standard nursing practice"
VIC = "Victoria Department of Health (2026)"

PAN = skill_open(
 '<p>A bedpan or urinal lets a client pass urine or stool without leaving the bed (<a href="#fig-pan_types">{{ref:pan_types}}</a>). Use one when the client cannot safely get up, even with help. If the client <em>can</em> get up, a toilet or commode is better: sitting upright is a more natural position, and moving is good for them (Section 9.2).</p>',
 "Order, authority and assignment", '<p>This is not a controlled act and needs no order. RNs and RPNs give this care, and can assign it to an unregulated care provider when the client is stable. Check first for anything that limits movement: spinal precautions, a hip or pelvic injury, traction, bed rest orders, or weight limits on the pan.</p>',
 ["Regular bedpan, fracture pan or urinal, labelled for this client or single-use", "Waterproof pad", "Clean gloves, 3 pairs", "Toilet tissue, washcloths or wipes, and skin barrier product if needed", "Cloth or wipe for the client's hands", "Cover for the pan", "Measuring container if intake and output are recorded", "Gown and eye protection if splashing is likely"]) + '''
{{fig:pan_types}}
<h2 id="{ID}-choose">Which one?</h2>
{{fig:fracture_real}}
<ul>
<li><strong>Regular bedpan:</strong> for a client who can lift the hips or roll.</li>
<li><strong>Fracture (slipper) pan:</strong> flatter at one end (<a href="#fig-fracture_real">{{ref:fracture_real}}</a>). Use it for a client who cannot lift the hips, or after back or hip injury or surgery (Christianson &amp; Morris, 2024).</li>
<li><strong>Urinal:</strong> for urine only. Standing or sitting up makes voiding easier. Female urinals work best sitting on the edge of the bed, or lying with the knees bent.</li>
</ul>
{{tab:bedpan_place}}
<h2 id="{ID}-steps">Steps: bedpan</h2>
''' + steps("Table 9.4 Helping a client to use a bedpan (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check activity limits. Decide whether you need help to turn the client. <strong>With spinal precautions, a logroll needs at least 3 trained people, and one more to place the pan</strong> (Section 3.4).", "A turn that breaks spinal or hip precautions can cause serious injury.", "Provincial Workplace Safety and Health Working Group (2019); " + HCA),
 (True, "Close the curtain, and ask for consent.", "Privacy and consent come before you uncover the client.", "CNO ({y:consent}); Christianson &amp; Morris (2024)"),
 (False, "Raise the bed to your working height. Put on gloves. Place the waterproof pad under the hips. Warm a metal pan with warm water, and dry it.", "Protects your back, the linen and the client's comfort.", HCA),
 (False, "Lower the head of the bed as far as the client can tolerate. Fold the top linen back only as far as you need to.", "Turning and lifting are easier when the bed is flat. The client stays covered.", HCA),
 (False, "<strong>If the client can lift:</strong> have them bend their knees and raise their hips. Support the small of the back with one hand, and slide the pan into place with the other. Never push a pan against the skin.", "Pushing a pan under a client who has not lifted scrapes the skin over the sacrum.", HCA + "; " + SNP),
 (True, "<strong>If the client cannot lift, make the far side safe before you roll them.</strong> Raise the rail on that side, or have a helper stand there.", "The bed is raised. A client who rolls too far can fall out of it.", "WorkSafeNB (n.d.)"),
 (False, "Then roll that client away from you. Hold the pan firmly against the buttocks, and press it down into the mattress as you roll them back onto it.", "The roll does the work, with no dragging. This way also suits spinal precautions, with a logroll and enough helpers (Section 3.4).", HCA),
 (False, "Check the position. The <strong>wide</strong> end of a regular pan, or the <strong>flat</strong> end of a fracture pan, is under the buttocks. Then take off your gloves and clean your hands.", "A pan that is the wrong way round spills, and presses on the sacrum. Used gloves carry bacteria to the bed controls and call bell.", HCA + "; " + PID),
 (False, "Raise the head of the bed if it is allowed, so that the client is close to sitting. Cover them.", "Sitting up makes it easier to empty the bladder and bowel.", SNP),
 (True, "<strong>Lower the bed.</strong> Leave a rail up only if the care plan says so.", "The client may try to get up.", "Hamilton Health Sciences (2018); " + VIC + "; " + HCA),
 (True, "Put the call bell and tissue in the client's hand. Give privacy, but stay close, and come back at once when they call.", "Clients fall when they try to get off a pan alone. Time on a hard pan presses on the sacrum.", "Hamilton Health Sciences (2018); " + VIC + "; " + HCA),
 (False, "When the client has finished, raise the bed to your working height, and lower the head of the bed. Raise the far rail, or have a helper stand on that side.", "Protects your back, and guards the client while they roll off the pan.", "WorkSafeNB (n.d.); " + HCA),
 (False, "Put on clean gloves. Hold the pan level while the client lifts or rolls off. Cover it, and put it down on a pad or chair, not on the overbed table.", "Holding it steady stops spills. The overbed table is used for food.", HCA),
 (False, "Clean and dry the perineal area from front to back, and look at the skin (Section 4.2).", "Wiping toward the urethra carries bowel bacteria to it. Wet skin breaks down.", HCA),
 (False, "Take off your gloves and clean your hands. Help the client to clean their hands. Lower the bed.", "Both of you may carry bacteria from stool or urine.", PID),
 (False, "With clean gloves, look at the contents, measure urine if needed, and empty the pan into a toilet or a macerator (<a href=\"#fig-fibre_pan\">{{ref:fibre_pan}}</a> shows a fibre pan made for a macerator). Do not rinse it in a sink or with a spray.", "Splashing spreads microorganisms.", PID),
 (True, "Clean and disinfect a reusable pan by your agency's method. Use it for one client only until then. Complete the after-care routine (Section 1.1).", "Shared bedpans have spread infection.", "Public Health Agency of Canada [PHAC] (2013)"),
]) + '''
{{fig:fibre_pan}}
{{fig:urinals_real}}
<h2 id="{ID}-urinal">Steps: urinal</h2>
''' + steps("Table 9.5 Helping a client to use a urinal (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask the client how they usually do this, and what help they need.", "The client knows what works for them.", "Public Services Health and Safety Association (2008); Hamilton Health Sciences (2018); " + VIC + "; " + HCA),
 (True, "<strong>Check that it is safe for them to sit or stand. Stay beside a client who needs help to stand.</strong>", "Standing up quickly can make a client dizzy. Check blood pressure and readiness first if you are unsure (Section 3.5).", "Public Services Health and Safety Association (2008); Hamilton Health Sciences (2018); " + VIC + "; " + HCA),
 (False, "Help the client to stand, sit on the edge of the bed, or sit up in bed.", "Gravity helps the bladder to empty.", HCA),
 (False, "If the client cannot hold it, put on gloves. <strong>Penis:</strong> place it fully inside the neck of the urinal, and keep the bottom of the urinal low. <strong>Vulva:</strong> hold the cupped edge firmly against the body, just below the urethra (<a href=\"#fig-urinals_real\">{{ref:urinals_real}}</a> shows both shapes).", "A good seal and a low angle prevent spills.", HCA),
 (False, "Give privacy, with the call bell in reach. Put on clean gloves before you take the urinal. Take it away as soon as the client has finished. Never leave it in place between the legs, or on the overbed table.", "The hard rim can cause a pressure injury, and urine can burn the skin.", SNP),
 (False, "Close the lid. Offer tissue, and help the client to clean their hands.", "Cleans the skin and hands.", PID),
 (False, "Measure and look at the urine, empty it in the toilet, and clean the urinal. Take off your gloves and clean your hands. Then put the urinal back within reach, and complete the after-care routine (Section 1.1).", "A urinal within reach helps to prevent falls.", HCA + "; agency policy"),
]) + box("safety", "Do not leave a client on a bedpan", '''<p>A bedpan is hard, and it puts the body's weight on a small area of skin. A client with poor feeling or confusion may not call you. Do not start another task while someone is on a pan. If nothing has happened after about 10 to 15 minutes, take the pan out and try again later. That time is practical advice, not a research finding. Your agency may set its own.</p>''') + box("life", "Bedpans and urinals at different ages", '''<ul>
<li><strong>Children:</strong> use a small pan or potty, and the words the family uses. A child who is toilet trained may go back to accidents in hospital. Do not scold.</li>
<li><strong>Adults after hip or back surgery:</strong> use a fracture pan, and keep to the movement limits for the operation.</li>
<li><strong>Older adults:</strong> thin skin tears easily. Roll, do not drag. Put a folded towel on the rim for a very thin client, and look at the sacrum each time.</li>
<li><strong>Larger clients:</strong> use a pan rated for the client's weight, and get help to turn.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report no urine for 6 to 8 hours (Saskatchewan Health Authority [SHA], 2025), pain or burning, blood, black or bloody stool, new loose stools, new incontinence, or skin damage. Report an adult's output of less than 0.5 mL/kg/h to the prescriber (London Health Sciences Centre [LHSC], 2023), or use the limit in the order. At 70 kg this is 35 mL an hour, the single number that one expert panel gives for all adults (Chrouser et al., 2024).</p>
''' + sbar("\"This is Colette Surette, RPN on 4 South, about Estelle Rocheleau, date of birth January 30, 1951. She has passed dark red urine in the bedpan.\"",
 "\"She had a knee replacement yesterday and takes an anticoagulant. Her urine was clear yellow this morning.\"",
 "\"It was 180 mL, dark red, with 2 small clots. She has no pain. Pulse 96, blood pressure 118 over 70. She may be bleeding in the urinary tract.\"",
 "\"Can you see her now? I have kept the urine. Should I hold the 1800 dose of her anticoagulant until you have assessed her?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-08-20 1040. Assisted onto fracture pan with 4 staff, logrolled, spinal precautions kept. Voided 310 mL clear yellow urine. No stool. Perineal care given. Skin over sacrum intact, no change in colour or temperature. Hands cleaned. ——— A. Fairweather, PN student")

TOILET = skill_open(
 '<p>Helping a client to the toilet or a commode keeps them moving, and helps the bladder and bowel to empty. Done on time, it also prevents <strong>incontinence</strong>, which is the loss of urine or stool that the person cannot control (see <a href="#fig-sphincter">{{ref:sphincter}}</a> for the bladder and its muscles). Incontinence is common in older age, but it is not a normal part of aging. It is a sign that has a cause, and often the cause can be treated.</p>{{fig:sphincter}}',
 "Order, authority and assignment", '''<p>Toileting is not a controlled act and needs no order. RNs and RPNs assess continence and make the plan. Unregulated care providers can carry out the plan. In Ontario long-term care homes, the law says that each resident who is incontinent must be assessed for the cause, type and pattern of the incontinence, and for whether function can be restored. Each must have their own plan. Pads and briefs <strong>must not be used instead of helping a person to the toilet</strong> (O. Reg. 246/22, s. 56).</p>''',
 ["Commode (<a href=\"#fig-commode\">{{ref:commode}}</a>), or a raised toilet seat (<a href=\"#fig-raised_seat\">{{ref:raised_seat}}</a>) and grab bars", "Transfer belt, walker or lift, as the care plan says", "Shoes or non-slip footwear", "Clean gloves, tissue, and supplies for perineal care", "Clean, dry pad or brief if the client uses one", "Bladder diary", "Collection container if output is measured"]) + '''
{{fig:commode}}
{{fig:raised_seat}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 9.6 Helping a client to the toilet or a commode (★ critical step)", [
 (False, "Answer the call bell right away.", "Clients who cannot wait try to get up alone.", SNP),
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check the care plan for how the client transfers. Look at blood pressure, dizziness, strength and confusion today. If you are not sure that the client can stand, assess first (Section 3.5).", "A client who walked yesterday may not be able to walk today.", "Public Services Health and Safety Association (2008); " + VIC),
 (True, "Place the commode beside the bed on the client's stronger side. <strong>Lock every wheel.</strong> Check that the pail and seat are in place, and that the commode is rated for the client's weight.", "A commode that rolls or tips can drop the client on the floor.", "Canadian Red Cross (2011); " + VIC),
 (False, "Put shoes or non-slip footwear on the client. Clear and dry the floor, turn on a light, and move tubes out of the way.", "Toileting falls often happen at night, when the room is dark.", VIC + "; Zou et al. (2023)"),
 (False, "Transfer the client (Sections 3.6 to 3.8). Have them feel the seat against the back of both legs before they sit. Help with clothing.", "Managing clothes while standing makes people lose their balance.", SNP),
 (False, "Help the client to sit with both feet flat on the floor or on a stool, leaning forward a little. Cover their lap.", "This position relaxes the pelvic floor and protects privacy.", SNP),
 (True, "Decide whether you can step away. <strong>Stay with a client who is confused, weak, dizzy or at high risk of falling.</strong>", "Transfers, clothing and hard surfaces make the bathroom a high-risk place.", VIC),
 (False, "If you stay, explain why, and look away.", "Safety comes before full privacy, but you can keep both in mind.", VIC),
 (False, "If it is safe to step away, wait outside the door, with the call cord in the client's hand.", "You are close enough to hear a call or a fall.", VIC),
 (False, "Do not rush. If voiding is slow to start, try running water or a hand in warm water. When the client has finished, ask them to lean forward and try once more.", "Trying a second time can empty the bladder more fully.", SNP),
 (False, "With gloves on, help with wiping from front to back. Look at the urine, stool and skin. Put on a dry pad only if the client needs one. Then take off your gloves and clean your hands.", "Finds skin damage and changes in urine early. Used gloves carry bacteria to the client's clothes and the bed.", HCA + "; " + PID),
 (False, "Have the client sit for a moment before they stand. Transfer them back, and lower the bed. Help them to clean their hands.", "Blood pressure can drop after emptying the bladder or bowel.", SNP),
 (False, "With clean gloves on, empty and clean the commode. Label it for this client. Disinfect it before any other client uses it. A client with <em>C. difficile</em> needs their own commode.", "Commodes carry bowel bacteria from person to person.", "PHAC (2013); " + PID),
 (False, "Write the time and result in the bladder diary, and tell the client when you will check again. Complete the after-care routine (Section 1.1).", "A regular offer helps the client to wait without fear.", SNP),
]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for staying with a client on the toilet who is at high risk of falling (step 8). Guidance from the state of Victoria, Australia, is cited instead.</p>
<h2 id="{ID}-types">Find the cause before you reach for a pad</h2>
''' + table("Table 9.7 Types of urinary incontinence and where to start", ["Type", "What the client tells you", "Where to start"], [
 ["Stress", "Leaks with a cough, sneeze, laugh or lift", "Pelvic floor muscle exercises; treat a chronic cough and constipation"],
 ["Urge", "A sudden, strong need to go, and cannot wait", "Bladder training, less caffeine, quick access to a toilet"],
 ["Mixed", "Both of the above", "Start with the one that bothers the client most"],
 ["Overflow", "Constant dribbling, a weak stream, a feeling of never being empty", "<strong>Scan the bladder.</strong> This can be retention, not a leaky bladder. Look for constipation and drugs"],
 ["Functional", "The bladder works, but the client cannot get there, or cannot manage the zipper", "Remove the barrier: prompts, commode, lighting, simple clothes, glasses"],
], "Adapted from Open Resources for Nursing (2024). More than one type is common in older adults.") + '''
<p>When incontinence is <strong>new</strong>, look for a cause that can be reversed: urinary tract infection <em>with symptoms</em>, constipation, retention, high blood glucose, delirium, less movement, or a new drug such as a diuretic, a sedative or an opioid.</p>
<h2 id="{ID}-plan">Build a continence plan</h2>
<ol>
<li><strong>Keep a bladder diary</strong> for a few days: times, amounts, leaks, urges, what the client drank, and what they were doing.</li>
<li><strong>Match the offer to the pattern.</strong> If the client is wet at 0930 every day, offer the toilet at 0900.</li>
<li><strong>Prompted voiding</strong> suits clients who can take part but do not ask. Go to the client, ask if they are wet or dry, offer the toilet, help them, and praise success. In a review of small, short trials, it led to more requests for the toilet and fewer wet episodes. The evidence is limited (Eustice et al., 2000).</li>
<li><strong>Do not cut fluids in general.</strong> Spread them over the day, and take less in the hours before bed if the client agrees. Less caffeine may help (Open Resources for Nursing, 2024).</li>
<li><strong>Prevent constipation.</strong> A full rectum presses on the bladder (Chapter 10).</li>
<li><strong>Give a diuretic early in the day</strong> when the order allows.</li>
<li><strong>Protect the skin.</strong> Change wet products promptly, clean gently, and apply a skin protectant (Forest-Lalande et al., 2025; Section 4.2).</li>
<li><strong>Refer.</strong> A nurse continence advisor, a nurse specialized in wound, ostomy and continence (NSWOC), or a pelvic floor physiotherapist can help.</li>
</ol>
{{fig:pelvic_floor}}
''' + box("teach", "Pelvic floor muscle exercises", '''<p>The muscles form a sling around the urethra, vagina and anus (<a href="#fig-pelvic_floor">{{ref:pelvic_floor}}</a>). For side views, see <a href="#fig-female_side">{{ref:female_side}}</a> and <a href="#fig-male_side">{{ref:male_side}}</a>. Tell the client: "Squeeze as if you are trying not to pass gas. You should feel a lift inside. Keep breathing, and keep your stomach, legs and buttocks loose. Hold for 3 seconds, then rest for 3 seconds. Work up to 10 to 15 squeezes, 3 times a day. It may take several weeks to notice a change" (Open Resources for Nursing, 2024). <strong>Do not</strong> practise by stopping the flow of urine, except once to find the muscle. Do not do these exercises with a catheter in place.</p>''') + box("life", "Toileting at different ages", '''<ul>
<li><strong>Young children:</strong> most are learning to use the toilet, so accidents are expected. Bring the child's own potty seat if there is one.</li>
<li><strong>School-age children:</strong> wetting that returns can be a sign of infection, constipation, diabetes or stress.</li>
<li><strong>Pregnancy and after birth:</strong> frequency is usual in pregnancy. After birth, check that the first void happens, because swelling and an epidural can cause retention.</li>
<li><strong>Older adults:</strong> in one study of older adults who were in hospital after a fall, 14% of the falls were related to toileting, and almost two thirds of these happened between midnight and 0600 (Zou et al., 2023). Offer the toilet at bedtime and during the night.</li>
<li><strong>Dementia:</strong> restlessness, pulling at clothes or pacing may mean "I need the toilet". Use a picture on the door, and leave the door open with the light on.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report new incontinence, retention, pain, blood in urine or stool, dizziness or a near fall, and skin damage. New incontinence <strong>with</strong> back pain, leg weakness, or numbness between the legs may be pressure on the spinal cord or its nerves. This is an emergency: call at once.</p>
''' + sbar("\"This is Tyrell Hibbert, RPN at the long-term care home, about Joan Trembath, date of birth May 12, 1939. She has been incontinent 5 times since yesterday. This is new for her.\"",
 "\"She has dementia, and usually uses the toilet when we prompt her. Oxybutynin was started 4 days ago. Her last bowel movement was 5 days ago.\"",
 "\"She is dribbling small amounts. Her bladder scan after voiding is 480 mL. She is restless and holds her lower abdomen. No fever. I think this is overflow from retention, made worse by constipation and the new drug.\"",
 "\"I would like you to review the oxybutynin today, and order a bowel treatment and a plan for her bladder. Do you want her catheterized once now?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-08-25 0905. Prompted to use toilet. Walked 5 m with walker and 1 person, steady. Voided 260 mL clear yellow urine, brief dry. No dizziness on standing. Perineal skin intact. Diary updated. Next offer 1100. ——— B. Castellanos, PN student")

SCAN = skill_open(
 '<p>A bladder scanner is a small ultrasound machine that estimates how much urine is in the bladder. It is quick and painless, and nothing goes into the body. Use it when a client has not voided, has symptoms of <strong>urinary retention</strong> (urine that stays in the bladder), or may not be emptying fully. A scan right after voiding measures the <strong>post-void residual</strong> (PVR): the urine that is left behind. A scan often shows that a catheter is not needed.</p>',
 "The law changed in 2026", '''<p>Applying soundwaves for diagnostic ultrasound is a controlled act in Ontario. Since <strong>January 1, 2026</strong>, RNs and RPNs may do it <strong>without an order</strong>, when they have a therapeutic nurse-client relationship with the person and the scan is part of a routine nursing assessment that helps to develop or carry out the plan of care (O. Reg. 107/96, s. 7.14). The exemption is for nurses. Do not assign a bladder scan to an unregulated care provider unless your employer has confirmed the authority for it. You still need the competence to scan, to read the result and to act on it. What you do next, such as catheterizing, may need its own order.</p>''',
 ["Bladder scanner, charged", "Ultrasound gel", "Tissue or a cloth", "Clean gloves", "Disinfectant wipes that the maker approves for the probe", "The order or directive, with the volumes for action"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 9.8 Scanning the bladder (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check the abdomen for wounds, staples or dressings. Ask about pregnancy, fluid in the abdomen (ascites), and past pelvic surgery.", "Broken skin should not be scanned. Other fluid, such as ascites, can be read as urine.", "Royal Hospital for Women (2024)"),
 (False, "For a post-void residual, ask the client to void first. Measure it. Scan <strong>right after</strong>, and note both times.", "The kidneys keep making urine. A late scan gives a residual that is too high.", "Open Resources for Nursing (2024); " + SNP),
 (False, "Help the client to lie on their back with the head slightly raised. Uncover only the lower abdomen.", "The reading is most accurate when the client lies still on their back.", "Agency for Healthcare Research and Quality [AHRQ] (2020)"),
 (False, "Clean your hands and put on gloves. Clean the probe. Turn on the scanner, and choose the client type on the screen. On many scanners you choose <strong>male for a client who has had a hysterectomy</strong>, because the machine is asking whether there is a uterus.", "The machine adjusts for the uterus. Explain the setting to the client. It says nothing about who they are.", "AHRQ (2020); Open Resources for Nursing (2024)"),
 (False, "Put a generous amount of gel on the probe, without air bubbles. Warn the client that it is cool.", "Ultrasound does not travel through air.", "AHRQ (2020)"),
 (False, "Place the probe in the midline, about <strong>3 cm above the pubic bone</strong>, angled slightly down toward the bladder. Point the head of the picture on the probe toward the client's head.", "The bladder sits just behind and above the pubic bone.", "AHRQ (2020); Royal Hospital for Women (2024)"),
 (False, "Press the scan button, and hold the probe still until the scan ends. Look at the aiming screen. If the dark area is not in the centre, tilt the probe a little and scan again.", "Movement or a poor angle gives a false low reading.", "AHRQ (2020)"),
 (False, "Take <strong>2 or 3 readings</strong>, and use the largest. If a \"greater than\" sign (&gt; or ≥) shows beside the number, aim again (<a href=\"#fig-scan_screen\">{{ref:scan_screen}}</a>).", "The sign means that part of the bladder was outside the picture, and the true volume is larger.", "AHRQ (2020); Royal Hospital for Women (2024)"),
 (False, "Wipe the gel off the client, and cover them. Tell them the result.", "Comfort, and respect for the client's right to know.", SNP),
 (True, "Ask about fullness, pain or leaking, and look at the whole picture. Does the number fit the client? Then act on the order or directive.", "The scanner is an aid. Treat the client, not the number.", "Royal Hospital for Women (2024); Chrouser et al. (2024)"),
 (True, "Clean and disinfect the probe and cable by the maker's directions. Complete the after-care routine (Section 1.1), and document the volume.", "The scanner goes from client to client, and can carry microorganisms.", "Patel et al. (2023)"),
]) + '''<p class="small">Source note: No Ontario or Canadian source was found in December 2026 for the checks before a bladder scan (step 2). A guideline from a hospital in New South Wales, Australia, is cited instead.</p>
{{tab:scan_probe}}
{{fig:scan_screen}}
<h2 id="{ID}-volumes">What does the number mean?</h2>
<p>There is no single volume that is right for everyone, and published numbers differ. Use the volumes in the client's order. Table 9.10 shows three examples.</p>
''' + table("Table 9.10 Bladder volumes used in three published plans for adults", ["Source", "When to scan", "When to catheterize"], [
 ["Expert panel for hospital inpatients (Chrouser et al., 2024)", "Any symptoms of retention, or from 3 hours after the last void if there are none", "<strong>300 mL</strong> or more with symptoms; <strong>500 mL</strong> or more without symptoms. Intermittent, not indwelling, first"],
 ["Directive for medical units in Toronto, after a catheter is removed (Choosing Wisely Canada, 2019)", "4 hours after removal if the client cannot void, or after a void if there is discomfort, urgency or incontinence", "<strong>More than 400 mL</strong>, along with care for constipation and help to move"],
 ["Infection prevention experts: acute retention (Patel et al., 2023)", "New retention suspected", "<strong>More than 300 mL</strong> with symptoms; <strong>more than 500 mL</strong> without symptoms"],
]) + '''
{{tab:scan_decide}}
<p><strong>Do not wait for a number if the client is in pain and cannot pass urine.</strong> Acute retention is painful and urgent: call now. It is also wrong to ignore a large volume because the client feels fine. A stretched bladder (<a href="#fig-retention_ct">{{ref:retention_ct}}</a>) can lose its feeling, and can be damaged (Choosing Wisely Canada, 2019).</p>
<p><strong>A low number can matter too.</strong> If the client has not voided, and the scan shows very little urine, the problem may be that the kidneys are making too little. Check fluid intake and vital signs, and call the prescriber if output is less than 0.5 mL/kg/h, or 35 mL an hour at 70 kg (Chrouser et al., 2024; LHSC, 2023).</p>
{{fig:retention_ct}}
''' + box("safety", "When the scanner can be wrong", '''<ul>
<li><strong>Too high:</strong> fluid in the abdomen, a large cyst, or a pregnant or recently pregnant uterus.</li>
<li><strong>Too low or no reading:</strong> probe not centred, too little gel, moving during the scan, scar tissue, staples, or a thick layer of abdominal tissue. Lift the tissue up out of the way, and press a little more firmly.</li>
<li><strong>Catheter in place:</strong> a scan can be misleading, because air bubbles may enter with the catheter (AHRQ, 2020). A scan that shows urine when a catheter is not draining is still a reason to look for a blockage.</li>
</ul>
<p>If the number does not fit what you see, scan again, ask a colleague to scan, and examine the client.</p>''') + box("life", "Scanning at different ages", '''<ul>
<li><strong>Children:</strong> use a scanner and setting made for children. Adult volumes do not apply. A rough guide to bladder capacity is age in years × 30 mL, plus 30 mL (Bauer et al., 2015). By this guide, a child of 6 years holds about 210 mL.</li>
<li><strong>Pregnancy and after birth:</strong> many scanners are not accurate for this group. Follow your obstetric policy.</li>
<li><strong>Older adults:</strong> retention may show only as restlessness, confusion or dribbling. Scan before you assume that it is dementia or incontinence.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a volume at or above the limit in the order, any retention with pain, a residual that is rising over several scans, and a client who has not voided and has little urine in the bladder.</p>
''' + sbar("\"This is Sofia Lund, RN on 5 West, about Kwame Sibanda, date of birth August 3, 1962. He cannot pass urine, and he is in pain.\"",
 "\"He had a hernia repair under spinal anesthetic this morning. He last voided at 0700. It is now 1430.\"",
 "\"He has pressure over his bladder, 7 out of 10. The bladder scan shows 620 mL on 2 readings. He has tried standing, with no urine. This is acute retention.\"",
 "\"May I have an order for intermittent catheterization now, and for scans after each void tonight?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-08-27 1115. Voided 220 mL clear yellow urine at 1108. Bladder scan at 1111, lying on back: 85 mL, 78 mL (2 readings). No \"greater than\" sign. Abdomen soft, not tender. No urge or discomfort. Plan: scan after next void, as per directive. ——— M. Ouellette, PN student")
