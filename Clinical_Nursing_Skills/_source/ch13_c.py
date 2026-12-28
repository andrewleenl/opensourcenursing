from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
DM = "Doyle &amp; McCutcheon (2015)"
FIT = "Berard et al. (2020)"
CIG = "PHAC (2026b)"
PIDAC = "PIDAC (2026)"
MED = "CNO ({y:medication})"
TB = "Campbell et al. (2022)"
LOV = "Sanofi-aventis Canada (2021b)"
LAN = "Sanofi-aventis Canada (2021a)"
NOVO = "Novo Nordisk Canada (2024)"
NSH = "Nova Scotia Health Pharmacy &amp; IWK Drug Information Service (2024)"
NEEDLE = "O. Reg. 474/07"

PEN = skill_open(
 '<p>An <strong>insulin pen</strong> holds a cartridge of insulin. You dial the dose in units (<a href="#fig-delivery_devices">{{ref:delivery_devices}}</a> and <a href="#fig-pen_labelled">{{ref:pen_labelled}}</a>). Pens are easy to carry and to read, so many people with diabetes use one. In hospital, the nurse gives insulin by pen. The nurse also teaches the client to use it safely at home.</p>',
 "one pen, one client", '''<p>RNs and RPNs both give insulin by pen. A pen is labelled for one client. <strong>Never use it for anyone else, even with a new needle.</strong> Blood can flow back into the cartridge (Berard et al., 2020). In hospital, use a safety pen needle, so that you never need to recap.</p>''',
 ["Order and MAR, with the current blood glucose and the meal plan", "The client's own labelled insulin pen", "New safety pen needle. A 4 mm needle suits adults and children (<a href=\"#fig-pen_needles\">{{ref:pen_needles}}</a>). Some hospitals stock 5 mm safety needles", "Alcohol swab", "Sharps container"]) + '''
{{fig:delivery_devices}}
{{fig:pen_labelled}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 13.8 Giving insulin with a pen (★ critical step)", [
 (True, "Check the order, the glucose and the type of insulin. For mealtime insulin, find out when the meal will come.", "Mealtime insulin without a meal can make the glucose fall too low. Long-acting insulin is needed even when the client is fasting.", FIT + "; " + LAN + "; Alberta Health Services (2019)"),
 (True, "<strong>Check that the pen has this client's name and holds the insulin ordered.</strong>", "Fast and long-acting insulins are both clear, and mix-ups have been reported.", FIT + "; " + LAN),
 (True, "Check the expiry date, the date first used, and the look.", "Most open insulin is thrown out after 28 days. Some products last up to 56.", FIT + "; " + LAN),
 (False, "For cloudy insulin (<a href=\"#fig-mixed_unmixed\">{{ref:mixed_unmixed}}</a>), roll the pen 10 times and tip it 10 times, until it is evenly milky (<a href='#fig-mix_pen'>{{ref:mix_pen}}</a>). Do not shake it.", "Settled insulin gives the wrong dose.", FIT),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Confirm two identifiers</strong> against the MAR, ask about allergies, and do the <strong>third check</strong>: the label on the pen against the MAR.", "Nothing later will show that the dose went to someone else.", "Accreditation Canada (2020), for two identifiers; Section 12.1"),
 (False, "Choose a site in the area that is due. Look at it and feel it. Stay away from lumps, scars and bruises, and 2 to 3 cm from the navel. Do not inject through clothes.", "Lumps from repeated injections (<strong>lipohypertrophy</strong>) take up insulin in an uneven way.", FIT),
 (False, "Clean your hands. Put on gloves if your risk assessment or policy calls for them.", "You have just touched the client and the bed. This is Moment 2.", "Section 1.1"),
 (False, "Wipe the rubber seal with alcohol. Let it dry. Attach a <strong>new</strong> pen needle, and take off its caps.", "A used needle is blunt and not sterile.", FIT),
 (True, "<strong>Prime the pen.</strong> Dial 2 units, or the amount in the pen's instructions. Hold it needle up, tap it, and press the button.", "Priming clears the air, and proves that the pen works.", FIT),
 (True, "Repeat until insulin flows from the tip.", "If you skip it, the client may get air and no insulin.", FIT),
 (True, "<strong>Dial the ordered dose, and read it in the dose window.</strong> Get an independent double check if agency policy asks for one.", "No one can check the dose after the button is pressed.", "ISMP Canada (2005); " + FIT),
 (False, "Clean the site with alcohol if your agency asks for it, and let it dry. At home, clean skin is enough.", "Infections spread more easily in hospital.", FIT),
 (False, "Push the needle straight in, at 90°. With a 4 mm needle, most people need no skin lift. Lift the skin for a child aged 2 to 6, and for a very lean adult.", "A short needle reaches the fat layer in almost everyone. In a muscle, insulin acts in an uneven way, and can cause severe low blood glucose.", FIT),
 (False, "Press the button all the way down. Keep it down, and <strong>count slowly to 10</strong>. Count longer for a large dose.", "If you take the needle out too soon, insulin leaks out.", FIT),
 (False, "Take the needle out. Do not rub the site. Check that the window shows 0.", "If it does not show 0, part of the dose is still in the pen. Note the number. Change the cartridge, put on a new needle, and prime the pen. Then dial and give only the units that were left.", FIT),
 (True, "<strong>Set off the safety device, and put the needle in the sharps container right away.</strong> Never recap, and never store the pen with a needle on.", "A needle left on can stab someone. It also lets air and insulin pass in and out of the cartridge.", NEEDLE + "; " + FIT),
 (False, "After mealtime insulin, make sure that the client eats. Watch for low blood glucose while the insulin is at its peak. Complete your after-care routine (Section 1.1), and chart.", "Regular insulin usually peaks about 2 to 3 hours after the injection, but sources range from 1.5 to 5 hours. NPH peaks at about 5 to 8 hours (range 4 to 12). Most rapid-acting insulin peaks at 1 to 2 hours.", NOVO + "; " + NSH)]) + '''
{{fig:pen_needles}}
{{fig:mix_pen}}
{{fig:mixed_unmixed}}
''' + box("safety", "three dangers with pens in hospital", '''<ul>
<li><strong>Never draw insulin out of a pen with a syringe.</strong> Some pens hold 200, 300, 500 or 700 units in each mL. Insulin syringes are marked for 100 units/mL, so the dose could be two to seven times too high. Concentrated insulin is given only with its own pen (Berard et al., 2020).</li>
<li><strong>Take care with a skin lift.</strong> The needle can go through the fold and into your finger. For hospitals, FIT Canada prefers a short safety needle (5 mm) with no lift (Berard et al., 2020).</li>
<li><strong>One long-acting insulin is weekly.</strong> Insulin icodec (Awiqli, 700 units/mL) is given <strong>once a week</strong>, never once a day. Its effect is strongest on days 2 to 4, so low glucose can come days after the dose (Novo Nordisk Canada, 2025). Before you give any long-acting insulin, check the name, how often it is ordered, and the date of the last dose. If a client on icodec also has a daily long-acting insulin ordered, stop and call.</li></ul>''') + box("teach", "pen technique at home", '''<p>In a Canadian study of adults who use pens, everyone made at least one error. Common ones were pressing too hard, using too small an area, taking the needle out too soon, reusing needles, and injecting into lumps (Bari et al., 2020). Watch the client give a dose. Then teach what is missing:</p>
<ul>
<li>Use a new needle every time. Never share a pen. Put the used needle in a sharps container, never in the garbage. Pharmacies give the containers free (Section 2.8).</li>
<li>Count to 10 before you take the needle out.</li>
<li>Stay in one area, such as the abdomen. Move each injection 1 to 2 cm from the last one, about a finger's width. Move to a new quarter of the area each week.</li>
<li>Feel for lumps. Tell the diabetes team if you find one. Insulin works better in healthy skin, so the dose may need to come down when you move.</li>
<li>Keep unopened pens in the fridge, at 2 °C to 8 °C. Keep the pen in use at room temperature, below 30 °C. Throw it out when the label says, often after 28 days. Never freeze insulin.</li>
</ul>''') + box("life", "children, pregnancy and older adults", '''<ul>
<li><strong>Children:</strong> use a 4 mm needle. Children aged 2 to 6 need a skin lift (Berard et al., 2020).</li>
<li><strong>Pregnancy:</strong> the abdomen is the first choice. In the third trimester, use the sides of the abdomen, where the skin is not tight (Berard et al., 2020).</li>
<li><strong>Older adults:</strong> check that they can see the dose window, press the button fully, and remember the last dose. A magnifier, or a pen with larger numbers, can help.</li>
</ul>''') + '''
<h2 id="{ID}-pump">When the client has an insulin pump</h2>
<p>An insulin pump gives rapid-acting insulin under the skin all day and night, through a small tube or a pod that sticks to the skin. The client has no long-acting insulin to fall back on. If the pump stops, ketoacidosis can start within 2 to 4 hours (Alberta Health Services [AHS], 2021). <strong>Never stop, disconnect or remove a pump until there is an order for other insulin.</strong> The client needs that insulin within 2 hours (AHS, 2021). The one exception is severe low blood glucose, described below.</p>
<p>A client who is well enough may keep running their own pump in hospital, if the prescriber agrees and the agency allows it (Malcolm et al., 2018). The client runs the pump. You check that it is safe to continue. These points come from Alberta's forms (AHS, 2017), so follow your own agency's policy:</p>
<ul>
<li><strong>On admission,</strong> tell the prescriber about the pump. Ask for orders that say who runs it, and what insulin to give if it stops.</li>
<li><strong>Every shift,</strong> ask yourself whether the client is alert and able to work the pump. Look at the site for redness, swelling, leaking or a loose set. The client usually changes the set every 2 to 3 days.</li>
<li><strong>Test with the hospital's meter,</strong> at least before meals and at bedtime, even if the client wears a sensor.</li>
<li><strong>Above 14 mmol/L, test for ketones,</strong> and tell the prescriber. If ketones are present, insulin may not be getting in. The usual order is insulin by pen or syringe, and a new set at a new site.</li>
<li><strong>Before an X-ray, CT, MRI or an anesthetic,</strong> ask the prescriber and the department for the plan. The pump may have to come off, and the 2-hour limit still applies.</li>
<li><strong>Chart</strong> the insulin that the client gives with the pump, as your agency asks. Many use a log that the client fills in and the nurse signs.</li>
</ul>
<p><strong>Call the prescriber at once</strong> if the client becomes confused or drowsy, if the pump alarms and the client cannot fix it, or if the client is vomiting or has ketones. Treat low glucose in the usual way (Section 19.7). If it is severe, get emergency help, and suspend the pump as your agency's protocol says. Alberta's guide keeps it suspended until the glucose is above 6.0 mmol/L (AHS, 2021).</p>
<h2 id="{ID}-report">What to report</h2>
<ul>
<li><strong>Right away:</strong> a glucose below 3.9 mmol/L (many agencies use below 4.0), or signs of low glucose such as sweating, shaking or confusion. Treat first, then call (Section 11.1).</li>
<li><strong>Right away:</strong> the wrong insulin, the wrong dose, or a pen that was used for another client. Anyone who got insulin from a shared pen needs follow-up for infections carried by blood.</li>
<li><strong>The same shift:</strong> insulin that leaked from the site, a client who did not eat, or lumps at the sites.</li></ul>
''' + sbar("Mr. Petrov in room 220 got rapid-acting insulin 8 units at 1705. He has eaten only a few bites, and he feels sick to his stomach.",
 "He has type 1 diabetes. His glucose was 7.1 mmol/L before supper. He had knee surgery yesterday.",
 "It is now 1730. His glucose is 5.2 mmol/L, and he is alert. I am worried that it will fall, because the insulin has not peaked yet.",
 "He is sipping juice now. May I have an order for his nausea? I will check his glucose every 15 minutes. What do you want me to do if he cannot keep the juice down?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-12-02 1715 Capillary glucose 9.6 mmol/L. Supper tray at bedside. Insulin aspart 6 units given subcut by pen, right upper abdomen. Independent double check by M. Roy, RN, and D. Pham, RPN. No lumps at site. 1745 Ate all of supper. ——— Mei Lin Zhao, PN student")

TST = skill_open(
 '<p>An intradermal injection puts a tiny volume into the <strong>dermis</strong>, just under the surface of the skin. It is absorbed slowly, and a reaction is easy to see. Nurses use it most for the <strong>tuberculin skin test (TST)</strong>, also called the Mantoux test. The TST looks for tuberculosis (TB) infection. If a person\'s body has met TB bacteria, a firm raised area, called <strong>induration</strong>, forms within 48 to 72 hours (Campbell et al., 2022).</p>{{fig:tst_placing}}',
 "placing and reading a TST", '''<p>Placing a TST is an injection, so you need an order or a directive. Reading it is an assessment. A health care provider who is trained to read the test must do it. Clients do not read their own tests (Campbell et al., 2022). The prescriber or public health decides what the number means for this client.</p>''',
 ["Order or directive", "Tuberculin (Tubersol, 5 tuberculin units in 0.1 mL)", "1 mL tuberculin syringe, with a 26 or 27 gauge needle, 0.6 to 1.3 cm long", "Alcohol swab", "Gauze", "For reading: a caliper or ruler marked in millimetres, and a ballpoint pen", "Sharps container", "Epinephrine and the anaphylaxis kit nearby"]) + '''
<h2 id="{ID}-steps">Steps: placing the test</h2>
''' + steps("Table 13.9 Placing a tuberculin skin test (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Ask about reasons not to give a TST:</strong> a past severe reaction with blisters, TB disease or full TB treatment in the past, large burns or eczema at the site, a major viral infection now, or a live vaccine in the past 4 weeks.", "The test can injure the skin of a person who blistered before. The other reasons can give a false result. Pregnancy, a cold, a past BCG vaccine and non-live vaccines are <em>not</em> reasons to wait. A TST can be placed before a live vaccine, or on the same day at a different site.", TB),
 (False, "Make sure that the client can come back in 48 to 72 hours.", "A test that no one reads is wasted. If the client may not return, ask about a blood test for TB instead.", TB),
 (False, "Check the tuberculin: the strength, the expiry date, and the date opened. It is good for <strong>one month</strong> after opening, kept cold and dark.", "Old tuberculin is weaker.", TB),
 (False, "Draw up a little more than 0.1 mL beside the client, just before you use it. Push out the air and one drop. Check that <strong>exactly 0.1 mL</strong> is left.", "The test is standard only at this dose.", TB),
 (True, "<strong>Confirm two identifiers</strong> against the order, ask about allergies, and do the <strong>third check</strong>: the label on the vial against the order.", "Nothing later will show that the dose went to someone else.", "Accreditation Canada (2020), for two identifiers; Section 12.1"),
 (False, "Choose the inner forearm, about 10 cm below the elbow. Use the arm that the client uses less. Avoid veins, scrapes, swelling and scars (<a href='#fig-tst_drawing'>{{ref:tst_drawing}}</a>).", "A clear site is easy to read.", TB),
 (False, "Clean your hands. Put on gloves if your risk assessment or policy calls for them.", "You have just touched the client and the bed. This is Moment 2.", "Section 1.1"),
 (False, "Clean the skin with alcohol, and let it dry. Do not use a numbing cream.", "Numbing cream can cause swelling that looks like a reaction.", TB),
 (False, "Take the cap straight off the needle. Stretch the skin. With the <strong>bevel up</strong>, slide the needle in at 5° to 15° (see <a href=\"#fig-id_injection\">{{ref:id_injection}}</a>), until the bevel is just covered. Inject slowly. Do not aspirate.", "A steeper angle puts the fluid too deep.", TB + "; " + CIG),
 (True, "<strong>Look for a pale wheal, 6 to 10 mm wide</strong> (<a href='#fig-tst_placing'>{{ref:tst_placing}}</a>). If there is none, do the test again right away, on the other arm or at least 5 cm away.", "No wheal means that the dose leaked or went too deep. A person with TB infection could be told that they are clear.", TB),
 (True, "<strong>Set off the safety device, and put the syringe in the sharps container at once.</strong> Never recap.", "A used needle can infect you or a colleague.", NEEDLE + "; " + PIDAC),
 (False, "Dab a drop of blood with gauze. Do not cover or rub the site.", "Rubbing and bandages can irritate the skin.", TB),
 (False, "Ask the client to stay for at least 15 minutes. Tell them not to scratch, and that a shower is fine. Book the reading. Complete your after-care routine (Section 1.1), and chart the lot number.", "Anaphylaxis is very rare, less than 1 in a million, but it can happen.", TB)]) + '''
{{fig:id_injection}}
{{fig:tst_drawing}}
<h2 id="{ID}-reading">Steps: reading the test</h2>
''' + steps("Table 13.10 Reading a tuberculin skin test (★ critical step)", [
 (False, "Check that it has been <strong>48 to 72 hours</strong>. If it is too late, place a new test at a site that does not overlap the first.", "Earlier or later readings cannot be trusted.", TB),
 (False, "Rest the forearm on a firm surface, with the elbow slightly bent. Use good light.", "A relaxed arm makes the edge easier to feel.", TB),
 (False, "Feel for a firm, raised area with your fingertips. Move a ballpoint pen toward it at 45° from each side. Stop where the pen stops. This leaves a mark at each edge.", "The pen catches on the edge of the firm area.", TB),
 (True, "<strong>Measure only the firm area, straight across the forearm,</strong> in millimetres (<a href='#fig-tst_reading'>{{ref:tst_reading}}</a>). Do not measure along the arm. Do not measure the redness.", "Redness is not a reaction to TB. Measuring it can lead to months of treatment that the client does not need.", TB),
 (True, "<strong>Chart the number of millimetres.</strong> If nothing is firm, write \"0 mm\". Do not write only \"positive\" or \"negative\".", "The same number can be positive for one person and negative for another. The prescriber needs the number.", TB),
 (True, "Do not round to 5 or 10. Between two marks, use the smaller number.", "The exact number decides how the result is read.", TB),
 (False, "Note any blisters.", "A client who blisters should not have the test again.", TB),
 (False, "Give the client a written copy of the result. Send the result to the prescriber or public health, as agency policy says.", "A clear record can save the client from a repeat test.", TB)]) + '''
{{fig:tst_reading}}
''' + box("canada", "two-step testing", '''<p>Some people will be tested again and again, such as nurses and nursing students. They have a <strong>two-step TST</strong> once. The second test is placed 1 to 4 weeks after the first, and each one is read at 48 to 72 hours.</p>
<p>Why? The body's memory of TB, or of the BCG vaccine, can fade. The first test wakes it up. Without a second test now, next year's larger reaction would look like a new infection. After a two-step test, later tests are a single step (Campbell et al., 2022).</p>''') + box("rn", "what the number means", '''<p>Your reading starts a decision. These cut-offs come from the Canadian standard (Campbell et al., 2022):</p>
<ul>
<li><strong>5 mm or more</strong> counts for people who are most at risk. They include people living with HIV, recent contacts of a person with TB (past 2 years), people with scars of old TB on a chest X-ray, people who will have a transplant or take drugs that weaken the immune system, and people with stage 4 or 5 kidney disease.</li>
<li><strong>10 mm or more</strong> counts for everyone else.</li></ul>
<p>Three traps:</p>
<ul>
<li><strong>A positive test is not TB disease.</strong> It means that the person may be infected. TB disease must be ruled out first. Ask about cough, fever, night sweats and weight loss. If a client has these, offer a mask, and think about airborne precautions before you think about the TST (Section 2.7). Never put a mask on a child under 2, or on anyone who cannot take it off without help (PHO, 2026).</li>
<li><strong>A negative test does not rule out TB.</strong> People with a weak immune system may not react.</li>
<li><strong>BCG vaccine.</strong> If it was given in the first year of life, ignore it in anyone aged 10 or older. If it was given later, it can cause a positive test. For these people, a blood test (an interferon-gamma release assay) is preferred.</li></ul>
<p>Ask every client the same questions, in the same way: where they were born, where they have lived, and which vaccines they have had. The answers change which test is best. They are not a judgment about the person.</p>''') + box("life", "children, pregnancy and older adults", '''<ul>
<li><strong>Children:</strong> the dose, the site and the reading are the same. Hold the arm still, with a parent's help. For a child aged 2 to 9 who had BCG, the blood test is preferred (Campbell et al., 2022).</li>
<li><strong>Pregnancy and breastfeeding:</strong> a TST may be given (Campbell et al., 2022).</li>
<li><strong>Older adults:</strong> thin skin tears, so stretch it gently. The body's memory of TB may have faded, so a first test can be falsely negative.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li><strong>At once:</strong> trouble breathing, swelling of the face, or hives after the test. Treat it as anaphylaxis (Section 19.5).</li>
<li><strong>Right away:</strong> a cough for weeks, fever, night sweats or weight loss, whatever the test shows.</li>
<li><strong>The same day:</strong> a reading of 5 mm or more, or blisters at the site.</li>
<li><strong>The same day:</strong> a test that was not valid: no wheal, the wrong dose, or a missed reading.</li></ul>
''' + sbar("I read Ms. Haddad's TST at 50 hours. It is 12 mm of induration, with no blisters.",
 "She is 24, and is starting a nursing program. This is the first step of a two-step test. She had BCG as a baby.",
 "She feels well. She has no cough, fever, night sweats or weight loss. She knows of no contact with TB.",
 "Can you see her this week for an assessment and a chest X-ray? Should I cancel the second step?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("Placement: 2027-01-12 1030. Tubersol 5 TU/0.1 mL, lot 123ABC, expiry 2027-09, opened 2027-01-04. Given ID, left inner forearm, 10 cm below elbow. 8 mm wheal. No reaction at 15 min. To return 2027-01-14 or 2027-01-15 for reading. ——— Amara Osei, BScN student") + doc("Reading: 2027-01-14 1100 (48 h). Left forearm: induration 0 mm. No blisters. Written result given to client. ——— Amara Osei, BScN student")

SC = skill_open(
 '<p>A <strong>subcutaneous injection</strong> puts medication into the fat under the skin. It is absorbed slowly and steadily. Nurses use it for insulin (Sections 13.4 and 13.5), for blood thinners such as heparin and the low molecular weight heparins (LMWHs) enoxaparin and dalteparin, for some vaccines, and for many other drugs. Volumes are small, usually 1 mL or less (Doyle &amp; McCutcheon, 2015).</p>{{fig:pinch}}',
 "subcutaneous injections", '''<p>RNs and RPNs both give subcutaneous injections with an order. Blood thinners and insulin are high-alert medications, so check your agency's rule on double checks. Consult the RN or the prescriber if the client is bleeding, or if a lab result is outside the range in the order.</p>''',
 ["Order and MAR, with recent lab results for a blood thinner", "Medication: a sealed, prefilled syringe (<a href=\"#fig-lmwh\">{{ref:lmwh}}</a>), or the labelled syringe that you prepared", "Needle: as supplied on a prefilled syringe, 4 to 6 mm for insulin, or 25 gauge and 1.6 cm (5/8 inch) for vaccines", "Alcohol swab and gauze", "Sharps container", "For a vaccine, or the first dose of a drug that can cause anaphylaxis: epinephrine and the anaphylaxis kit nearby (Section 19.5)"]) + '''
<h2 id="{ID}-sites">Sites and angles</h2>
<p>You can use the abdomen, the front and outer thighs, the back of the upper arms, and the upper buttocks (<a href="#fig-sc_sites">{{ref:sc_sites}}</a>). Each drug has its own best sites:</p>
<ul>
<li><strong>Insulin:</strong> the abdomen absorbs it fastest and is easy to reach. Move around within one area. Stay 2 to 3 cm from the navel. With an 8 mm syringe needle, always lift the skin. Go in at 90°, or at 45° for a lean client. Do not use a needle of 12 mm or longer (Berard et al., 2020).</li>
<li><strong>LMWH:</strong> use the lower abdomen, toward the sides, at least 5 cm from the navel. Change sides each time (Sanofi-aventis Canada, 2021b).</li>
<li><strong>Vaccines:</strong> use the back of the upper arm from age 1, and the outer thigh for infants under 1 (PHAC, 2026b) (<a href="#fig-sc_iac">{{ref:sc_iac}}</a>).</li>
</ul>
<p>Short needles of 4 to 6 mm go in at 90°. Use 45°, or a skin lift, when a longer needle or a lean client could let the needle reach muscle (Berard et al., 2020) (<a href="#fig-sc_angles">{{ref:sc_angles}}</a> and <a href="#fig-pinch">{{ref:pinch}}</a>). Subcutaneous vaccines go in at 45° (PHAC, 2026b).</p>
{{fig:sc_sites}}
{{fig:sc_iac}}
{{fig:sc_angles}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 13.11 Giving a subcutaneous injection (★ critical step)", [
 (True, "For a blood thinner, check the platelet count and the kidney function. Hold the dose and call if platelets are below 100 × 10<sup>9</sup>/L or falling fast, or if creatinine clearance is below 30 mL/min and the dose has not been changed for it.", "A falling platelet count can mean a dangerous reaction to heparin. Weak kidneys let the drug build up.", LOV),
 (False, "Prepare and label the dose (Sections 13.1 to 13.4), or take out the sealed, prefilled syringe. Do the first two checks, and take it to the client.", "The dose is ready before you uncover the client.", "Section 12.1"),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Confirm two identifiers</strong> against the MAR, ask about allergies, and do the <strong>third check</strong>: your label against the MAR.", "Nothing later will show that the dose went to someone else.", "Accreditation Canada (2020), for two identifiers; Section 12.1"),
 (True, "For a blood thinner, <strong>look for bleeding</strong>: gums, urine, stool, bruises, wounds and drains.", "A dose given to a client who is bleeding can be fatal.", LOV),
 (True, "For heparin or an LMWH, ask if the client has ever reacted to heparin. If so, hold the dose and call.", "A past reaction to heparin can come back.", LOV),
 (False, "Choose a site, and look at it. Avoid bruises, lumps, scars, rashes and broken skin. Use the next site in the rotation. If you can, avoid a limb with lymphedema, lymph node surgery in the armpit, or a dialysis fistula.", "Damaged skin absorbs unevenly, and it hurts.", FIT + "; " + CIG + ", for the limb"),
 (False, "Help the client to sit or lie down, with the site bare and relaxed.", "Relaxed skin is easier to lift.", LOV),
 (False, "Clean your hands. Put on gloves if your risk assessment or policy calls for them.", "You have just touched the client and the bed. This is Moment 2.", "Section 1.1"),
 (False, "Clean the site with alcohol, and let it dry. Do not rub hard.", "Wet alcohol stings.", CIG + "; " + LOV),
 (False, "Take the cap straight off the needle. <strong>Prefilled enoxaparin, 30 or 40 mg: leave the air bubble in.</strong> With a larger, marked syringe, push out the bubble and the extra drug only when you need to adjust the dose.", "If you push out the bubble, you lose drug too.", LOV),
 (True, "For an LMWH, <strong>lift a fold of skin and fat, and hold it until the injection is done</strong>. Put the whole needle in, at 90°. For other drugs, choose the angle and the lift by the needle and the client (<a href=\"#fig-sc_bcit\">{{ref:sc_bcit}}</a>).", "The needle must end in fat. Enoxaparin must never go into a muscle.", LOV),
 (False, "Push the plunger slowly, all the way down. Do not aspirate. Keep the syringe still.", "A needle that moves tears small vessels, and leaves a bruise.", LOV + "; " + DM),
 (False, "Take the needle out at the same angle. Let go of the fold. Press lightly with gauze for several seconds. <strong>Do not rub.</strong>", "Rubbing can make a bruise larger.", LOV + "; " + DM),
 (True, "Point the needle away from everyone. <strong>Set off the safety device, and put the syringe in the sharps container at once.</strong> Never recap.", "A used needle can infect you or a colleague.", NEEDLE + "; " + PIDAC),
 (False, "Watch the site, and watch for bleeding or low glucose. Complete your after-care routine (Section 1.1), and chart the site.", "Trouble that is seen early is easier to treat.", MED)]) + '''
{{fig:sc_bcit}}
{{fig:lmwh}}
<h2 id="{ID}-heparin">Heparin: read the strength first</h2>
<p>Unfractionated heparin is older than the LMWHs, and hospitals still use it. The usual dose to prevent a clot is 5,000 units under the skin every 8 to 12 hours (Pfizer Canada, 2015). The steps in Table 13.11 are the same. The extra danger is the strength.</p>
<ul>
<li><strong>The same 5,000 units can be three different volumes.</strong> It is 5 mL from a vial of 1,000 units/mL, 1 mL from 5,000 units/mL, and 0.5 mL from 10,000 units/mL. The vials can look alike. Read the units in each mL, and work out the volume every time.</li>
<li><strong>A mix-up can kill.</strong> Infants and children have died after a vial for injection was taken for a vial of catheter lock flush (Pfizer Canada, 2015). An adult in Canada was given 10,000 units/mL in a central line instead of 1,000 units/mL, bled, and died weeks later of complications (ISMP Canada, 2004).</li>
<li><strong>Use a single-dose syringe if your agency has one</strong>, such as 5,000 units in 0.5 mL (Fresenius Kabi Canada, 2021). It leaves nothing to measure. Get an independent double check if your policy asks for one (Section 12.2).</li>
<li><strong>Inject deep into the fat of the abdomen, and never into a muscle.</strong> Use a different site each time (Pfizer Canada, 2015).</li>
<li><strong>Heparin and an LMWH do not replace each other unit for unit</strong> (Sanofi-aventis Canada, 2021b). If the MAR shows both, stop, and call the prescriber before you give either one.</li>
</ul>
''' + box("deeper", "does a slow injection bruise less?", '''<p>A Cochrane review compared slow and fast injections of heparin under the skin. The slow ones may cause smaller bruises, and slightly less pain two days later. The evidence is weak (Mohammady et al., 2021). Going slowly is safe, so it is a fair choice for a client who bruises badly.</p>''') + box("rn", "complications of low molecular weight heparin", '''<p>The needle takes a few seconds. The RN's work is to ask whether this client should have the dose at all.</p>
<ul>
<li><strong>Heparin-induced thrombocytopenia (HIT).</strong> The immune system attacks platelets, and the blood clots <em>more</em>, not less. It usually starts 5 to 14 days after the first dose. It can start within hours if the client had heparin in the past 30 days (Cuker et al., 2018). Compare today's platelet count with the one before treatment. If it has dropped, or if a new clot forms, hold the dose and call right away. A client who had HIT in the past 100 days, or who still has the antibodies, must not get enoxaparin. The antibodies can last for years, so for any past HIT, hold the dose and call the prescriber (Sanofi-aventis Canada, 2021b).</li>
<li><strong>How often to check platelets?</strong> Sources differ. The monograph says before treatment, then twice a week. An American guideline does not advise routine checks when the risk is low, such as in a medical client on an LMWH (Cuker et al., 2018). Follow the order and agency policy.</li>
<li><strong>Kidneys.</strong> When creatinine clearance is below 30 mL/min, the drug builds up, and the dose must be changed (Sanofi-aventis Canada, 2021b). Look at the trend in creatinine after surgery, not only the first value.</li>
<li><strong>Epidural or spinal catheter.</strong> Bleeding around the spinal cord can paralyze for life. Ask anesthesia about timing before any dose, and before the catheter comes out. New back pain, numb or weak legs, or loss of bladder or bowel control is an emergency (Sanofi-aventis Canada, 2021b).</li>
<li><strong>The aPTT will not warn you.</strong> At usual doses, an LMWH hardly changes it. Anti-Xa is the test, if one is needed. Products are not swapped unit for unit (Sanofi-aventis Canada, 2021b).</li></ul>''') + box("judge", "bruising after a blood thinner", '''<p>A small bruise at the site is common. Bleeding anywhere else is not. Ask yourself three questions. Is this bruise growing? Is there a bruise where no one put a needle? Is the client pale, dizzy, or more tired than yesterday? One yes is enough to hold the next dose and call.</p>''') + box("life", "children, pregnancy and older adults", '''<ul>
<li><strong>Infants and children:</strong> fat is thin. Use the shortest needle that suits the drug, and lift the skin. For a subcutaneous vaccine under age 1, use the outer thigh (PHAC, 2026b).</li>
<li><strong>Pregnancy:</strong> a client who takes an LMWH must tell the team before any epidural. Teach them to call at the first sign of labour, and to ask about the next dose.</li>
<li><strong>Older adults:</strong> kidneys weaken with age, so the risk of bleeding is higher. Check the creatinine clearance and the body weight. Thin skin bruises easily, so use a light touch.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Hold the blood thinner, and report right away:</p>
<ul><li>blood in the urine or stool, black stool, or vomit that looks like coffee grounds</li>
<li>a nosebleed that does not stop, or a bruise that is large or growing</li>
<li>a sudden headache, confusion, weakness, or numb legs</li>
<li>a platelet count below 100 × 10<sup>9</sup>/L, or one that is falling fast</li>
<li>a fall, or a plan for surgery or a spinal needle today.</li></ul>
''' + sbar("Mr. Aydin in room 305 has a falling platelet count. I have held his enoxaparin 40 mg, which is due at 0900.",
 "He is 66. He had a hip replacement 7 days ago, and has had enoxaparin every day since.",
 "His platelets were 240 before surgery and 198 on day 4. They are 92 today. His left calf is swollen and sore, which is new. He has no bleeding. Blood pressure 132/80, pulse 88.",
 "I am worried about heparin-induced thrombocytopenia, and a clot. Can you see him now? Should I stop all heparin, flushes too, and send more blood tests?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-10-19 0900 Enoxaparin 40 mg subcut given, left lower abdomen, 6 cm from umbilicus. Skin fold held throughout. Bruise on right abdomen from yesterday's dose, 2 cm, not larger. No other bleeding. Platelets 212 × 10<sup>9</sup>/L and creatinine 70 µmol/L this morning. ——— Noah Whitford, PN student")

IM = skill_open(
 '<p>An <strong>intramuscular (IM) injection</strong> puts medication into muscle. Muscle has a rich blood supply, so it absorbs faster than fat, and it holds more volume. Nurses use this route for most vaccines, vitamin B12, long-acting antipsychotics, some antibiotics, and epinephrine in anaphylaxis. The needle part is quick. The real skill is to choose the right site and needle for this client, and to find the site by its landmarks.</p>{{fig:deltoid_cdc}}',
 "IM injections", '''<p>RNs and RPNs both give IM injections with an order. Do not inject into a muscle that is injured, infected, paralyzed or poorly supplied with blood. If you can, avoid a limb with lymphedema, lymph node surgery in the armpit, or a dialysis fistula. The risk is not proven (PHAC, 2026b). If the client takes a blood thinner, or has a low platelet count or a bleeding disorder, talk with the prescriber first.</p>''',
 ["Order and MAR", "The labelled syringe that you prepared (Sections 13.1 to 13.3)", "Safety needle, 22 to 25 gauge, of the length in Table 13.12. An oily drug needs a wider one", "Alcohol swab and gauze", "Sharps container", "For a vaccine, or the first dose of a drug that can cause anaphylaxis: epinephrine and the anaphylaxis kit nearby (Section 19.5)"]) + '''
<h2 id="{ID}-sites">Choosing the site</h2>
<ul>
<li><strong>Ventrogluteal:</strong> the first choice for most IM drugs in adults, above all for volumes over 1 mL and for oily or irritating drugs. The muscle is thick, and the site is away from the sciatic nerve (Doyle &amp; McCutcheon, 2015; Small, 2004). It causes less pain, bleeding and bruising than the dorsogluteal site (Roldán-Chicano et al., 2023). An average adult can take up to 3 mL here. <strong>Do not use it for vaccines</strong> (PHAC, 2026b).</li>
<li><strong>Deltoid:</strong> the usual site for vaccines in adults, teens and children over 1 year. It takes up to about 1 mL in an adult (Doyle &amp; McCutcheon, 2015; PHAC, 2026b).</li>
<li><strong>Vastus lateralis:</strong> the site for infants under 1 year. It is also an option for children and adults, and takes up to 3 mL in an adult (Doyle &amp; McCutcheon, 2015; PHAC, 2026b).</li>
<li><strong>Avoid the dorsogluteal site</strong>, the upper outer buttock. It lies close to the sciatic nerve, and injections there have left people with lasting disability (Small, 2004). The fat is thick too. In one meta-analysis it averaged about 43 mm, compared with about 20 mm at the ventrogluteal site (Gulnar et al., 2023). Many "muscle" injections there end up in fat.</li>
</ul>
''' + table("Table 13.12 IM needle length by site and client",
 ["Site and client", "Needle length"],
 [["Ventrogluteal, thin adult", "16 to 25 mm (5/8 to 1 inch)"],
  ["Ventrogluteal, average or larger adult", "25 to 38 mm (1 to 1½ inches)"],
  ["Deltoid, adult under 60 kg", "16 to 25 mm (5/8 to 1 inch)"],
  ["Deltoid, men 60 to 118 kg and women 60 to 90 kg", "25 mm (1 inch)"],
  ["Deltoid, men over 118 kg and women over 90 kg", "38 mm (1½ inches)"],
  ["Deltoid, child over 12 months to 12 years", "16 to 25 mm (5/8 to 1 inch)"],
  ["Vastus lateralis, adult", "25 to 38 mm (1 to 1½ inches)"],
  ["Vastus lateralis, child over 12 months to 18 years", "25 to 32 mm (1 to 1¼ inches)"],
  ["Vastus lateralis, infant 1 to 12 months", "22 to 25 mm (7/8 to 1 inch)"],
  ["Vastus lateralis, newborn under 28 days", "16 mm (5/8 inch)"]],
 "Sources: PHAC (2026b); Doyle &amp; McCutcheon (2015). Use 22 to 25 gauge for most drugs. Feel the muscle and the fat: two people of the same weight can differ.") + box("deeper", "is 25 mm long enough at the ventrogluteal site?", '''<p>Often, but not always. On scans of 350 adults, 146 had more than 20 mm of fat at this site, so a 25 mm needle would barely reach the muscle. A 38 mm needle was likely to fail in most women with a body mass index over 30, and in most men over 35 (Holliday et al., 2019). Feel the fat, and judge. Choose the longer needle for an average or larger adult. If even 38 mm will not reach, ask about another site or route.</p>''') + '''
<h2 id="{ID}-landmarks">Finding the landmarks</h2>
{{fig:vg_hand_drawing}}
<p><strong>Ventrogluteal.</strong> The client lies on one side with the knee bent, or on the back. Put the heel of your hand on the greater trochanter, the bony bump at the side of the hip. Use your left hand on the client's right hip, and your right hand on the left hip. Point your index finger at the anterior superior iliac spine, the front point of the hip bone. Spread your middle finger back, toward the iliac crest. Inject into the centre of the V between the two fingers (Doyle &amp; McCutcheon, 2015) (<a href="#fig-vg_hand_drawing">{{ref:vg_hand_drawing}}</a>).</p>
<p><strong>Deltoid.</strong> The client sits with the forearm and hand resting on the thigh (PHO, 2021). Bare the whole shoulder. Find the acromion, the bony point of the shoulder. The site is the thickest part of the muscle, 2.5 to 5 cm below that point, and above the level of the armpit (Doyle &amp; McCutcheon, 2015) (<a href="#fig-im_iac">{{ref:im_iac}}</a> and <a href="#fig-deltoid_cdc">{{ref:deltoid_cdc}}</a>).</p>
{{fig:im_iac}}
{{fig:vl_drawing}}
<p><strong>Vastus lateralis.</strong> The client sits or lies. Measure one hand's width below the greater trochanter, and one hand's width above the knee. Split the space between into thirds. Inject into the outer part of the middle third (Doyle &amp; McCutcheon, 2015) (<a href="#fig-vl_drawing">{{ref:vl_drawing}}</a>).</p>
<h2 id="{ID}-ztrack">The Z-track technique</h2>
<p>In the <strong>Z-track</strong> technique, you pull the skin and fat 2.5 to 3.5 cm to one side before the needle goes in. You let go only after the needle is out (<a href="#fig-z_track">{{ref:z_track}}</a>). The layers slide back over the needle's path, and seal the drug in the muscle. You can use it wherever the skin will move (Doyle &amp; McCutcheon, 2015). Does it hurt less? A review found too little evidence to say (Ayinde et al., 2021). <strong>For a vaccine, do not use Z-track.</strong> Stretch the skin flat between your thumb and finger (PHAC, 2026b).</p>
{{fig:z_track}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 13.13 Giving an intramuscular injection (★ critical step)", [
 (False, "Prepare and label the dose (Sections 13.1 to 13.3), or take out the sealed, prefilled syringe. Do the first two checks, and take it to the client.", "The dose is ready before you uncover the client.", "Section 12.1"),
 (False, "Complete your before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Confirm two identifiers</strong> against the MAR, ask about allergies, and do the <strong>third check</strong>: your label against the MAR.", "Nothing later will show that the dose went to someone else.", "Accreditation Canada (2020), for two identifiers; Section 12.1"),
 (True, "<strong>Ask about blood thinners and bleeding problems.</strong>", "You cannot take a drug back out of a muscle. A muscle can bleed, and the skin may not show it.", CIG + "; PHAC (2026a)"),
 (True, "Feel the muscle and the fat. Choose the site, and check that the needle is the right length for it (Table 13.12). If it is not, change it.", "The drug has to reach the muscle.", CIG + "; PHAC (2026a)"),
 (False, "Position the client so that the muscle is loose. Bend the knee for the hip site. For the deltoid, rest the forearm and hand on the thigh.", "A tight muscle hurts more.", "Public Health Ontario (PHO, 2021), for the deltoid; Manitoba Health, Seniors and Long-Term Care (2026), for the bent knee"),
 (True, "Bare the whole area. <strong>Find the site by its landmarks every time.</strong>", "A guess can put the needle into a nerve, the shoulder joint or bone.", "Small (2004); " + CIG),
 (False, "If the client agrees, press firmly on the site with your thumb for a few seconds.", "Firm pressure before the needle lowers pain.", "Ayinde et al. (2021)"),
 (False, "Clean your hands. Put on gloves if your risk assessment or policy calls for them.", "You have just touched the client and the bed. This is Moment 2.", "Section 1.1"),
 (False, "Clean the site with alcohol, and let it dry. Do not touch it again.", "Wet alcohol stings. A finger on a clean site brings germs back.", CIG),
 (False, "Take the cap straight off the needle. Use your other hand to pull the skin to one side and hold it (Z-track). For a vaccine, stretch it flat.", "Z-track seals the path of the needle.", DM + "; " + CIG),
 (False, "Put the whole needle in at 90°, quickly and smoothly.", "A slant or a half-way needle leaves the drug in the fat.", CIG),
 (True, "<strong>Stop and take the needle out if the client feels an electric shock, or pain that shoots down the limb.</strong> Do not inject.", "The needle may be touching a nerve. In one study of nerve injuries from IM injections, fewer than one in three people recovered well.", "Pandian et al. (2006)"),
 (False, "Do not aspirate at these three sites, unless the monograph or agency policy asks you to.", "Aspiration adds pain, and has not been shown to add safety here.", "Sisson (2015); " + CIG),
 (False, "Inject steadily, at about 10 seconds for each mL, unless the monograph gives another rate. Inject a vaccine quickly.", "The muscle needs time to take up the fluid. A vaccine is a small volume, and a fast injection may hurt less.", "Public Health Ontario (2021), for vaccines; Tuğrul &amp; Khorshıd (2014); " + DM),
 (False, "After a Z-track injection, keep the needle still for 10 seconds. Take the needle out at 90°, then let go of the skin. Press gently with gauze. Do not rub.", "If you pull out or let go too early, the drug can leak back along the path.", "PHO (2021), for pressing and not rubbing; " + DM + "; Ernstmeyer &amp; Christman (2023), for the Z-track"),
 (True, "<strong>Set off the safety device, and put the needle in the sharps container at once.</strong> Never recap.", "A used needle can infect you or a colleague.", NEEDLE + "; " + PIDAC),
 (False, "Keep the client in view. After a vaccine, this is for at least 15 minutes, or 30 minutes if there is a specific concern about a reaction. After other drugs, follow the order or agency policy.", "Most severe reactions start soon after the injection. Some people faint.", CIG),
 (False, "Ask about numbness, tingling and pain. Look at the site. Complete your after-care routine (Section 1.1), and chart the site.", "Early signs of nerve injury or bleeding are easy to miss.", MED + "; " + DM)]) + '''
<p class="small">Source note: no Ontario or Canadian guideline was found in December 2026 for the rate of 10 seconds for each mL (step 15), or for the 10-second wait and letting go of the skin after a Z-track injection (step 16). The rate rests on one study, in which 5 and 10 seconds for each mL hurt about the same (Tuğrul &amp; Khorshıd, 2014), and on an open textbook. The Z-track details rest on open textbooks.</p>
''' + box("rn", "the client who bleeds easily", '''<p>A blood thinner does not rule out every IM injection. The answer depends on the drug, the dose, the platelet count, and whether another route will do. The RN and the prescriber decide this together, before the needle is opened.</p>
<ul>
<li><strong>Ask for another route first.</strong> Some drugs, such as vitamin B12, also come as a tablet, or can be given deep under the skin (Strides Pharma Canada, 2020). Many vaccines have no other route.</li>
<li><strong>If a vaccine is needed, do not skip it.</strong> The Canadian guide says that people with a bleeding disorder, or on long-term blood thinners, can have an IM vaccine. They keep taking the blood thinner. Use a 23 gauge needle or finer, and press firmly for at least 2 minutes (PHAC, 2026a).</li>
<li><strong>For a client with hemophilia,</strong> ask the bleeding disorder clinic about clotting factor before the injection (PHAC, 2026a).</li>
<li><strong>Check again later.</strong> A deep bleed shows as growing pain, a tight or swollen muscle, numbness, or a falling hemoglobin. The skin may look normal.</li></ul>
<p>If you assign the injection to someone else, say why this client is different, and what they should call you about.</p>''') + box("life", "infants, children and older adults", '''<ul>
<li><strong>Infants under 12 months:</strong> use the vastus lateralis, with a 22 to 25 mm needle (16 mm in a newborn). Have the parent hold the infant. Breastfeeding or skin-to-skin contact lowers pain (PHAC, 2026b).</li>
<li><strong>Toddlers and children:</strong> the deltoid is often chosen, because a sore thigh can make it hard to walk. The vastus lateralis is also fine (PHAC, 2026b). A child's muscle holds only about 0.5 to 1 mL (Ernstmeyer &amp; Christman, 2023). Check your agency's limit.</li>
<li><strong>Older adults:</strong> muscles shrink with age. Use the site with the most muscle, and a shorter needle for a thin client. A thin or older client may tolerate only 2 mL (Doyle &amp; McCutcheon, 2015).</li>
</ul>''') + '''
<h2 id="{ID}-lai">When the medication is a long-acting antipsychotic</h2>
<p>Some clients with schizophrenia or bipolar disorder get their medication as an injection every few weeks or months, in place of a daily pill (MyHealth.Alberta.ca, 2025). The steps in Table 13.13 still apply. These points are extra. The examples come from the Canadian monograph for paliperidone (Invega Sustenna; Janssen Inc., 2023), so read the monograph for the product in your hand.</p>
<ul>
<li><strong>Check the exact name.</strong> Names in one family look alike. Clopixol Depot is a long-acting injection. Clopixol-Acuphase is for acute agitation, and must not be confused with it (CIUSSS de la Capitale-Nationale, 2025).</li>
<li><strong>Check the date of the last injection.</strong> A monthly dose of Invega Sustenna can be given up to 7 days early or late. Outside that window, call the prescriber before you give it, because the plan may change.</li>
<li><strong>Use the kit's own needles</strong>, in place of Table 13.12. The kit has one needle for the deltoid of a client under 90 kg, and a longer one for heavier clients and for the gluteal site.</li>
<li><strong>Mix it as the product says.</strong> Many are suspensions that settle. Invega Sustenna is shaken hard for at least 10 seconds.</li>
<li><strong>Choose the site from the order and the monograph.</strong> The first two doses of Invega Sustenna go into the deltoid. For the gluteal site, a Quebec hospital guide uses the ventrogluteal site, and no longer advises the dorsogluteal. Alternate left and right (CIUSSS de la Capitale-Nationale, 2025).</li>
<li><strong>Give the whole dose slowly, in one injection.</strong> Do not split it unless the monograph for your product allows it.</li>
<li><strong>Ask how the client has been.</strong> Look for stiffness, restlessness, tremor, dizziness on standing and sleepiness. Ask what they think of the medication. An injection needs consent every time (Section 1.3), and a client may refuse it. If they do, listen, do not pressure them, and tell the prescriber the same day.</li>
<li><strong>Book the next injection</strong> before the client leaves, and say whom to call if they cannot come.</li>
</ul>
<p><strong>Call at once for fever with stiff muscles, confusion, sweating, a fast pulse or an unstable blood pressure.</strong> This can be <strong>neuroleptic malignant syndrome</strong>, which is rare and can be fatal (Janssen Inc., 2023). The drug cannot be taken back out, so the client needs medical care now.</p>
<h3 id="{ID}-dystonia">Acute dystonia: muscles that lock</h3>
<p>An antipsychotic injection, such as haloperidol for agitation, can also cause <strong>acute dystonia</strong>. The neck or back twists or arches, the jaw locks, or the eyes roll up and stay there. It often comes in the first few days of treatment (Omega Laboratories, 2023). The client is awake, and frightened. This is a reaction to the drug. It is not an allergy, and it is not the mental illness getting worse.</p>
<ul>
<li><strong>Stay with the client. Check the airway and the breathing.</strong> A tight throat can make it hard to swallow or breathe (Lundbeck Canada, 2025). That is an emergency: call for help at once. Give nothing by mouth.</li>
<li><strong>Have someone call the prescriber now.</strong> A medication such as benztropine can relieve it (Omega Laboratories, 2023). It needs an order.</li>
<li><strong>Explain</strong> what is happening, and that it can be treated. Chart the reaction, so that the next prescriber knows.</li>
</ul>
<h2 id="{ID}-report">What to report</h2>
<ul>
<li><strong>At once:</strong> hives, swelling, wheezing or faintness after an injection. Call for help, and treat it as anaphylaxis (Section 19.5).</li>
<li><strong>Right away:</strong> pain that shoots down the limb, numbness, tingling or weakness.</li>
<li><strong>Right away:</strong> a site that swells, hardens or keeps bleeding.</li>
<li><strong>At once:</strong> a neck, jaw or eyes that lock after an antipsychotic, or trouble swallowing or breathing.</li>
<li><strong>The same day:</strong> redness, heat or pus at a site from the past few days.</li>
<li><strong>To public health, after a vaccine:</strong> in Ontario, nurses must by law report an <strong>adverse event following immunization (AEFI)</strong> to the local public health unit, on the Ontario AEFI form. Examples are anaphylaxis, hives, a seizure, or a sore site that lasts 4 days or more. Fever alone does not need a report. If you are not sure, report it (PHO, 2025).</li></ul>
''' + sbar("Mr. Menon in room 413 has sharp pain shooting down his left leg. It started when I gave his vitamin B12 1000 mcg IM in the left hip at 1000.",
 "He is 47, and had hand surgery yesterday. He takes no blood thinner. I found the landmarks and used a 25 mm needle. I took the needle out as soon as he felt the pain. About half the dose went in.",
 "He rates the pain 7 out of 10, and his left foot tingles. His legs are equally strong. The site has a 1 cm bruise and no swelling.",
 "Please come and assess him now. I will check the feeling and strength in his leg every hour. What else do you want me to watch for, and what should I do about the rest of the dose?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-11-16 1400 Cyanocobalamin 1000 mcg (1 mL) given IM, left ventrogluteal, 25 mm 23 G safety needle, Z-track. No allergies, no blood thinner or bleeding problem. Landmarks found. No shooting pain or numbness. 1415 Site clean, no swelling. ——— Noah Whitford, PN student")
