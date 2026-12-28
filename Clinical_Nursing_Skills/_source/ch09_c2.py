from lib import steps, box, table, doc, sbar, skill_open

PAT = "Patel et al. (2023)"
GENG = "Geng et al. (2024)"
SNP = "Standard nursing practice"
SHA = "SHA (2025)"
SHAF = "Saskatchewan Health Authority [SHA] (2025)"
BD = "Becton Dickinson (2024)"

CARE = skill_open(
 '<p>A catheter and its bag should work as one closed, one-way system: urine flows down and out, and nothing flows or climbs back. Good care keeps it closed, keeps it flowing, protects the skin and urethra, and asks every day, <strong>"Does this client still need it?"</strong> That question prevents more infections than any cleaning product.</p>',
 "Order, authority and assignment", '<p>Cleaning around a catheter and emptying the bag are not controlled acts, and need no order. RNs and RPNs can assign them to an unregulated care provider who has been taught how, when the client is stable. The nurse still assesses the catheter, the urine and the need for it. Irrigating a catheter and changing one are different: changing a catheter is catheterization (Sections 9.4 to 9.6), and irrigation needs an order or directive in a hospital. Elsewhere, follow your agency\'s policy (Section 20.7).</p>',
 ["Clean gloves, and eye protection and a gown if splashing is likely", "Mild soap, warm water and washcloths, or disposable cloths", "Waterproof pad", "Securement device", "Measuring container for this client only", "Alcohol or antiseptic wipe for the spout, if your agency uses one", "New drainage or leg bag, only if a change is needed"]) + '''
{{fig:foley_place}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 9.17 Daily catheter care, and emptying the bag (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Find the <strong>reason</strong> for the catheter in the chart. If the reason has ended, start the removal process now (Section 9.8).", "Every extra day adds to the risk of infection.", PAT),
 (False, "Ask about pain, spasms, leaking and the urge to void. Feel above the pubic bone for a full bladder.", "A blocked catheter can feel like a full bladder.", SNP),
 (False, "Clean your hands and put on clean gloves. Look at the urethral opening and the skin: redness, sores, discharge, swelling or bleeding. On dark skin, redness may be hard to see, so compare with the skin nearby, and feel for warmth and swelling.", "Pressure from a catheter can injure the urethral opening. Hands carry bacteria to the system.", PAT + "; Calpe-Damians et al. (2024)"),
 (True, "Wash the area with <strong>soap and water</strong>, at least once a day and after each bowel movement. For a vulva, separate the labia and wash from front to back, with a clean part of the cloth for each stroke. Draw back the foreskin if it moves easily, wash, rinse, dry, and <strong>return it</strong>.", "Routine washing is enough. Do not use antiseptic every day unless it is ordered. A foreskin left back can swell and cut off its blood supply.", GENG + "; " + SHAF),
 (False, "Hold the catheter still where it leaves the body. Wash the first few centimetres of the catheter, moving <strong>away</strong> from the body.", "Holding it stops the pull. Washing outward carries bacteria away.", SNP),
 (True, "<strong>Take off your gloves, clean your hands, and put on a clean pair</strong> before you touch the securement, the tubing or the bag.", "The gloves that washed the skin carry bacteria to the tubing, the spout and the bed frame.", "Provincial Infectious Diseases Advisory Committee (2025)"),
 (False, "Check the securement: in place, skin intact, and slack in the tubing when the client moves the leg (see <a href=\"#fig-foley_place\">{{ref:foley_place}}</a> for where the balloon sits). Change the side when you change the device.", "In a trial in intensive care, securing the catheter reduced injury to the urethral opening and infections.", "Calpe-Damians et al. (2024); " + PAT),
 (True, "Follow the tubing to the bag: no kinks, no loops that hold urine, not under the client. The bag is <strong>below the bladder</strong>, on the bed frame, <strong>not on a rail, and not on the floor</strong> (<a href=\"#fig-closed_system\">{{ref:closed_system}}</a>).", "Urine that sits or runs back carries bacteria to the bladder. A moving rail pulls on the catheter.", PAT + "; " + SHA),
 (True, "Keep the system <strong>closed</strong>. Do not disconnect it to take a specimen, change a gown or help the client walk.", "Each opening lets bacteria in. Take specimens from the sampling port (Chapter 11).", PAT),
 (False, "Empty the bag at least every shift, <strong>before it is two-thirds full</strong>, and before the client is moved. Use clean gloves and a container for this client only. Do not let the spout touch it (<a href=\"#fig-empty_bag\">{{ref:empty_bag}}</a>). Close the spout.", "A heavy bag pulls, and a full bag stops the flow. A shared container or a dirty spout carries bacteria between clients.", PAT + "; " + SHA),
 (False, "Measure and look at the urine: amount, colour, clarity, blood, clots. Empty it into the toilet, and rinse and dry the container.", "Change over time tells you more than one look.", SNP),
 (True, "Take off your gloves and <strong>clean your hands between clients, every time</strong>. Complete the after-care routine (Section 1.1).", "Germs that are hard to treat spread from bag to bag on staff hands.", PAT),
]) + '''
{{fig:closed_system}}
{{fig:empty_bag}}
<h2 id="{ID}-not">What not to do</h2>
''' + table("Table 9.18 Common habits that the evidence does not support", ["Habit", "What to do instead", "Source"], [
 ["Changing the catheter or bag on a fixed short schedule \"to prevent infection\"", "Change when there is a reason: blockage, leaking, infection, or a break in the closed system. Change the bag when you change the catheter", "Patel et al. (2023); Nova Scotia Health (2026)"],
 ["Reconnecting tubing that has come apart", "In hospital, replace the catheter <em>and</em> the bag, with sterile technique", "Patel et al. (2023)"],
 ["Flushing the catheter each day to keep it clear", "Do not irrigate as a routine. The evidence does not show a benefit. Irrigate only for a reason, with an order", "Patel et al. (2023); Shepherd et al. (2017)"],
 ["Daily antiseptic or antibiotic cream on the opening", "Soap and water", "Geng et al. (2024)"],
 ["Antiseptic in the drainage bag", "Put nothing in the bag", "Geng et al. (2024)"],
 ["Sending urine because it is cloudy or smells", "Look for symptoms. Offer fluids if allowed", "Choosing Wisely Canada (2025)"],
 ["A bigger catheter or balloon for leaking", "Look for a blockage, spasm, constipation or infection. A <em>smaller</em> catheter may help", "Geng et al. (2024)"],
]) + '''
<h3>How long can a long-term catheter stay?</h3>
<p>Sources differ. Infection experts do not recommend routine changes, and say that the question is unresolved for catheters in place longer than 30 days (Patel et al., 2023). In Canada, many agencies change catheters at 29 days or sooner, because of the way that Health Canada licenses them. In Saskatchewan, a catheter may stay longer, up to 90 days, only with an order, an assessment every 29 days and informed consent (SHA, 2025). European guidance allows up to 12 weeks for some silicone catheters (Geng et al., 2024). Follow the order, the package and your policy, and change sooner if that client's catheter tends to block.</p>
<h2 id="{ID}-cauti">Infection: treat the client, not the urine</h2>
<p>A <strong>catheter-associated urinary tract infection (CAUTI)</strong> is an infection, with symptoms, in a client who has a catheter or had one in the last 2 days. Bacteria in the urine <em>without</em> symptoms (<strong>asymptomatic bacteriuria</strong>) is expected with a catheter, and is not treated. The exceptions, such as pregnancy or before some urology operations, are the prescriber's decision.</p>
<p><strong>Signs that count</strong> (Patel et al., 2023; SHA, 2025): fever, shaking chills, pain in the side or back, tenderness over the bladder, or new <em>delirium</em>. After a catheter is removed, burning, urgency and frequency count too. Cloudy urine, sediment or odour alone do not count. If the catheter has been in for 2 weeks or more when infection is suspected, ask the prescriber about replacing it and taking the specimen from the new one (Geng et al., 2024).</p>
<h2 id="{ID}-trouble">The catheter is not draining</h2>
<ol>
<li><strong>Look along the system</strong> from the client to the bag. Kink? Client lying on it? Clamp closed? Bag full, or above the bladder?</li>
<li><strong>Move the client.</strong> Turn or sit them up. Ask about the last bowel movement.</li>
<li><strong>Scan the bladder.</strong> Full: the catheter is blocked or out of place. Empty: the client may be dry, or the kidneys may not be working.</li>
<li><strong>Blocked?</strong> Follow the order or directive. This is usually to replace the catheter, or to irrigate gently with sterile saline. <strong>Never force fluid in.</strong> If it does not come back, stop.</li>
<li><strong>Call</strong> if there is pain, a full bladder, clots, or output below 0.5 mL/kg/h with an empty bladder.</li>
</ol>
''' + box("safety", "Autonomic dysreflexia: an emergency", '''<p>A client with a spinal cord injury at the 6th thoracic vertebra (T6) or above can have a sudden, dangerous rise in blood pressure. The usual trigger is below the injury, and the most common one is a <strong>full bladder</strong> from a kinked or blocked catheter. It can cause a stroke, a seizure or death (Krassioukov et al., 2021).</p>
<p>The usual systolic pressure after a high injury is low, often 90 to 110 mmHg. So <strong>a reading that looks normal may be a crisis</strong>. The sign is a systolic pressure more than 20 mmHg above that adult's usual, or more than 15 mmHg in a child (Krassioukov et al., 2021).</p>
<ul>
<li>Sit the client up, lower the legs, loosen everything tight, and call for help.</li>
<li>Check the catheter for kinks and a full bag. If it is blocked, replace it. If you irrigate first, use only 10 to 15 mL of saline at body temperature.</li>
<li>If there is no catheter, catheterize. Use 2% lidocaine jelly first if it is at hand, and wait about 5 minutes if you can. Use your judgment: emptying the bladder is what brings the pressure down.</li>
<li>Do not press or tap on the bladder.</li>
<li><strong>Still 150 mmHg or more after the bladder is checked?</strong> Get fast-acting medication ordered and given before anyone lays the client flat or examines the rectum. Both can push the pressure higher.</li>
<li>Before giving a nitrate, ask about drugs for erectile dysfunction, such as sildenafil. The two together can drop the pressure dangerously.</li>
</ul>''') + box("rn", "After the bladder has drained", '''<p>The emergency is not over when the urine flows. This client needs an RN at the bedside (Krassioukov et al., 2021):</p>
<ul>
<li><strong>Watch for the opposite problem.</strong> The pressure can fall below the client's usual once the trigger is gone, above all if a drug was given. Check it every 2 to 5 minutes until it is steady, and watch for at least 2 hours.</li>
<li><strong>Still 150 mmHg or more?</strong> Suspect stool in the rectum. Get the pressure treated <em>before</em> you lay the client flat or examine the rectum, because both can push it higher (Section 10.4).</li>
<li><strong>No stool, and still high?</strong> Look for another trigger: a pressure injury, an ingrown nail, a broken bone, tight clothing, labour. Call for emergency care.</li>
<li><strong>Afterward,</strong> chart the trigger, the pressures and what worked. Change the plan so that it does not happen again, for example with an earlier catheter change.</li>
</ul>''') + '''
{{tab:dysreflexia}}
<h2 id="{ID}-leg">Leg bags and night bags</h2>
{{fig:leg_bag}}
<p>A leg bag can be worn on the thigh (<a href="#fig-leg_bag">{{ref:leg_bag}}</a>) or calf. It holds much less than a night bag, so it fills sooner: empty it before it is two-thirds full. Straps should hold, not squeeze. Straps that are too tight can stop the blood flow and damage the skin (SHA, 2025). At night, connect a larger bag to the <strong>outlet of the leg bag</strong>, so that the system stays closed. In hospital, do not wash and reuse bags. At home and in some long-term care homes, a client's own bag may be cleaned and reused for up to 7 days, if the policy allows it (Alberta Health Services, 2020).</p>
<h2 id="{ID}-suprapubic">Suprapubic catheters</h2>
<p>A <strong>suprapubic catheter</strong> goes through the wall of the lower abdomen into the bladder (<a href="#fig-supra_female">{{ref:supra_female}}</a>). It may be more comfortable than a urethral catheter over the long term, leaves the genitals free for sexual activity, and avoids injury to the urethra.</p>
{{fig:supra_female}}
{{fig:supra_clean}}
<ul>
<li><strong>New site:</strong> use sterile technique, and change the dressing as ordered. <strong>Healed site:</strong> wash with warm water and mild soap (<a href="#fig-supra_clean">{{ref:supra_clean}}</a>). Use a dressing only if there is drainage (SHA, 2026).</li>
<li><strong>Secure it</strong> to the abdomen, and leave enough slack to slide 2 fingers under the tube. Raised, moist, red tissue around the tube (hypergranulation) is common. Report it.</li>
<li><strong>The first change is done by the prescriber or urology.</strong> Sources differ on when the tract is healed: 10 days to 4 weeks (Geng et al., 2024), or about 6 weeks (SHA, 2026). Follow the order. After that, a nurse with the training and authority may change it. A suprapubic opening is an <strong>artificial opening into the body</strong>, so a change is a controlled act.</li>
<li><strong>If it falls out, act now.</strong> The tract can close quickly. Cover the site, and call at once for someone who can replace the catheter. If the first change has not been done yet, nurses do not put it back on their own: follow the plan for calling urology. Keep two spare catheters with the client, one of the same size and one a size smaller. The smaller one can hold the tract open (SHA, 2026).</li>
<li>Some urine may still come through the urethra. Sudden leaking there can mean that the catheter is blocked.</li>
</ul>
''' + box("teach", "Living with a catheter at home", '''<ul>
<li>Wash your hands before and after you touch the catheter or bag.</li>
<li>Shower every day if you can. Keep the bag below your bladder. </li>
<li>Drink as your care team advises, and prevent constipation.</li>
<li>Sex is possible. Ask your nurse: people usually empty the bag first, and tape the catheter out of the way. A suprapubic or intermittent catheter may suit you better.</li>
<li><strong>Get help right away</strong> for a bag that stays empty, with pain or fullness, fever or chills, heavy bleeding or clots, or a catheter that falls out.</li>
</ul>''') + box("life", "Catheter care at different ages", '''<ul>
<li><strong>Infants and children:</strong> secure the catheter well, under clothing. Watch for small hands that pull. Output is measured by weight: ask for the hourly limit in mL/kg.</li>
<li><strong>Older adults:</strong> a catheter can act as a tether, raising the risk of falls, delirium and loss of strength. A confused client who pulls at a catheter is giving you a reason to ask if it can come out. Do not restrain a client to protect a catheter (Chapter 18).</li>
<li><strong>End of life:</strong> comfort comes first. A catheter that spares painful turning may be the right choice, if the client wants it.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: signs of autonomic dysreflexia, no drainage with a full bladder, heavy bleeding (<a href="#fig-blood_bag">{{ref:blood_bag}}</a>) or clots, fever or chills, a urethral catheter that has been pulled out with the balloon full, or a suprapubic catheter that has come out. Report the same day: a catheter with no reason, leaking around it, spasms, sores, or a securement device that damages the skin.</p>
{{fig:blood_bag}}
''' + sbar("\"This is Hana Yoshimoto, RPN in Rehab, about Darius Lemieux, date of birth June 21, 1996. He has autonomic dysreflexia. I need help now.\"",
 "\"He has a spinal cord injury at T4. His usual blood pressure is 100 over 60. He has an indwelling catheter.\"",
 "\"He has a pounding headache, and his face is flushed. His pressure is 168 over 94, and his pulse is 52. I have sat him up and loosened his clothes and leg bag. The catheter is not kinked, but nothing is draining, and the scan shows 450 mL.\"",
 "\"The RN is replacing the catheter now. Please come at once, and order medication for his blood pressure. I am checking it every 2 minutes.\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-09-12 0845. Day 3 of indwelling catheter, 14 Fr, reason: healing of sacral wound, stage 4. Still needed; reviewed with RN. Washed with soap and water, foreskin returned. Urethral opening pink, no sores or discharge. Secured to left thigh with slack; skin intact. Tubing clear, bag on bed frame below bladder. Emptied 420 mL clear yellow urine. No pain, spasm or leaking. T 36.8 °C. ——— S. Marchetti, PN student")

REMOVE = skill_open(
 '<p>Taking out an indwelling catheter as soon as the reason for it has ended is one of the best ways to prevent harm. Removal has two parts: getting the catheter out without injury, and then making sure that the bladder works. Most clients void well. Some cannot, and you need to find them before the bladder is overstretched.</p>',
 "An order or a directive", '<p>The controlled act is putting a catheter <em>in</em>. Taking one out is not on the list, but you still need an order or a <strong>medical directive</strong>, because it changes the plan of care. Many hospitals have a nurse-led removal directive: if the client has none of the reasons on a set list, the nurse removes the catheter without calling. Experts recommend these protocols (Patel et al., 2023). <strong>Do not remove</strong> a catheter without speaking to the surgeon or urologist after surgery on the bladder, prostate or urethra, after a difficult insertion, or when the client is on bladder irrigation.</p>',
 ["Clean gloves, and eye protection", "Empty syringe, at least as large as the balloon. Check the volume in the chart and on the catheter", "Waterproof pad, and tissue or gauze", "Supplies for perineal care", "Measuring container", "Urinal, commode or collection container for the toilet", "Bladder scanner"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 9.20 Removing an indwelling catheter (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Confirm the order or directive, and that nothing on the exclusion list applies. Look up the <strong>balloon volume</strong>.", "Removing a catheter too early after urology surgery can cause serious harm. Putting it back may not be safe.", "Choosing Wisely Canada (2019); " + SHAF),
 (False, "Explain: \"You may feel burning or a pull for a few seconds. It is common to go often, with a little burning, at first.\" Agree on the plan for the next few hours.", "Knowing what to expect reduces fear, and helps the client to tell you about problems.", "Geng et al. (2024)"),
 (False, "Position and drape the client as for insertion. Place the pad. Put on gloves. Empty and measure the bag. Then take off your gloves, clean your hands, and put on a clean pair. Remove the securement device gently (<a href=\"#fig-removal\">{{ref:removal}}</a>, 1).", "Protects skin, bed and privacy. Gives an accurate total. The bag is dirtier than the skin around the urethra.", SNP + "; Provincial Infectious Diseases Advisory Committee (2025), for the gloves"),
 (False, "Attach the empty syringe to the <strong>balloon port</strong>. <strong>Let the water flow in by itself (<a href=\"#fig-removal\">{{ref:removal}}</a>, 2). Do not pull hard on the plunger.</strong>", "Strong suction can crease the balloon into a ridge, which scrapes the urethra.", SHA + "; " + GENG),
 (True, "Take the syringe off, empty it, and attach it again to check that the balloon is empty. <strong>Compare the total with the charted volume.</strong> If much less has come back, the balloon is not empty.", "Water that is left in the balloon will injure the urethra. A silicone balloon may lose a little water over time.", SHA + "; " + GENG),
 (True, "Ask the client to breathe out slowly. Pull the catheter out gently and smoothly, without twisting (<a href=\"#fig-removal\">{{ref:removal}}</a>, 3). <strong>If it does not move easily, stop.</strong>", "Resistance means that the balloon may not be empty, or may have a ridge.", SHA + "; " + GENG),
 (False, "Look at the catheter: whole tip, whole balloon, any crust. Wrap it in the pad.", "A missing piece may still be in the bladder. Crust tells you that the next catheter may block.", GENG),
 (True, "Clean and dry the area. <strong>Return the foreskin.</strong>", "Prevents paraphimosis.", SHA + "; " + GENG),
 (False, "Take off your gloves and clean your hands. Help the client to dress and sit up.", "Being upright and moving helps the bladder to empty.", SNP),
 (False, "Write down the <strong>time of removal</strong>. Put the urinal, commode or call bell in reach. Ask the client to call <em>each</em> time they need to void, and to save the urine.", "The clock for the voiding check starts now. Clients often hurry after removal, and may fall.", "Choosing Wisely Canada (2019); " + SNP),
 (True, "Reassess in <strong>4 hours</strong>, or sooner if there is pain or fullness. Measure each void, and scan as the order or directive says (Table 9.21).", "Finds retention before the bladder is damaged.", "Choosing Wisely Canada (2019)"),
 (False, "Offer fluids as allowed, and complete the after-care routine (Section 1.1). Hand over the removal time, and the time of the next check.", "The voiding check often falls on the next shift.", SNP),
]) + '''
{{fig:removal}}
<h2 id="{ID}-void">The voiding check</h2>
<p>Many orders call this a <strong>trial of void (TOV)</strong>.</p>
{{tab:void_trial}}
<p>Times and volumes differ between agencies. European guidance says to scan and call if there is no void in 4 to 6 hours, or if there is pain (Geng et al., 2024). Saskatchewan says 6 to 8 hours, or sooner with discomfort (SHA, 2025). Help the client first: privacy, sitting or standing, a warm shower, running water, pain relief, and treatment of constipation. If the bladder still does not empty, <strong>catheterize once and take the catheter out again</strong>. Do not put the indwelling catheter back at the first sign of retention.</p>
<h2 id="{ID}-when">When is the best time, and should you clamp first?</h2>
<ul>
<li><strong>Time of day:</strong> in a Cochrane review, removal late in the evening (10 p.m. to midnight) led to fewer clients needing a new catheter than removal early in the morning (risk ratio 0.71, 95% confidence interval 0.53 to 0.96). The evidence is of low certainty (Ellahi et al., 2021). Night removal also needs enough staff to check the client and prevent falls. Follow the order, and <strong>do not keep a catheter in longer just to wait for a better hour</strong>.</li>
<li><strong>Clamping:</strong> clamping on and off before removal makes little or no difference (Ellahi et al., 2021), and a forgotten clamp is dangerous. Do not do it unless it is ordered.</li>
<li><strong>Early removal has a trade-off.</strong> Shorter catheter time cut infections with symptoms by about half, but more clients needed catheterizing again (Ellahi et al., 2021). That is why the voiding check matters.</li>
</ul>
''' + box("safety", "The balloon will not empty, or the catheter is stuck", '''<ol>
<li>Move the client and the catheter. Take the syringe off, loosen its plunger, push it back in firmly, and wait. Try a different syringe (SHA, 2025).</li>
<li>If the order or your policy allows, add 2 to 3 mL of sterile water to clear the channel. Then leave a syringe attached for 20 to 40 minutes, so that it can drain slowly (Geng et al., 2024).</li>
<li>If it empties but the catheter sticks, the balloon may have a ridge. Putting 1 to 2 mL of sterile water back in can smooth it out (Geng et al., 2024).</li>
<li>Still stuck? <strong>Stop, and call the prescriber or urology.</strong> Never pull hard. <strong>Never cut the catheter or the balloon valve</strong> (SHA, 2025): the catheter can slide into the bladder, with the balloon still full.</li>
</ol>''') + box("safety", "The client has pulled the catheter out, with the balloon still full", '''<p>This can happen when a client is confused or is waking from an anesthetic, or when the tubing catches during a transfer (Leslie et al., 2026). A full balloon can tear the urethra on the way out. Injuries like this often narrow the urethra later. In rare cases the bleeding is life-threatening (Knisely, 2025; Leslie et al., 2026).</p>
<ol>
<li><strong>Stay with the client, and look for bleeding.</strong> Check the opening of the urethra and the skin around it, including the scrotum, for blood, swelling and bruising. Take the pulse and blood pressure. Call for emergency help if bleeding is heavy, the pulse is fast or the pressure is low.</li>
<li><strong>Do not put in a new catheter yourself.</strong> The urethra may be torn. Call the prescriber now, and say if the client takes an anticoagulant. Saskatchewan's procedure says to escalate a traumatic removal, and that after an injury to the urethra only a urologist inserts a catheter (SHA, 2025).</li>
<li><strong>Keep the catheter, and look at all of it.</strong> Is the balloon whole? A piece left in the bladder can block it, cause infection or become a stone. Report a missing piece, and chart what you find (Leslie et al., 2026).</li>
<li><strong>Watch for retention.</strong> Note the time, measure each void, and scan as in Table 9.21. Call again if the client cannot void.</li>
<li><strong>Ask if a catheter is still needed.</strong> If one must go back in, secure it with slack, keep the tubing under clothing and out of sight, and free it from the bed rails before each move. Treat pain, spasms and delirium. Do not restrain the client to protect it (Chapter 18).</li>
</ol>''') + box("life", "After removal at different ages", '''<ul>
<li><strong>Infants:</strong> weigh diapers to check output.</li>
<li><strong>Children:</strong> pain on the first void can make a child hold on. A warm bath, or voiding in the bath, can help.</li>
<li><strong>After birth:</strong> retention can be painless after an epidural. Measure the first voids, even if the client feels fine.</li>
<li><strong>Older men:</strong> an enlarged prostate, constipation and drugs such as opioids or antihistamines make retention more likely.</li>
<li><strong>Older women:</strong> dribbling may be overflow. Scan.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report no void by the time in the order, a residual above the limit, pain or a swelling above the pubic bone, bleeding that is more than a pink tinge, a catheter that will not come out, fever, or a catheter that is not whole. Mild burning and going often usually settle within 1 to 2 days (Geng et al., 2024).</p>
''' + sbar("\"This is Emmett Lacroix, RPN on 3 West, about Nadia Kassab, date of birth September 14, 1972. Her catheter came out 4 hours ago, and she is not emptying her bladder.\"",
 "\"She had a hysterectomy 2 days ago. She takes hydromorphone, and has not had a bowel movement since surgery.\"",
 "\"She voided 90 mL at 1330. The scan right after showed 430 mL. She feels full but has no pain. Under the directive, over 400 mL means one intermittent catheterization.\"",
 "\"I will walk her to the toilet now and scan again. If she is still over 400, I will catheterize her once under the directive. Can you order a laxative, and review her pain medication?\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-09-17 1005. Indwelling catheter (14 Fr, day 2) removed under medical directive; no exclusion criteria. 10 mL returned from balloon with passive deflation. Removed easily, tip and balloon whole. Bag emptied, 350 mL clear yellow urine. Foreskin returned. Client taught to call for each void and to use urinal. 1355: voided 280 mL; scan 60 mL. ——— G. Achterberg, PN student")

EXTERNAL = skill_open(
 '<p>An external catheter collects urine <em>outside</em> the body. Nothing enters the urethra, so it is less likely to cause infection than an indwelling catheter. It suits a client who empties the bladder but cannot control when, and for whom toileting and pads are not enough. It is <strong>not</strong> a treatment for retention, because it does not help the bladder to empty.</p>{{fig:sheath_real}}',
 "Order, authority and assignment", '<p>Applying a sheath is not a controlled act, because nothing goes into the body. An external device for a vulva rests between the labia, and never goes into the vagina or urethra. In Ontario, putting an instrument, hand or finger beyond the labia majora is a controlled act, with an exception for routine activities of living (Section 1.4). So check your agency\'s policy on who may apply this device, and on whether either device needs an order. RNs and RPNs choose the device, assess the skin and teach. A trained unregulated care provider may apply a sheath to a stable client. Ask for consent each time. Do not use one just to save staff time, or on a client who is confused and likely to pull it off.</p>',
 ["<strong>Sheath (condom) catheter</strong> (<a href=\"#fig-sheath_real\">{{ref:sheath_real}}</a>), the right size, with the maker's measuring guide, <strong>or</strong> an <strong>external urine device for a vulva</strong>, with tubing and low suction", "Skin barrier wipe, if the maker allows it", "Drainage or leg bag", "Supplies for perineal care, and clean gloves", "Scissors or clippers for long hair, with consent", "Waterproof pad"]) + '''
<h2 id="{ID}-choose">Is this the right device?</h2>
{{fig:sheath_leg}}
''' + table("Table 9.22 Choosing an external device", ["", "Sheath (penis)", "External device (vulva)"], [
 ["Good fit", "Incontinence without retention; night use; a client who wants to avoid pads", "Incontinence without retention; painful or unsafe to get up often"],
 ["Do not use", "Broken skin, adhesive or latex allergy to that product, cannot understand or tolerate it", "Retention; frequent loose stool; heavy menstruation; broken skin; agitation"],
 ["Special cases", "Shaft too short to hold a sheath: ask about a pouch made for a retracted penis", "Recent surgery of the urinary or genital area: ask first"],
 ["Change it", "Every 24 to 48 hours, or as the maker says", "Often every 8 to 12 hours, and whenever it is soiled with stool or blood"],
], "Sources: Saskatchewan Health Authority [SHA] (2025) for the sheath; Becton Dickinson (2024) for one brand of external device. Follow the directions for the product you have.") + '''
<h2 id="{ID}-steps">Steps: sheath (condom) catheter</h2>
''' + steps("Table 9.23 Applying an external sheath catheter (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Check for latex and adhesive allergy.</strong>", "Latex allergy can be severe.", "SHA (2025)"),
 (True, "<strong>Scan the bladder</strong> if you suspect retention.", "A sheath on a client with retention hides the problem.", SHA + "; Chrouser et al. (2024)"),
 (True, "Ask for consent.", "Consent is needed for each part of care.", "CNO ({y:consent})"),
 (False, "Clean your hands and put on gloves. If there is an old sheath, roll it off. If it sticks, wrap a warm, wet cloth around it for a few minutes. Never pull.", "Pulling tears the skin.", SNP),
 (False, "Trim long hair at the base if the client agrees.", "Hair gets caught and pulls. Trim before you wash, so that no clippings stay under the sheath.", SHA + "; " + SNP + ", for the order"),
 (False, "Wash, rinse and dry the penis.", "Prepares the skin for the sheath.", "NSWOCC et al. (2020); European Association of Urology Nurses (2016); " + SHA),
 (True, "<strong>Return the foreskin.</strong>", "A foreskin left back can swell.", "NSWOCC et al. (2020); European Association of Urology Nurses (2016); " + SHA),
 (True, "Look at the skin all the way around. If it is broken, red or swollen, do not apply a sheath. Note the client's usual skin colour now.", "A sheath over damaged skin makes it worse. You will compare the colour later.", "NSWOCC et al. (2020); European Association of Urology Nurses (2016); " + SHA),
 (False, "Take off your gloves, clean your hands, and put on a clean pair. <strong>Measure</strong> with the maker's guide, at the base of the soft penis. Do not guess. Between two sizes, choose the smaller.", "Moves from a dirty to a clean task. Too tight acts as a tourniquet. Too loose leaks and falls off.", SHA),
 (False, "Apply a skin barrier if the maker allows it, and let it dry.", "Dry skin holds the adhesive.", SHA),
 (False, "Hold the shaft, and place the rolled sheath (<a href=\"#fig-sheath_real\">{{ref:sheath_real}}</a>) at the tip.", "The sheath unrolls evenly from the tip to the base.", SHA),
 (False, "Leave a space of about <strong>3 cm</strong> (2.5 to 5 cm) between the tip of the penis and the end of the sheath. Then unroll it to the base.", "The space stops rubbing at the tip. No space can cause a sore or a twist.", SHA),
 (True, "Press gently around the shaft so that it sticks, for 10 to 20 seconds or as the maker says. If there is tape, use only the stretchy tape made for it, in a <strong>spiral</strong>. <strong>Never wrap tape in a full ring, and never use ordinary tape.</strong>", "A ring cuts off the blood supply as the penis changes size.", "European Association of Urology Nurses (2016); " + SHA),
 (False, "Connect the tubing without a twist. Secure it to the leg with slack (<a href=\"#fig-sheath_leg\">{{ref:sheath_leg}}</a>), and hang the bag below the bladder.", "A twist makes urine collect against the skin, and the sheath comes off.", SHA),
 (True, "<strong>Check within 30 minutes</strong>, then at least every shift: colour, swelling, pain and flow. If the penis is swollen, cold, firm or painful, or is darker, paler, purple or grey compared with before, <strong>take the sheath off at once</strong>.", "Early swelling can be reversed. Lost blood flow is an emergency. On dark skin, a colour change may be hard to see, so rely on touch and pain too.", "European Association of Urology Nurses (2016); " + SHA),
 (False, "Remove the sheath, wash, and look at the skin at each change. Complete the after-care routine (Section 1.1), and chart the time of the next change.", "Damage can hide under the sheath.", SHA),
]) + '''
<h2 id="{ID}-female">Steps: external device for a client with a vulva</h2>
<p>These soft, curved devices rest between the labia. Low, steady suction draws the urine away through tubing (<a href="#fig-wick">{{ref:wick}}</a>). The steps below are for a common type. Other products use a pouch with adhesive.</p>
{{fig:wick}}
''' + steps("Table 9.24 Applying an external urine device to a vulva (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Check that the client is <strong>not</strong> in retention. Scan the bladder if you are not sure.", "The device does not empty the bladder, and it can hide retention.", BD),
 (True, "Show the client the device, explain where it goes, and ask for consent.", "Consent is needed for each part of care.", "CNO ({y:consent})"),
 (False, "With gloves on, give perineal care and dry well. Do not apply barrier cream where the device rests.", "Cream blocks the suction.", BD),
 (True, "Look at the labia, the groin, the perineum and between the buttocks. <strong>If the skin is broken or sore, do not apply the device.</strong>", "The firm device and its suction can injure skin, and make damaged skin worse.", BD + "; Pryor et al. (2024)"),
 (False, "Take off your gloves, clean your hands, and put on clean gloves. Connect the device to the suction tubing and canister. Turn on the suction to the <strong>lowest setting that works</strong>, within the maker's range.", "High suction can damage the skin.", "Pryor et al. (2024); agency policy"),
 (True, "Separate the legs, buttocks and labia. Place the <strong>soft side against the body</strong>: the lower end tucked between the buttocks, and the top level with the pubic bone. <strong>Never put it into the vagina or anus.</strong>", "Good contact prevents leaks. Placed inside, it can cause serious injury.", BD),
 (False, "Bring the legs together. Check that urine is drawn away, and that the client is comfortable.", "The legs hold it in place.", SNP),
 (True, "Check the position, the suction and the skin at least every 2 to 3 hours, and after each turn. Take the device off before using a bedpan or getting up.", "It moves when the client moves. Pressure and suction can injure skin that the client may not feel.", BD + "; Pryor et al. (2024); agency policy for how often"),
 (False, "To remove it, separate the labia and lift the device <strong>straight out</strong>, with the suction still on. Do not drag it. Give perineal care, and look at the skin.", "Dragging tears the skin. Suction stops urine from running back.", BD),
 (False, "Replace it as the maker directs, and at once if it is soiled with stool or blood. Measure the urine in the canister, and complete the after-care routine (Section 1.1).", "Stool or blood blocks the device, and irritates the skin.", BD),
]) + '''<p class="small">Source note: No Ontario or Canadian source that could be opened was found in December 2026 for placing this device (step 7). The maker's directions are cited instead.</p>
<h2 id="{ID}-evidence">What is the evidence?</h2>
<ul>
<li><strong>Sheath:</strong> in a trial of 75 men in hospital, those without dementia who had an indwelling catheter were almost 5 times as likely to have bacteria in the urine, an infection with symptoms, or to die, as those who had a sheath. The men also found the sheath more comfortable (Saint et al., 2006).</li>
<li><strong>External device for a vulva:</strong> a review found that hospitals used indwelling catheters less after these devices came in (rate ratio 0.86, 95% confidence interval 0.76 to 0.97). The drop in infections was not statistically significant. Three studies reported redness or skin breakdown (Pryor et al., 2024).</li>
<li><strong>Neither device replaces toileting.</strong> Keep offering the toilet, and keep the client moving.</li>
</ul>
''' + box("life", "External devices at different ages", '''<ul>
<li><strong>Infants:</strong> a stick-on urine bag may be used to collect a specimen (Chapter 11).</li>
<li><strong>Older adults:</strong> thin skin tears when adhesive is removed. Use a silicone product if there is one.</li>
<li><strong>Clients with diabetes or a spinal cord injury:</strong> they may not feel a sheath that is too tight. Check more often. In a client with an injury at T6 or above, a tight sheath or strap can trigger autonomic dysreflexia (Section 9.7).</li>
<li><strong>Clients with dementia:</strong> a device that pulls or feels strange may cause distress. Toileting and pads may be kinder.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: swelling, colour change, coldness or pain in the penis, or a sheath that you cannot remove. Report the same day: broken skin, a rash, bleeding, repeated leaks, no urine, or a client who no longer wants the device. Do not take a urine specimen from an external catheter bag.</p>
''' + sbar("\"This is Orla Finnegan, RPN at Maple Court, about Arthur Whitlock, date of birth December 8, 1941. His penis is swollen from a sheath catheter.\"",
 "\"He has a spinal cord injury and little feeling there. The sheath went on at 0600. Tape was wrapped in a full ring around it.\"",
 "\"I took the tape and sheath off at 0815. The skin is purple and swollen, with a groove where the tape was. The tip is cool. His blood pressure is his usual.\"",
 "\"I need you to see him now, or I will send him to Emergency. I am checking the colour every 5 minutes.\"") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-09-21 2105. External sheath catheter applied for night use at client's request. No latex or adhesive allergy. Measured with guide, medium, silicone. Skin clean, dry, intact; foreskin in normal position. 3 cm space at tip. Connected to night bag. 2135: skin warm, usual colour, no swelling or pain, draining clear yellow urine. Change due 2026-09-22 2100. ——— P. Zielinski, PN student")
