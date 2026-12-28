from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE, INITIATE_SHORT

INS = "SHA (2025)"
CIC = "NSWOCC et al. (2020)"
AID = "NSWOCC (2024a)"
PAT = "Patel et al. (2023)"
GENG = "Geng et al. (2024)"
SNP = "Standard nursing practice"

ICATH = skill_open(
 '<p>In <strong>intermittent catheterization</strong> (also called straight or in-and-out catheterization), a catheter goes into the bladder, drains the urine, and comes out again right away. Nothing stays behind for bacteria to live on. Canadian urologists prefer it to an indwelling catheter when a client needs help to empty the bladder over the long term (Campeau et al., 2020), and a hospital expert panel prefers it for most new urinary retention (Chrouser et al., 2024).</p>',
 "Controlled act: an order, or authority to initiate", f'''<p>Putting a catheter beyond the opening of the urethra is a controlled act. RNs and RPNs may do it with an order or a directive. {INITIATE} For the urethra, the regulation allows a nurse to initiate the procedure <strong>to assist</strong> a person with their health management activities, such as emptying a bladder that will not empty. Unlike the wording for an artificial opening or the anus, it does not mention <strong>assessing</strong> (O. Reg. 275/94, ss. 15, 15.1). So get an order before you catheterize only to measure a residual or to collect a specimen. For a residual, scan instead (Section 9.3).</p>''',
 ["Intermittent catheter <strong>without a balloon</strong> (<a href=\"#fig-straight_cath\">{{ref:straight_cath}}</a>; tip A in <a href=\"#fig-cath_types\">{{ref:cath_types}}</a>). Usual adult sizes are 10 to 14 French (Fr) for a female urethra and 14 to 18 Fr for a male urethra. Use the smallest that will drain well, and have a spare", "Sterile catheter tray: drapes, gloves, swabs, container for urine", "Sterile antiseptic for the meatus, with no alcohol in it", "Sterile, single-use, water-soluble lubricant for an uncoated catheter. A <strong>hydrophilic</strong> catheter has a coating that turns slippery when it is wet, and a <strong>pre-lubricated</strong> one comes with gel on it: neither needs more", "2% lidocaine jelly, if ordered", "Waterproof pad, bath blanket and a good light", "Supplies for perineal care, and clean gloves", "Sterile specimen container if a specimen is ordered (Chapter 11)", "A second person to help with position and light, if you can"]) + '''
{{fig:straight_cath}}
{{fig:cath_types}}
<h2 id="{ID}-before">Before you start</h2>
<ul>
<li><strong>Scan.</strong> Is there enough urine to need a catheter?</li>
<li><strong>Check the length.</strong> Intermittent catheters made for a female urethra are short, and will not reach the bladder through a male urethra (Nurses Specialized in Wound, Ostomy and Continence Canada [NSWOCC], 2024b).</li>
<li><strong>Ask about allergies:</strong> latex, lidocaine, iodine, chlorhexidine and adhesive. People with spina bifida have a high risk of latex allergy, so use latex-free supplies for them (Meneses et al., 2020). Chlorhexidine can cause a severe allergic reaction, and it is in some lubricating gels as well as in skin cleansers (Geng et al., 2024).</li>
<li><strong>Stop and call the prescriber first</strong> if there is blood at the opening of the urethra, a pelvic injury, recent surgery on the urethra, prostate or bladder, a known stricture, an infected prostate or an artificial sphincter (Mackenzie Health, 2023; Saskatchewan Health Authority [SHA], 2025).</li>
<li><strong>An anticoagulant or a bleeding disorder</strong> is a reason for extra care, not an automatic stop. Check that the prescriber knows. Use plenty of lubricant, make one gentle attempt, and watch for bleeding. If you are working under a directive, check whether it covers these clients. The directive of one Ontario hospital tells the nurse to speak to the physician first (Mackenzie Health, 2023).</li>
<li><strong>Spinal cord injury at T6 or above?</strong> Ask about autonomic dysreflexia, and check blood pressure first (Section 9.7).</li>
</ul>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 9.12 Intermittent catheterization with aseptic technique (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check the order, the allergies, the last scan, and the reasons to stop and call first (listed above).", "Allergies to latex or chlorhexidine can be severe. A catheter can make an injured urethra worse.", "SHA (2025); Geng et al. (2024)"),
 (True, "Explain, offer choices, agree on a stop signal, and ask for consent.", "Consent and control matter most in intimate procedures.", "CNO ({y:consent}); Schachter et al. (2009)"),
 (False, "Position the client. <strong>Female:</strong> on the back, knees bent and apart. <strong>Male:</strong> on the back, legs straight and slightly apart. Use a side-lying position if this hurts. Drape, and set up the light.", "You need to see the urethral opening. Hip pain or contractures may rule out the usual position.", INS),
 (False, "With clean gloves, wash the perineal area with soap and water, and dry it. Find the urethral opening now. Remove the gloves, and clean your hands.", "Washing removes soil, so that the antiseptic can work. Looking first saves time in the sterile part.", INS),
 (False, "Open the tray and add the sterile supplies. If the catheter is hydrophilic, activate the coating first, as the package directs. You may have to break a packet of water inside the sealed package.", "Everything is ready before you touch the client. The outside of a package is not sterile, so handle it before you put on sterile gloves.", PAT + "; " + INS + "; NSWOCC (2024b), for the coating"),
 (True, "Put on <strong>sterile gloves</strong>. Place the sterile drape.", "Sterile equipment and gloves keep hospital bacteria out of the bladder.", PAT + "; " + INS),
 (False, "<strong>Uncoated catheter:</strong> lubricate it well. <strong>Hydrophilic or pre-lubricated catheter:</strong> add no gel. Put the open end in the container.", "The coating or the gel on the catheter is enough. The catheter stays sterile until you use it.", PAT + "; " + INS + "; NSWOCC (2024b), for coated catheters"),
 (False, "Uncover the opening with your non-dominant hand: separate the labia, or hold the penis just below the head and gently draw back the foreskin if it moves easily. <strong>Keep this hand in place. It is no longer sterile.</strong> With your other hand, hold each swab by its stick or with forceps, to keep the sterile glove off the skin.", "Letting go lets skin touch the area that you have cleaned. The hand that cleans also holds the catheter.", INS + "; " + SNP),
 (True, "Clean with the antiseptic, using a new swab each time. <strong>Female:</strong> from front to back, the far side, the near side, then down the middle over the opening. <strong>Male:</strong> in a circle from the opening outward, 3 times.", "Moves bacteria away from the opening.", PAT + "; " + INS),
 (True, "Let it dry.", "The antiseptic works while it dries.", PAT + "; " + INS),
 (False, "If lidocaine jelly is ordered, put the ordered amount into the urethra slowly. Wait for the time on the label, usually 3 to 5 minutes. Do not use it if the urethra is bleeding.", "The jelly needs time to numb the urethra. Damaged tissue absorbs too much of it.", GENG + "; " + CIC),
 (False, "With your sterile hand, ask the client to take a slow breath out, and gently advance the catheter until urine flows. Then advance it a little more: 2.5 to 5 cm for a female urethra, and about 7.5 cm for a male urethra. For a male urethra, hold the penis straight up first (Section 9.6). Female urethra and no urine? See Table 9.14, steps 17 to 20. Male urethra, nearly all the way in, and no urine? See Table 9.15, steps 20 and 21.", "The extra length brings the holes fully into the bladder.", INS),
 (True, "<strong>Never force it.</strong> If it will not pass, stop, ask for a slow breath or a gentle bear-down, and try light pressure once more. If there is still resistance, or any bleeding, take it out and call.", "Force can tear the urethra and make a false passage.", INS + "; Mackenzie Health (2023)"),
 (False, "Let the urine drain by gravity, without clamping it. If a specimen is ordered, collect it now in the sterile container (Chapter 11). When the flow stops, pull the catheter back <strong>slowly</strong>, and stop each time that urine flows again.", "Urine lies in the lowest part of the bladder. Slow withdrawal empties it.", INS + "; Wu et al. (2022)"),
 (True, "Clean off the antiseptic and lubricant. <strong>Slide the foreskin forward over the tip.</strong> Make the client dry and comfortable.", "Antiseptic irritates the skin. A foreskin left back can swell and cut off its blood supply.", INS + "; " + CIC),
 (False, "Measure and look at the urine. If there was <strong>more than 500 mL</strong>, plan a shorter time to the next scan or catheterization. Complete the after-care routine (Section 1.1).", "Repeated overfilling damages the bladder. Adult volumes should be kept below 500 mL.", CIC + "; European Association of Urology Nurses [EAUN] (2024)"),
]) + '''
<h2 id="{ID}-drain">A very full bladder: should I clamp?</h2>
<p>You may still be told to stop at 500 to 1,000 mL, and to drain the rest later. The fear is that fast emptying will cause bleeding or a drop in blood pressure. A review of the trials found no difference in blood in the urine between fast and gradual emptying (risk ratio 0.91, 95% confidence interval 0.62 to 1.35), and no collapse. The authors conclude that gradual emptying is not needed (Wu et al., 2022). The trials were small, so do this:</p>
<ul>
<li>Drain the bladder fully, unless there is an order to stop.</li>
<li>Watch the client: pain, colour, dizziness, blood pressure and blood in the urine.</li>
<li>Record the volume. After a large or long-standing retention, keep measuring the urine. Some clients then make very large amounts, and lose fluid and salt.</li>
</ul>
''' + box("rn", "After a long blockage: postobstructive diuresis", '''<p>When a blocked bladder is drained, the kidneys clear the water and salt that they held back. For most clients this settles in about 24 hours. For some, the urine keeps pouring out, and the client can go into shock or have dangerous changes in potassium and sodium. This is <strong>pathologic postobstructive diuresis</strong>. Canadian authors give these limits (Halbgewachs &amp; Domes, 2015):</p>
<ul>
<li><strong>Who is at risk:</strong> long-standing retention, raised creatinine, heart failure, signs of fluid overload, dizziness or drowsiness.</li>
<li><strong>The sign of postobstructive diuresis:</strong> more than 200 mL an hour for 2 hours in a row, or more than 3 L in 24 hours.</li>
<li><strong>If the client is at risk:</strong> record urine output every 2 hours and vital signs every 6 to 8 hours, and expect orders for electrolytes, urea and creatinine every 12 to 24 hours.</li>
<li><strong>If the sign appears:</strong> call the prescriber, weigh the client daily, and ask how often to check blood work and vital signs. Let a client who is alert drink to thirst. Do not match every millilitre with intravenous fluid unless it is ordered: too much fluid keeps the diuresis going.</li>
</ul>
<p>This client is no longer predictable. An RN takes the lead, and an RPN who finds the sign reports it and consults at once.</p>''') + '''
<h2 id="{ID}-clean">Sterile in hospital, clean at home?</h2>
<p>Nurses in hospitals and long-term care homes use <strong>aseptic</strong> technique with a new sterile catheter each time. At home, clients and families usually use <strong>clean</strong> technique: washed hands, a clean genital area, and no sterile gloves (<a href="#fig-self_female">{{ref:self_female}}</a>). A Cochrane review of 23 trials could not say whether sterile or clean technique, single-use or reused catheters, or coated or uncoated ones lead to fewer infections (Prieto et al., 2021). Canadian urologists suggest single-use catheters where possible (Campeau et al., 2020). Follow the plan made for the client, and do not criticize a method that has worked for them for years.</p>
{{fig:self_female}}
{{fig:self_male}}
''' + box("teach", "Teaching clean self-catheterization", '''<ul>
<li>Wash your hands and the genital area with soap and water first.</li>
<li>Sit, stand or lie, whichever is easiest (<a href="#fig-self_male">{{ref:self_male}}</a> shows a seated position). A mirror may help at first. With practice, many people find the opening by touch.</li>
<li>Catheterize when the bladder feels full. If you cannot feel that, do it by the clock, starting on waking and ending at bedtime. Most people who cannot void at all do this 4 to 6 times a day. If more than 500 mL comes out, go more often (NSWOCC et al., 2020).</li>
<li>Know your type of catheter. Put gel on an uncoated one. Wet a hydrophilic one as the package directs, and add no gel. Use a pre-lubricated one as it is (NSWOCC, 2024b).</li>
<li>Do not skip times, and do not cut fluids to avoid them.</li>
<li>Call for fever, chills, pain in the side, blood that does not clear, or a catheter that will not go in.</li>
</ul>''') + box("life", "Catheterization at different ages", '''<ul>
<li><strong>Infants and young children:</strong> two trained people are needed. Use a child's size, and look up the length to insert in your pediatric guide before you start (SHA, 2025). Offer comfort: sucrose for an infant as ordered, a parent at the head, distraction, and honest words. Do not draw back a foreskin that has not separated.</li>
<li><strong>Teenagers:</strong> ask who they want in the room. Give time for questions in private.</li>
<li><strong>Pregnancy and birth:</strong> the urethra is stretched and may be swollen. Catheterize between contractions.</li>
<li><strong>Older adults:</strong> tissue is dry and tears easily, and an enlarged prostate is common. Use plenty of lubricant, and be gentle.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report failed catheterization, bleeding, severe pain, more than 500 mL, no urine when the scan showed some, and signs of infection: fever, chills, pain in the side or over the bladder, or new delirium.</p>
''' + sbar("\"This is Anil Deshmukh, RPN on 2 North, about Viktor Hadjis, date of birth October 9, 1947. I could not catheterize him, and he has some bleeding.\"",
 "\"He has an enlarged prostate. The order was for intermittent catheterization for a scan of 540 mL.\"",
 "\"I met firm resistance after about 15 cm with a 14 French catheter. I tried light pressure once more with a slow breath, and then I stopped. There are a few drops of blood. He has pain, 6 out of 10, and the bladder is still full.\"",
 "\"I will not try again. I need someone experienced to come now. Should I have a coudé catheter ready?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-08-29 1445. Bladder scan 560 mL with fullness. Intermittent catheterization as per order, with verbal consent; chaperone offered, declined. 14 Fr, aseptic technique, 1 attempt, passed easily. Drained 575 mL clear amber urine. No bleeding. Foreskin returned to normal position. Discomfort 5/10 before, 0/10 after. BP 128/76. Next scan 1845 if no void. ——— R. Kovalenko, PN student")

FEMALE = skill_open(
 '<p>An <strong>indwelling catheter</strong>, often called a Foley, stays in the bladder. A small balloon near the tip is filled with sterile water to hold it there (<a href="#fig-foley_parts">{{ref:foley_parts}}</a>). This section covers insertion through a <strong>female urethra</strong>, which is short and opens just in front of the vagina. Two things go wrong most often: the catheter goes into the vagina, and the sterile field is broken. Good light, good positioning and a second person prevent both.</p>{{fig:female_side}}',
 "Controlled act: an order, or authority to initiate", f'''<p>Putting a catheter beyond the opening of the urethra is a controlled act. {INITIATE_SHORT} Section 9.4 explains the purpose that the regulation allows. An indwelling catheter needs an accepted reason, which you write in the chart, and a date to review or remove it. If you cannot name the reason, do not insert it: ask. If you have not done this before, or if the client has had surgery in this area, get an experienced nurse to help.</p>''',
 ["Indwelling catheter: adult female urethra, usually 10 to 14 Fr with a <strong>10 mL balloon</strong>. Have a spare", "Sterile catheter tray with the drainage bag already connected, if your agency has one", "Sterile gloves and drapes", "Sterile antiseptic for the meatus, with no alcohol in it, and at least 3 swabs", "Sterile, single-use, water-soluble lubricant, or 2% lidocaine jelly if ordered", "Syringe filled with <strong>sterile water</strong>, to the volume on the package", "Securement device", "Waterproof pad, blanket, good light, supplies for perineal care, clean gloves", "A second person to help with position and watch the sterile field"]) + '''
{{fig:foley_parts}}
<h2 id="{ID}-size">Choosing the catheter</h2>
<p>Catheter size is measured in <strong>French (Fr)</strong>, also written Ch (<a href="#fig-foley_sizes">{{ref:foley_sizes}}</a>). It is the outside width: 1 Fr is one third of a millimetre. Use the <strong>smallest size that drains well</strong>. A larger one injures the urethra more, and can cause bladder spasms and leaking around the catheter (Nurses Specialized in Wound, Ostomy and Continence Canada [NSWOCC], 2024a; Patel et al., 2023).</p>
''' + table("Table 9.13 Catheter and balloon sizes", ["Client", "Size", "Balloon"], [
 ["Adult, female urethra", "10, 12 or 14 Fr", "10 mL"],
 ["Adult, male urethra", "14 or 16 Fr", "10 mL"],
 ["Adult, blood clots or bladder irrigation", "Usually 22 or 24 Fr, with 3 channels for irrigation (Chapter 20). Use 18 or 20 Fr only if the prescriber asks for it, because it often fails to clear clots", "Larger, only as ordered. A 30 mL balloon is for after urology surgery"],
 ["Puberty and older", "12 to 14 Fr", "As on the package"],
 ["8 years to puberty", "8 to 12 Fr", "As on the package"],
 ["About 6 weeks to 8 years", "6 to 8 Fr", "As on the package: often 3 or 5 mL"],
], "Sources: NSWOCC (2024a) for adults; Nurses Specialized in Wound, Ostomy and Continence Canada (2024c) for children's balloons; Saskatchewan Health Authority [SHA] (2025) for children and for irrigation; Geng et al. (2024) for the 30 mL balloon. For blood clots, NSWOCC (2024a) gives 18 Fr and larger, and SHA (2025) gives 22 or 24 Fr. The order and the package come first. SHA adult kits are commonly 14 to 18 Fr. Newborns need smaller catheters and special training.") + '''
{{fig:foley_sizes}}
<ul>
<li><strong>Do not inflate the balloon to test it.</strong> Testing can damage the catheter (SHA, 2025). Check the expiry date and that the package is sealed.</li>
<li><strong>Fill it with sterile water, to the exact volume on the package.</strong> Too little or too much can let the catheter slip out, or make the balloon fail (NSWOCC, 2024a).</li>
<li><strong>Length:</strong> some catheters are made short for a female urethra. Never put a short one into a male urethra: the balloon would fill inside the urethra (Geng et al., 2024).</li>
<li><strong>How far before urine?</strong> In an adult female urethra, expect urine after about 5 to 7.5 cm (SHA, 2025).</li>
</ul>
{{fig:female_front}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 9.14 Inserting an indwelling catheter: female urethra (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Confirm the order and the <strong>reason</strong>.", "No reason means no catheter.", "Patel et al. (2023); SHA (2025)"),
 (True, "Check allergies (latex, iodine, chlorhexidine, lidocaine).", "An allergy to one of these can be severe.", "SHA (2025); Geng et al. (2024)"),
 (True, "<strong>Check for a reason to stop:</strong> a pelvic injury, a stricture, recent surgery on the urethra or bladder, or blood at the opening of the urethra. If you find one, <strong>do not start. Call the prescriber</strong> (Section 9.4, Before you start).", "Blood at the opening, or a pelvic injury, can mean a torn urethra. A catheter can make the tear worse.", GENG + "; " + INS + "; Mackenzie Health (2023)"),
 (True, "Explain, offer a support person, agree on a stop signal, and ask for consent.", "Consent is needed, and it can be withdrawn.", "CNO ({y:consent})"),
 (False, "Help the client onto their back with knees bent and apart, or on their side with the upper knee drawn up. Drape. Set up the light.", "You must be able to see the opening. Lying on the side may be easier for a client with hip pain.", INS),
 (False, "With clean gloves, wash the perineal area with soap and water. Look for the urethral opening (<a href=\"#fig-female_front\">{{ref:female_front}}</a>), and for blood. Remove the gloves, and clean your hands.", "Removes soil, and shows you where to aim.", INS),
 (False, "Open the tray. Open the packages of the catheter and any other sterile supplies, and drop the contents onto the sterile field without touching them. Pour any antiseptic that is packed separately.", "A sterile glove cannot touch the outside of a package.", PAT + "; " + INS),
 (True, "Put on <strong>sterile gloves</strong>, and place the sterile drape.", "Sterile equipment and gloves keep hospital bacteria out of the bladder.", PAT + "; " + INS),
 (False, "Prepare the antiseptic swabs, attach the syringe of water, lubricate the catheter, and connect the bag if it is not already connected.", "A connected system stays closed.", PAT + "; " + INS),
 (False, "<strong>Do not inflate the balloon to test it.</strong>", "Testing can damage the balloon.", PAT + "; " + INS),
 (False, "Separate the labia with your non-dominant hand, and pull gently upward. <strong>Hold this position until the catheter is in (<a href=\"#fig-female_land\">{{ref:female_land}}</a>). This hand is no longer sterile.</strong> With your other hand, hold each swab by its stick or with forceps, to keep the sterile glove off the skin.", "Lifting shows the opening. If the labia close, they touch the clean area, and you must clean again.", INS + "; " + GENG + "; " + SNP),
 (True, "Clean from front to back with 3 swabs, one stroke for each: one side, the other side, then straight down over the opening. Let it dry, with the labia still held apart.", "Never brings bacteria from the anus or vagina to the urethra. The antiseptic works while it dries.", PAT + "; " + INS),
 (False, "If lidocaine jelly is ordered, put it in now, as in Table 9.12, step 12. Keep the labia apart while you wait.", "The jelly needs time to numb the urethra.", GENG + "; " + CIC),
 (False, "Ask the client to cough or bear down gently. Watch for the opening to move. Pick up the catheter near its tip with your sterile hand.", "The urethral opening often shows itself for a moment.", SNP),
 (True, "As the client breathes out, advance the catheter gently until <strong>urine flows</strong>. Then advance it about <strong>5 cm</strong> more, toward the Y. Never force it.", "Urine can flow before the balloon is inside. The extra length takes the balloon past the neck of the bladder.", AID + "; " + INS),
 (True, "<strong>No urine after about 7.5 cm? Do not fill the balloon.</strong> <strong>Leave the catheter there</strong> as a marker: it may be in the vagina, just behind the urethra (<a href=\"#fig-female_side\">{{ref:female_side}}</a>).", "The marker shows you where not to go.", CIC + "; " + INS),
 (False, "Ask your helper to open a <strong>new sterile catheter</strong>, or a new tray if the bag was already connected. If you are alone, cover the client, take off your gloves and clean your hands. Then set up again with a new tray and new sterile gloves.", "One hand holds the labia, and the other must stay sterile. Neither can open a package.", SNP),
 (True, "Clean the opening again, and insert the new catheter just above the first. When urine flows, advance it about 5 cm more, as before.", "A catheter that has been in the vagina carries bacteria.", CIC + "; " + INS),
 (False, "Then remove the first one.", "The marker has done its work.", CIC + "; " + INS),
 (True, "Let go of the labia and hold the catheter still. Fill the balloon slowly with the full volume on the package. <strong>Stop at once if there is pain or resistance</strong>, let the water come back out, and check the position.", "Pain means that the balloon may be in the urethra.", AID + "; " + GENG),
 (False, "Pull back gently until you feel the balloon rest at the neck of the bladder.", "Checks that the balloon holds, and helps drainage.", GENG),
 (False, "Secure the catheter to the inner thigh with slack. Hang the bag below the bladder, on the bed frame, off the floor.", "Pulling injures the urethra. Urine that runs back carries bacteria.", PAT),
 (False, "Clean off the antiseptic, and dry the skin. Cover the client, and ask how they are. Measure the urine.", "Antiseptic irritates mucous membranes. The client may need a moment.", SNP),
 (False, "Complete the after-care routine (Section 1.1). Chart the reason, size, balloon volume, time and <strong>review date</strong>.", "The next nurse needs the balloon volume to remove it, and the date to question it.", INS + "; " + GENG),
]) + '''
{{fig:female_land}}
''' + box("safety", "Where the guidance differs", '''<ul>
<li><strong>How far in?</strong> The Canadian decision aid says 5 cm after urine appears (NSWOCC, 2024a). Saskatchewan says 2.5 to 5 cm (SHA, 2025), and the European guideline says 2 cm (Geng et al., 2024). This book uses 5 cm for adults, because the balloon must be past the neck of the bladder before it is filled. If the catheter springs back, it is not in the right place, so do not fill the balloon.</li>
<li><strong>Which cleanser?</strong> Experts recommend a sterile antiseptic before insertion (Patel et al., 2023). Research is mixed. One review found no clear difference between agents (Fasugba et al., 2017). An update found fewer infections when antiseptics were compared with non-antiseptic agents (odds ratio 0.65, 95% confidence interval 0.42 to 0.99), although the overall result for bacteria in the urine was not significant (Mitchell et al., 2021). Use the product your agency approves, and <strong>no alcohol</strong> on mucous membranes.</li>
<li><strong>How many tries?</strong> One Ontario hospital stops and calls after 2 failed attempts (Mackenzie Health, 2023). Follow your own policy. Use a new sterile catheter each time. Stop after the <em>first</em> try if there is bleeding or firm resistance.</li>
</ul>''') + box("life", "Insertion at different ages and stages", '''<ul>
<li><strong>Infants and children:</strong> a specially trained nurse and a second person. Legs are bent with the hips apart, in a "frog" position.</li>
<li><strong>Pregnancy, labour and after birth:</strong> swelling and stitches hide the opening. Use extra light and a gentle hand. Prefer to scan and catheterize once.</li>
<li><strong>After menopause:</strong> tissue is thinner and may bleed, and a fold of tissue can hide the opening. Arrange good light and a helper before you start.</li>
<li><strong>Clients with genital cutting (type III):</strong> the opening may be covered by scar tissue. Do not force it. Ask for expert help.</li>
<li><strong>Larger clients:</strong> a second and sometimes a third person to hold tissue back, with the hips raised on a folded towel.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report failed attempts, bleeding, pain while the balloon is filling, no urine after insertion, or less than 0.5 mL/kg/h after the bladder has emptied (LHSC, 2023).</p>
''' + sbar("\"This is Ngozi Brown, RN in Emergency, about Lucille Bouvier, date of birth February 22, 1944. I have put in her catheter, and there has been almost no urine.\"",
 "\"She has sepsis, and you asked for hourly output. She had voided only once since yesterday. The scan before I started showed 60 mL.\"",
 "\"The catheter is in the right place. It drained 50 mL of dark urine, and 10 mL in the hour since. Her blood pressure is 88 over 50, and her heart rate is 118. I think that she needs more fluid, not a new catheter.\"",
 "\"Please come and see her now. Do you want a fluid bolus while I get the bloodwork?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-09-03 0830. Indwelling catheter inserted as per order. Reason: hourly output in critical illness. Verbal consent; daughter present at client's request. 14 Fr silicone, 10 mL balloon filled with 10 mL sterile water, lot 4471B. Aseptic technique, 1 attempt. Drained 240 mL clear dark yellow urine. No pain or bleeding. Secured to right thigh, bag below bladder. Review for removal daily; next 2026-09-04 0800. ——— T. Ishikawa, PN student")

MALE = skill_open(
 '<p>This section covers inserting an indwelling catheter through a <strong>male urethra</strong>. It is long, it bends twice, and it passes through the prostate (<a href="#fig-male_side">{{ref:male_side}}</a>). The opening is easy to find. The danger lies further in: a catheter that is forced can tear the urethra, and <strong>a balloon that is filled in the urethra can cause serious and lasting injury</strong>. The rule that prevents this is simple: go in all the way to the Y, see urine, and only then fill the balloon. In an adult, expect urine only after about 17 to 22.5 cm (Saskatchewan Health Authority [SHA], 2025).</p>{{fig:male_side}}',
 "Controlled act: an order, or authority to initiate", f'''<p>Putting a catheter beyond the opening of the urethra is a controlled act. {INITIATE_SHORT} Section 9.4 explains the purpose that the regulation allows. Know your limits: a client with a known stricture, recent prostate or urethral surgery, or earlier failed attempts needs someone with more experience. Nurses do not use guide wires unless they have special training and authority.</p>''',
 ["Indwelling catheter, <strong>standard (long) length</strong>: adult male urethra, usually 14 or 16 Fr with a 10 mL balloon. Have a spare", "Coudé (curved-tip) catheter, if ordered and if you have been taught to use one", "Sterile catheter tray with the drainage bag already connected, if your agency has one", "Sterile gloves and drapes", "Sterile antiseptic for the meatus, with no alcohol in it, and at least 3 swabs", "Sterile lubricant, or 2% lidocaine jelly in an applicator if ordered", "Syringe filled with <strong>sterile water</strong>, to the volume on the package", "Securement device, waterproof pad, blanket, good light, clean gloves"]) + '''
{{fig:bph}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 9.15 Inserting an indwelling catheter: male urethra (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Confirm the order and the <strong>reason</strong>.", "An accepted reason is needed for every catheter.", "Patel et al. (2023); SHA (2025)"),
 (True, "Check allergies. Ask about prostate problems (<a href=\"#fig-bph\">{{ref:bph}}</a>), past catheters and surgery.", "Past trouble predicts trouble now.", "SHA (2025); Geng et al. (2024)"),
 (True, "<strong>Check for a reason to stop:</strong> a pelvic injury, a stricture, recent surgery on the urethra, prostate or bladder, or blood at the opening of the urethra. If you find one, <strong>do not start. Call the prescriber</strong> (Section 9.4, Before you start).", "Blood at the opening, or a pelvic injury, can mean a torn urethra. A catheter can make the tear worse.", GENG + "; " + INS + "; Mackenzie Health (2023)"),
 (True, "Explain, agree on a stop signal, and ask for consent.", "Consent is needed, and it can be withdrawn.", "CNO ({y:consent})"),
 (False, "Help the client onto their back with legs straight and slightly apart. Drape. With clean gloves, wash the area with soap and water, and look for blood at the opening. Remove the gloves, and clean your hands.", "Gives a straight path, and removes soil.", INS),
 (False, "Open the tray. Open the packages of the catheter and any other sterile supplies, and drop the contents onto the sterile field without touching them. Pour any antiseptic that is packed separately.", "A sterile glove cannot touch the outside of a package.", PAT + "; " + INS),
 (True, "Put on <strong>sterile gloves</strong>, and place the sterile drape.", "Sterile equipment and gloves keep hospital bacteria out of the bladder.", PAT + "; " + INS),
 (False, "Prepare the antiseptic swabs, and attach the water syringe. Connect the bag, or keep the open end of the catheter in the tray. Lubricate at least the first third of the catheter well.", "A connected system stays closed. The male urethra is long, so more of the catheter needs lubricant.", PAT + "; " + INS),
 (False, "<strong>Do not inflate the balloon to test it.</strong>", "Testing can damage the balloon.", PAT + "; " + INS),
 (False, "Hold the penis just below the head with your non-dominant hand. Draw back the foreskin only if it moves easily. <strong>This hand is no longer sterile.</strong> Do not let go. With your other hand, hold each swab by its stick or with forceps, to keep the sterile glove off the skin.", "Keeps the cleaned area from touching skin.", INS + "; " + SNP),
 (True, "Clean in a circle, from the opening outward, with 3 swabs, one circle for each. Let it dry.", "Moves bacteria away from the opening.", PAT + "; " + INS),
 (False, "Lift the penis until it is <strong>straight up from the body (about 90 degrees)</strong>, with a light stretch.", "Straightens the first bend in the urethra (<a href=\"#fig-male_side\">{{ref:male_side}}</a>).", INS),
 (False, "If lidocaine jelly is ordered, put it in slowly: the European guideline uses 10 to 15 mL. Hold the opening closed, and wait 3 to 5 minutes, or as the label says.", "Numbs, lubricates and opens the urethra. Too short a wait gives little relief.", GENG),
 (False, "Ask the client to breathe slowly. Advance the catheter with light, steady pressure. At the prostate, pause, and ask the client to breathe out or bear down gently.", "The sphincter relaxes as the client breathes out.", GENG + "; Nurses Specialized in Wound, Ostomy and Continence Canada [NSWOCC] et al. (2020)"),
 (True, "<strong>Never force it. Firm resistance, or bleeding? Stop.</strong>", "Force makes a false passage.", INS + "; Mackenzie Health (2023)"),
 (True, "Take the catheter out, stay with the client, and call the prescriber. Do not try again yourself. The next attempt is for someone with more experience.", "More attempts cause more injury, and make the next attempt harder.", INS + "; Mackenzie Health (2023)"),
 (True, "When urine flows, <strong>keep going until the Y (bifurcation) is at the tip of the penis</strong>.", "Urine can flow while the balloon is still in the prostate. The Y shows that the balloon is in the bladder.", AID + "; " + GENG),
 (True, "<strong>In to the Y, but no urine? Do not fill the balloon.</strong>", "The catheter may have coiled in the urethra. A balloon filled there tears it.", AID + "; " + GENG),
 (False, "Wait a minute, and ask the client to breathe slowly or cough. If there is still no urine, press gently above the pubic bone, or have a helper do it. <strong>Never press if the client has a spinal cord injury at T6 or above.</strong>", "Jelly may be blocking the holes. Gentle pressure can start the flow, but it can also set off autonomic dysreflexia.", AID + ", for slow breaths; " + GENG + ", for the pressure; Krassioukov et al. (2021), for when not to press; " + SNP),
 (False, "Still no urine? Take the catheter out, scan the bladder, and call the prescriber. If urine does flow, go on to the next step.", "The catheter may be coiled, or the bladder may be empty.", AID + ", for the coiled catheter; " + SNP),
 (True, "Fill the balloon slowly with the full volume of sterile water on the package. <strong>If the client has pain, or the water is hard to push in, stop</strong>, let the water come back out, and check the position.", "A balloon in the bladder should not hurt.", AID + "; " + GENG),
 (False, "Pull back very gently until it stops. Connect the bag if it is not connected, and hang it below the bladder, off the floor.", "The balloon now rests at the neck of the bladder.", INS + "; " + GENG),
 (True, "Clean off the antiseptic. <strong>Slide the foreskin forward over the tip.</strong> Check that you have done it.", "A foreskin that is left back can swell and trap the head of the penis (paraphimosis). This is an emergency.", CIC + "; " + INS),
 (False, "Secure the catheter to the upper thigh, or to the lower abdomen if the client stays in bed, with slack for an erection. Complete the after-care routine (Section 1.1). Chart the reason, size, balloon volume and review date.", "A catheter that hangs or pulls can split the tip of the penis.", AID + "; " + PAT),
]) + '''
{{tab:male_balloon}}
<h2 id="{ID}-resist">Resistance at the prostate</h2>
<p>A short pause at the prostate is normal. Firm resistance is not. Know the difference:</p>
<ol>
<li><strong>Pause.</strong> Keep the catheter where it is. Muscles often relax within a few breaths.</li>
<li><strong>Change the angle</strong> of the penis a little, and ask the client to bear down as if passing urine. Then try light pressure <strong>once</strong>.</li>
<li><strong>Still stuck, or bleeding? Take it out and call.</strong> The next attempt belongs to someone with more experience.</li>
</ol>
<p>That person may use more lubricant or a <strong>coudé</strong> catheter (<a href="#fig-cath_types">{{ref:cath_types}}</a>). Its curved tip points <em>up</em>, toward the client's abdomen, all the way in, so that it slides over the prostate. Use one only if you have been taught how. Never change to a thinner, stiffer catheter and push.</p>
''' + box("judge", "Urine is not proof", '''<p>The holes in the tip of a catheter lie <em>above</em> the balloon. The tip can be in the bladder, with urine flowing, while the balloon is still in the prostate. If you stop at the first urine and fill the balloon, it stretches and tears the urethra. Use four checks together: the catheter is in to the Y, urine is flowing, the catheter does not spring back, and filling does not hurt. If a client cannot tell you about pain, watch the face, and rely on the other three.</p>''') + box("life", "Insertion at different ages", '''<ul>
<li><strong>Infants and boys:</strong> use a child's size, and a trained nurse. Do not draw back a foreskin that has not separated: draw it back only until you can see the opening (SHA, 2025). Secure the catheter to the lower abdomen in infants.</li>
<li><strong>Teenagers:</strong> an erection can happen, and it is a reflex. Cover the client, step back, say that it is normal, and wait.</li>
<li><strong>Older men:</strong> prostate enlargement is common. Ask about a slow stream and past catheters, and plan for help before you start.</li>
<li><strong>Clients with a spinal cord injury:</strong> watch for autonomic dysreflexia during insertion (Section 9.7).</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report resistance, bleeding, pain when the balloon is filled, a catheter that does not drain, or a foreskin that will not come forward. <strong>Call at once</strong> if the balloon may have been filled in the urethra. Let the water out right away, stay with the client, and do not try again.</p>
''' + sbar("\"This is Mireille Gagnon, RN on 6 East, about Gordon McTavish, date of birth April 17, 1950. He had severe pain as I filled the catheter balloon, and there is blood at the tip of the penis.\"",
 "\"The catheter was ordered for retention after his bowel surgery. He has an enlarged prostate. Urine came, but the catheter would not go in to the Y.\"",
 "\"I stopped at 3 mL and let the water out right away. He is bleeding slowly. His pain is down from 9 to 4. I think the balloon was in the prostate.\"",
 "\"Please come now, and call urology. Nobody will try again. His bladder scan is 510 mL, so he still needs to be drained.\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-09-08 1310. Indwelling catheter inserted as per order. Reason: acute retention, intermittent catheterization not tolerated. Verbal consent. 2% lidocaine jelly 10 mL as ordered, waited 5 min. 14 Fr silicone, 10 mL balloon, advanced to Y, clear urine seen before balloon filled with 10 mL sterile water, no pain. 1 attempt. Drained 480 mL clear yellow urine. Foreskin returned to normal position. Secured to left thigh with slack. Review for removal daily. ——— O. Thibault, PN student")
