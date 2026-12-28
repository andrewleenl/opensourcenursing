from lib import steps, box, table, doc, sbar, skill_open

HC = "Health Canada (2025)"
FH = "Fraser Health (2021)"
HORT = "Hortensius et al. (2011)"
COP = "PIDAC (2026)"
SCH = "Henry Schein (2018)"
CWL = "Choosing Wisely Canada (n.d.)"

GLUCOSE = skill_open('''<p>A drop of blood from a finger gives a glucose result in seconds. Nurses use it to guide insulin, to find out why someone is drowsy, confused or sweating, and to catch a low or high level early. It is fast, and it is easy to get wrong. A trace of food on the skin can change the number enough to change an insulin dose.</p>''',
 "finger puncture for glucose", '''<p><strong>You need an order or a directive.</strong> The usual sources are the insulin order set, a hypoglycemia directive or a resident's care plan. Puncturing the skin for a blood sample is not on Ontario's list of acts that nurses may initiate (O. Reg. 275/94, ss. 15, 15.1). In an emergency, such as a client who cannot be roused, most agencies have a directive that lets you test at once. Learn where yours is before you need it.</p>
<p>RNs and RPNs may perform the test itself without a laboratory licence when the meter is authorized for point-of-care use (O. Reg. 45/22, s. 27). Most hospitals also require training, a yearly check and a personal operator code. <strong>Never use another person's code.</strong></p>''',
 ["Glucose meter authorized for use with many clients, clean, with its daily quality control done", "Test strips made for that meter, in date, in their own closed container", "<strong>Single-use safety lancet</strong> (<a href=\"#fig-lancets\">{{ref:lancets}}</a>, 2) that locks after one puncture", "Gloves", "Soap, warm water and a towel, or an alcohol swab if your policy says so", "Gauze", "Sharps container within reach", "Disinfectant wipe that the meter's maker approves"]) + '''
{{fig:lancets}}
<h2 id="{ID}-when">When, and when not to trust it</h2>
<p>In hospital, test before meals and at bedtime for clients who are eating, and every 4 to 6 hours for clients who are fasting or on a continuous tube feed (Malcolm et al., 2018). For most clients who are not critically ill, the usual targets are 5.0 to 8.0 mmol/L before meals, and under 10.0 mmol/L at other times (Malcolm et al., 2018). The order may set other targets.</p>
''' + table("Table 11.6 When a finger result may be wrong", ["Situation", "Why", "What to do"], [
  ("Shock, low blood pressure, dehydration, drugs that narrow the vessels", "Little blood reaches the finger", "Ask for a laboratory glucose. Do not base insulin on the finger result."),
  ("Cold hands in a client who is otherwise stable", "Little blood reaches the finger until it is warm", "Warm the hand in warm water, or let it hang down. Then test. If it stays cold or pale, ask for a laboratory glucose."),
  ("Very low or very high hematocrit (the share of blood that is red cells), as in severe anemia", "Changes how the blood moves through the strip", "Know your meter's limits. Ask for a laboratory glucose."),
  ("High-dose IV vitamin C, peritoneal dialysis fluid that contains icodextrin (Extraneal), or very high triglycerides", "With some meters the result is <strong>falsely high</strong>. It can lead to insulin that is not needed, or hide a real low.", "Do not give insulin on the finger result. Ask for a laboratory glucose, and ask the laboratory whether your meter is safe for this client. If the client has signs of low glucose, treat the low."),
  ("Food, sugar or lotion on the finger", "You measure the fruit as well as the blood", "Wash with soap and water, dry and repeat."),
  ("Wet finger, or alcohol that has not dried", "Dilutes or disturbs the drop", "Dry the finger and repeat."),
 ], "Sources: Fraser Health (2021); Health Canada (2025); Hortensius et al. (2011); Medicines and Healthcare products Regulatory Agency (2007), for icodextrin. Limits differ from meter to meter, so read the insert for yours.") + '''
<h2 id="{ID}-drop">First drop or second drop?</h2>
<p>You will be taught one or the other as a firm rule. The evidence says that <strong>clean hands matter more.</strong></p>
<ul>
<li>In a study of 123 people, those who washed and dried their hands could use the first drop safely. After they handled fruit, the first drop was off by 10% or more in 88% of them. Even the second drop was off in 11% (Hortensius et al., 2011). Wiping away one drop does not replace washing.</li>
<li>A second study also found that either drop was fine after washing (Sagkal Midilli et al., 2019).</li>
<li>Some Canadian hospital procedures still say to wipe away the first drop and use the second (Fraser Health, 2021).</li></ul>
<p>Wash first, every time. Then follow your meter's instructions and your agency's policy on which drop to use.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 11.7 Measuring capillary blood glucose (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "<strong>Check the order, and check the timing:</strong> when did the client last eat, and when is insulin due?", "A result taken after the meal cannot guide the insulin ordered before it.", "Malcolm et al. (2018)"),
  (False, "Ask about bleeding problems and blood thinners. Ask which finger they prefer.", "They may need longer pressure. People who test every day know their best fingers.", FH),
  (True, "Check the meter: quality control done in the last 24 hours, and strips in date. <strong>Enter or scan the client's ID.</strong>", "An uncontrolled meter or an old strip gives a wrong number. A skipped ID puts the result in no chart, or the wrong one.", FH + "; " + HC),
  (True, "<strong>Have the client wash their hands with soap and warm water, and dry them well.</strong> If they cannot, wash the finger for them. If your policy uses alcohol, let it dry completely.", "Traces of food cause false high results. Warm water brings blood to the finger. Water left on the skin dilutes the drop.", HORT + "; " + HC),
  (False, "Choose the side of the pad of the middle or ring finger (<a href=\"#fig-finger\">{{ref:finger}}</a>). Change fingers each time. Let the hand hang down for a few seconds if it is cold.", "The centre has more nerve endings. Skin that is punctured again and again becomes thick and sore.", FH),
  (False, "Take out one strip, and close the container right away. <strong>Put the strip into the meter,</strong> and wait until the screen shows that it is ready for blood.", "Damp air spoils the strips. If the meter is not ready, the drop is wasted.", FH + "; " + HC),
  (True, "Clean your hands and put on gloves. <strong>Press a new single-use lancet</strong> firmly against the side of the pad, and release. Put it straight into the sharps container.", "A lancet left on the bed finds the next hand. Lancets and lancing devices that are shared between clients have spread infection. A pen-type device is for one person only (<a href=\"#fig-lancets\">{{ref:lancets}}</a>, 1).", COP),
  (False, "<strong>Let a drop form. Do not squeeze the fingertip hard.</strong> If you need more, press gently from the base of the finger toward the tip.", "Squeezing the finger changed results by 10% or more in 5% to 13% of people tested.", HORT),
  (False, "Wipe away the first drop if your meter or policy says to. Touch the strip to the edge of the drop, and let it fill.", "Too little blood gives an error or a false result.", FH + "; " + HC),
  (False, "Press gauze on the finger until the bleeding stops.", "This takes longer in a client who takes a blood thinner.", FH),
  (True, "<strong>Read the result, and look at the client.</strong> Below 3.9 mmol/L, or signs of low glucose: treat now. If the number does not fit, wash and repeat, or ask for a laboratory test.", "The brain depends on a steady supply of glucose. A number that does not fit is often wrong.", "Lega et al. (2023); " + HORT),
  (True, "<strong>Clean and disinfect the meter after every client,</strong> with the maker's approved wipe, for the full wet time. Then remove gloves and clean your hands.", "Blood that you cannot see can stay on a meter. If the maker gives no cleaning method, the meter is for one person only.", COP),
  (False, "Complete your after-care routine (Section 1.1). Chart the result, the time, the relation to food, and what you did.", "The next dose depends on it.", "CNO ({y:documentation})"),
 ]) + '''<p class="small">CNO = College of Nurses of Ontario; PIDAC = Provincial Infectious Diseases Advisory Committee.</p>
''' + '''
{{fig:finger}}
<h2 id="{ID}-low">If the result is low</h2>
<p>Diabetes Canada uses below 3.9 mmol/L as the alert value for people who take insulin, or pills that raise insulin (Lega et al., 2023). Many agencies use below 4.0. The first steps are the same:</p>
<ul>
<li><strong>Awake and able to swallow:</strong> 15 g of fast sugar, such as glucose tablets. Test again in 15 minutes. Give another 15 g if it is still below 3.9.</li>
<li><strong>Confused or drowsy, but able to swallow:</strong> this is severe. Call for help, and give 20 g.</li>
<li><strong>Cannot swallow safely, or cannot be roused:</strong> nothing by mouth. Call the rapid response team, or 911 outside a hospital. Glucagon or IV glucose is needed, by order or directive.</li></ul>
<p class="small">Source: Lega et al. (2023). Section 19.7 teaches the full response.</p>
<p><strong>What about the insulin?</strong> Treat the low first. Then ask the prescriber about the next dose before you give it. <strong>Do not simply skip it.</strong> A client with type 1 diabetes needs insulin at all times, or ketoacidosis can start (Malcolm et al., 2018). For a pump, see Section 13.5.</p>
{{fig:lo}}
<h2 id="{ID}-sensor">When the client wears a glucose sensor</h2>
<p>Many clients with diabetes wear a continuous glucose monitor (CGM): a small sensor on the arm or the abdomen that sends a reading to a phone, a reader or an insulin pump. It measures the glucose in the fluid under the skin, and not in the blood. In hospital, many things can affect how well it works. Alberta's rules for hospitals (MyHealth.Alberta.ca, 2026) are a good guide where your agency has none:</p>
<ul>
<li><strong>Use the hospital meter for every decision:</strong> an insulin dose, a change in medication, and low glucose. The client's own sensor or home meter is not approved for this.</li>
<li><strong>Let the client keep the sensor on, and look at the trend together.</strong> A falling line, or an alarm for low glucose, is a reason to do a finger test now.</li>
<li><strong>Do finger tests even if the sensor runs an insulin pump.</strong> Some pumps change the insulin by themselves, from the sensor's reading. Tell the prescriber that the client has one.</li>
<li><strong>Ask before a scan.</strong> Most sensors come off for magnetic resonance imaging (MRI), because the magnet can heat them or pull them out. A few models may stay on. For most X-rays and CT scans the sensor can stay, unless it is in the area to be imaged. Tell the imaging department the model.</li>
<li><strong>Check the skin</strong> around the sensor when you do a skin assessment, and chart where it is.</li>
</ul>
''' + box("life", "glucose testing at every age", '''<ul>
<li><strong>Newborns and infants:</strong> use the outer or inner side of the heel, never the finger. World guidance changes to the finger at about 6 months and 10 kg (World Health Organization, n.d.). Some Canadian hospitals wait until 1 year (Fraser Health, 2021). Follow your pediatric policy, and use a lancet made for infants.</li>
<li><strong>Children:</strong> let them choose the finger. Use a shorter lancet. After two failed tries, stop and ask a colleague (World Health Organization, n.d.).</li>
<li><strong>Pregnancy:</strong> targets are tighter and tests are more frequent. Use the targets in the order.</li>
<li><strong>Older adults:</strong> low glucose may look like a stroke, a fall or sudden confusion. Test early. Skin is thin, so use light pressure and a shallow lancet.</li>
<li><strong>Dark skin:</strong> bruises and calluses on the fingertips can be harder to see. Feel for them.</li>
<li><strong>Clients who wear a glucose sensor:</strong> do a finger test when the sensor and the symptoms do not match, and before any insulin dose in hospital. See the part above.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> below 3.9 mmol/L, or "Lo" on the screen (<a href="#fig-lo">{{ref:lo}}</a>); "Hi" on the screen; a high result in a client who is vomiting, drowsy or breathing fast and deep.</li>
<li><strong>The same shift:</strong> results outside the limits in the order; two or more results above target; a client who is not eating but has insulin ordered.</li></ul>
''' + sbar("\"This is Gwen Talbot, RPN on 5 East, calling about Emil Strand, date of birth March 2, 1955. His glucose before lunch is 19.6, and I have confirmed it. This is new for him.\"",
 "\"He has type 2 diabetes and a flare-up of his lung disease. He started prednisone yesterday. He takes 24 units of long-acting insulin at bedtime. At breakfast he was 9.4.\"",
 "\"I washed his hands and tested twice: 19.8, and then 19.6. He is thirsty and passing a lot of urine. He is alert, not vomiting, and his vital signs are stable.\"",
 "\"Do you want a correction dose now, and a laboratory glucose and ketones? He would like to eat. I will recheck at 1600, and sooner if he changes.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1150 Hands washed with soap and water and dried. Capillary glucose before lunch 19.8 mmol/L, L ring finger. Repeat 1153, R middle finger: 19.6 mmol/L. Alert, thirsty, no nausea, resps 16. Dr. P. Lindqvist called 1155, orders received. Meter disinfected. ——— G. Talbot, RPN")

DIPSTICK = skill_open('''<p>A urine test strip is a plastic strip with small chemical pads. Each pad changes colour when it meets one substance, such as glucose, ketones, protein or blood. It is a screening tool. It can point toward a problem, but it does not diagnose one.</p>
<p>It is useful for checking ketones in a client with diabetes who is unwell, for protein in pregnancy, and for blood after an injury. It is <strong>not</strong> a good test for a bladder infection in an older adult, which is how it has most often been used.</p>{{fig:strip}}''',
 "urine test strips", '''<p>Testing urine that the client has passed is not a controlled act. RNs and RPNs may do it, and under O. Reg. 45/22, s. 27, they need no laboratory licence when the strip is authorized for point-of-care use. Your agency decides who may test, for what, and who keeps the quality records. Students do it under supervision.</p>
<p>A strip result does not give a nurse the authority to send a culture. That needs an order or a directive, and a reason, such as symptoms (Section 11.3).</p>''',
 ["Test strips made for this use, in date, in their own closed container", "The colour chart for <strong>that</strong> product, or the analyzer it goes with", "Clean, dry container with fresh urine", "Gloves", "Watch or timer with a second hand", "Paper towel", "Label, if the cup will be set down even for a moment"]) + '''
<h2 id="{ID}-uti">Ditch the dipstick: infection in older adults</h2>
<p>Many older adults have bacteria in their urine all the time and are perfectly well. This is called <strong>asymptomatic bacteriuria</strong>. The white cell and nitrite pads will turn positive, and the client may then be given an antibiotic that they do not need. The antibiotic can cause <em>C. difficile</em>, drug reactions and resistant germs, while the real cause of the problem is missed.</p>
<p>Choosing Wisely Canada (n.d.) is clear for long-term care homes: do not buy, store or use urine dipsticks, and do not test on admission or at routine check-ups. A joint statement from ten organizations goes further. It says not to do a dipstick or urinalysis to look for infection in adults over 65 in <em>any</em> health care setting (Choosing Wisely Canada, n.d.). Testing for other reasons, such as blood or protein, is still fine.</p>
''' + box("judge", "\"Her urine smells. Can you dip it?\"", '''<p>Cloudy or strong-smelling urine is not a reason to test (Choosing Wisely Canada, 2021). On its own, confusion is not a sign of bladder infection in a client without a catheter (Choosing Wisely Canada, n.d.). But confusion is always a sign of <em>something</em>. So do not stop at "no dipstick":</p>
<ol><li>Look for the signs that count: new burning, urgency, frequency, pain above the pubic bone or in the side, blood that you can see, new incontinence, or fever.</li>
<li>Look for other causes: dehydration, constipation, pain, a new medication, low glucose, low oxygen, a full bladder, another infection (Section 6.9).</li>
<li>Offer more fluids, unless they are restricted. Watch the client closely for the next day or two.</li>
<li>Tell the family what you found and what you are doing. "We are not ignoring this. We are looking for the real cause."</li></ol>
<p>A client with fever, shaking chills or low blood pressure is a different matter. Report at once.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 11.8 Testing urine with a strip (★ critical step)", [
  (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (True, "<strong>Ask what question the test will answer,</strong> and whether a strip can answer it.", "The wrong test leads to the wrong treatment.", CWL),
  (False, "<strong>If a laboratory test is also ordered, collect that specimen first,</strong> in its own container, and label it (Section 11.3). Then ask the client to pass urine into a clean, dry container, and to wash their hands after. Ask about periods, vitamin C and new medications, such as rifampin.", "Germs from the strip or the cup would grow in a culture. Menstrual blood, vitamin C and some drugs change the colours.", SCH + "; Standard nursing practice"),
  (False, "<strong>Test fresh urine.</strong> If you cannot test within about an hour, refrigerate it. Let it come back to room temperature before you test. <strong>Label the cup</strong> before you put it in the fridge or set it down.", "In warm urine, bacteria grow, the pH rises and glucose falls.", SCH + "; Standard nursing practice"),
  (False, "<strong>Check the expiry date, and the date the container was opened.</strong> Take out one strip and close the lid at once. Throw away any strip that is discoloured.", "Damp air spoils the pads. Some products last only 3 months after opening.", SCH),
  (False, "Put on gloves. Stir or swirl the urine gently.", "Cells sink to the bottom.", SCH),
  (False, "Dip all of the pads, take the strip out at once, and <strong>start the timer.</strong>", "Leaving it in washes the chemicals out.", SCH),
  (False, "Drag the edge along the rim of the container. Touch the edge to a paper towel. Hold the strip flat.", "Extra urine runs from one pad to the next and mixes the chemicals.", SCH),
  (True, "<strong>Read each pad at its own time,</strong> in good light, beside the chart from the same container (<a href=\"#fig-strip\">{{ref:strip}}</a>). Do not let the wet strip touch the chart.", "Too early can look negative. Too late can look positive.", SCH),
  (False, "Discard the strip. Pour the urine into the toilet. Never send urine that a strip has touched to the laboratory. Remove gloves and clean your hands.", "Protects you and the next person.", "PIDAC (2025b)"),
  (False, "Complete your after-care routine (Section 1.1). Chart every pad that was read, and the product name if your policy asks for it. Report what is abnormal.", "\"Dip normal\" does not tell anyone what was tested.", "CNO ({y:documentation})"),
 ], ) + '''<p class="small">CNO = College of Nurses of Ontario; PIDAC = Provincial Infectious Diseases Advisory Committee.</p>
<p class="small">Source note: no Ontario or Canadian procedure for reading a urine strip that is open to the public was found in December 2026 (steps 3 to 9). These steps rest on the manufacturer's insert for one product (Henry Schein, 2018). Follow the insert for your strips and your laboratory's procedure.</p>
''' + '''
''' + table("Table 11.9 What the pads may mean", ["Pad", "May point to", "What can fool it"], [
  ("Glucose", "High blood glucose. Also expected with a group of diabetes drugs (SGLT2 inhibitors) that push glucose into the urine.", "Vitamin C can hide it."),
  ("Ketones", "The body is burning fat for fuel: diabetic ketoacidosis, fasting, vomiting", "The strip misses one main ketone, beta-hydroxybutyrate, so a blood ketone test is preferred in an unwell client with diabetes (Berard et al., 2018). With an SGLT2 inhibitor, ketoacidosis can occur at a near-normal glucose (Goguen &amp; Gilbert, 2018)."),
  ("Protein", "Kidney disease, or pre-eclampsia in pregnancy", "Very alkaline urine, or chlorhexidine skin cleanser, can give a false positive."),
  ("Blood", "Injury, stones, infection, or a tumour", "Menstrual blood gives a positive. Vitamin C can hide blood."),
  ("Nitrite", "Some kinds of bacteria", "Negative if urine was in the bladder less than about 4 hours. A positive result does not prove infection."),
  ("White cells (leukocytes)", "Inflammation", "Often positive in healthy older adults."),
  ("Specific gravity", "High: concentrated urine, as in dehydration", "Read it together with intake and output (Section 8.3)."),
 ], "Source for what can fool the pads: Henry Schein (2018), an insert for one product. Read the insert for yours.") + box("life", "urine strips at every age", '''<ul>
<li><strong>Infants and children:</strong> in a young child with fever, the prescriber may use a strip or urinalysis to decide whether to collect a proper culture. Do not culture urine from a stick-on bag, because skin germs give false positives (Choosing Wisely Canada, 2021).</li>
<li><strong>Teens and young adults:</strong> offer privacy from parents. Pregnancy tests are also done on urine, and need consent in their own right.</li>
<li><strong>Pregnancy:</strong> new protein in the urine with high blood pressure, headache, changes in vision or pain in the upper abdomen needs an urgent call.</li>
<li><strong>Older adults:</strong> no strips to look for infection. See above.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> moderate or large ketones in a client with diabetes, or any ketones in an unwell client who takes an SGLT2 inhibitor; new protein in pregnancy with any warning sign; blood that you can see after an injury.</li>
<li><strong>The same day:</strong> new blood or protein with no clear reason. Even if it clears, it needs follow-up.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0920 Voided 180 mL clear, dark yellow urine. Strip tested within 10 min: ketones large, glucose large, protein trace, blood negative, nitrite negative, leukocytes negative, SG 1.030, pH 5.5. Capillary glucose 22.1 mmol/L. Vomited x 2. T 36.9 °C, P 112, R 26 and deep, BP 104/62. Drowsy, answers questions. R. Castellano, RN, at bedside 0922. Dr. A. Novak paged. ——— D. Whitecloud, PN student, Practical Nursing Program")
