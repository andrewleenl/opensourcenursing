from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
POL = "Agency policy"
LAP = "Lapum et al. (2021)"
TRO = "Trottier et al. (2022)"
COM = "Trottier et al. (2019)"

PEDVITALS = skill_open('''<p>Children who are getting worse usually show it first in breathing, heart rate and behaviour. Their blood pressure stays normal for a long time, and then falls fast. So the skill is not only to collect numbers. It is to collect them from a calm child, compare them with the right age, and notice a change early.</p>
<p>The basic methods are in Chapter 5. This section covers what is different in a child.</p>{{fig:distress}}''',
 "a child's vital signs", '''<p>Vital signs are not a controlled act, with one exception: <strong>a thermometer in the rectum goes past the anal verge, and that is a controlled act.</strong> In a hospital, you need an order or a directive. An unstable child needs an RN, and the RPN consults (CNO, {y:rpn}, {y:scope}).</p>
<p>Vital signs need consent, like all care. A “no” from a toddler is not the same as a refusal by a child who understands. Try again in a few minutes, on a parent's lap, with a choice.</p>''',
 ["Watch or timer that shows seconds", "Stethoscope with a child-size chest piece", "Cuffs in several sizes, and a tape measure", "Oximeter with a sensor that fits the child", "Thermometer for the route in your policy, with covers", "Pain scale for the age", "A toy, book or bubbles", "The normal values for the age, and your unit's early warning form"]) + '''
<h2 id="{ID}-values">Values by age</h2>
{{tab:pedranges}}
<p>No two charts agree exactly. Large studies show that many healthy or only mildly ill children fall outside the older textbook ranges (Bonafide et al., 2013; Fleming et al., 2011). Use the chart on your unit, and always ask two questions: <strong>is this normal for the age, and is it normal for this child?</strong></p>
''' + table("Table 20.16 Systolic blood pressure by age", ["Age", "About average", "Low: call now"], [
 ("1 month", "75 mmHg", "Under 50"), ("1 year", "95 mmHg", "Under 70"), ("2 years", "98 mmHg", "Under 73"),
 ("5 years", "100 mmHg", "Under 75"), ("10 years", "110 mmHg", "Under 80"), ("18 years", "120 mmHg", "Under 90"),
], "Average = the 50th percentile, low = under the 5th percentile, from Resuscitation Council UK (2025). High blood pressure in a child is judged with tables for age, sex and height, not with the adult cut-offs (Rabi et al., 2020).") + '''
{{tab:order}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 20.18 Steps for taking a child's vital signs (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Stay at the door for a moment. <strong>Look at the child's behaviour, breathing and colour.</strong>", "The first look is the most honest one.", "Resuscitation Council UK (2025)"),
 (True, "If the child looks very ill, call for help now.", "A child who does not react to a stranger may be very sick.", "Resuscitation Council UK (2025)"),
 (False, "Get down to the child's eye level. Talk to the parent first, then the child. Let the child hold the stethoscope, or check a doll. Keep the child on the parent's lap.", "Fear raises every number. A lap is safer and calmer than a bed.", COM),
 (False, "<strong>Count breaths for a full 60 seconds</strong>, before you touch. Watch the belly in a young child, and the chest in an older one.", "Children breathe unevenly. A count of 15 or 30 seconds gives false high and low results.", "Simoes et al. (1991); " + LAP),
 (True, "Lift the shirt and <strong>look for hard work</strong>: head bobbing, flaring nostrils, grunting, skin pulling in (<a href=\"#fig-distress\">{{ref:distress}}</a>), a tummy that moves opposite to the chest.", "A normal rate with hard work is not normal. A tired child slows down just before breathing stops.", "Resuscitation Council UK (2025)"),
 (False, "<strong>Listen to the apical pulse for 60 seconds</strong> in a child under 5. From about age 5, you may count the wrist pulse if it is regular. Listen at the apex if it is irregular, or before heart medicine. Place: fourth space between the ribs, middle of the left collarbone. In teenagers and adults, it is the fifth space. Between those ages, try both.", "The wrist pulse is hard to feel under 5. The heart sits higher in a young child.", LAP),
 (False, "Press on a fingertip for <strong>5 seconds</strong> and let go. Count until the colour is back. Feel the hands and feet.", "3 seconds or more is a warning sign. A cold room slows it. A normal result does not rule out serious illness.", "Fleming et al. (2015a); Fleming et al. (2015b)"),
 (False, "Put the sensor on a finger, or wrap it around a toe or foot. Wait for a steady wave and a pulse that matches.", "A moving or cold hand gives false numbers. Move the sensor often to protect the skin.", "Section 5.9; " + POL),
 (False, "<strong>Blood pressure:</strong> measure the arm and pick the cuff that fits (<a href=\"#fig-cuff\">{{ref:cuff}}</a>). Call it an “arm hug”. Keep the arm at heart level, and the child still and quiet. Repeat a high or low reading.", "A small cuff reads too high. A crying child has a high pressure that means nothing.", "Rabi et al. (2020); " + COM),
 (True, "<strong>Temperature:</strong> use the route for the age in your policy. Armpit first for most children. <strong>Rectal only with an order</strong>, and never with low neutrophils, a bleeding problem, diarrhea or recent bowel surgery.", "Armpit and ear readings can miss a fever. Rectal is the most accurate, but it frightens a child, and can injure.", "CPS (2022); Lirette et al. (2023), for low neutrophils; National Institute for Health and Care Excellence (2021); " + LAP + "; limits are agency policy"),
 (False, "Check pain with a scale for the age. Ask the child first, then the parent.", "Pain changes every other number. A quiet child can be in severe pain.", TRO),
 (True, "Compare with the age, and with the child's own last numbers. Fill in the early warning score. <strong>If a number does not fit, do it again now.</strong>", "One set is a picture. Two sets are a direction.", "Child Health BC (2025); " + POL),
 (False, "Praise the child for one real thing: “You kept your arm so still.” Do the after-care routine (Section 1.1): side rails up, child with parent. Chart the numbers and what the child was doing.", "“HR 150, crying” and “HR 150, asleep” are two very different findings.", STD),
]) + '''
{{fig:cuff}}
''' + box("safety", "Low blood pressure is a late sign", '''<p>A child's blood vessels tighten hard, and the heart speeds up, so blood pressure can look fine until a great deal of fluid is lost. <strong>Do not wait for it to fall.</strong> Call now for: a fast heart rate at rest, cold or blotchy hands and feet, refill of 3 seconds or more, few wet diapers, and a child who is too sleepy or cannot be comforted. A slow heart rate in an ill child means that the heart may soon stop.</p>''') + box("rn", "holding on, or letting go?", '''<p>An unstable child is the RN's client. Your job is to decide how far the illness has gone, and to say it clearly on the phone. Resuscitation Council UK (2025) uses two words:</p>
<ul><li><strong>Compensated:</strong> the body is holding on. Fast breathing with hard work, or a fast heart rate with cool hands, weak wrist pulses and a <strong>normal</strong> blood pressure. The child is often upset or restless.</li>
<li><strong>Decompensated:</strong> the body is letting go. Slow or uneven breathing, less effort, a quiet chest, a slow heart rate, weak central pulses, low blood pressure, or a child who is hard to wake. The child is at risk of cardiac arrest.</li></ul>
<p><strong>Beware of the number that “improves”.</strong> If breathing goes from 64 to 24, or the heart rate from 178 to 80, and the child is also quieter and paler, the child is worse, not better. Look at the trend and the child together. Then call the emergency team, stay, give oxygen by your directive, and have the bag-valve-mask, the weight in kg and IV supplies ready. Use more than one sign, because some children collapse with little warning.</p>''') + '''
<h2 id="{ID}-fever">Fever</h2>
<p>A fever is 38.0 °C or higher in the rectum, <strong>or over 37.5 °C in the armpit</strong>, because an armpit reading runs lower (CPS, 2022). Under 3 months, either one needs a doctor now. In an older child, how the child looks matters more than how high the number is.</p>
<ul><li><strong>Under 3 months:</strong> an emergency. The baby must be seen right away, even if the baby looks well (Burstein et al., 2023).</li>
<li><strong>3 to 6 months:</strong> must be seen by a doctor or nurse practitioner.</li>
<li><strong>Over 6 months:</strong> can often be cared for at home if the child drinks, plays a little and wakes easily.</li>
<li><strong>Any age, go now:</strong> a stiff neck, a purple rash that does not fade when pressed, a seizure, trouble breathing, or a child who is limp or hard to wake.</li></ul>
<p>Treat a fever to make the child comfortable, not to reach a number. Light clothes and extra fluids help. Do not use alcohol rubs or cold baths.</p>
''' + table("Table 20.19 Pain scales by age", ["Age", "Scale", "How it works"], [
 ("Birth to 1 month", "NIPS", "You score face, cry, breathing, arms, legs and alertness"),
 ("2 months to 7 years", "FLACC", "You score face, legs, activity, cry and how easily the child is comforted"),
 ("4 to 19 years, with a disability that affects speech", "Revised FLACC", "The same, with the child's own pain behaviours added by the parent"),
 ("4 years and up", "Faces Pain Scale – Revised", "The child points to a face. Say “how much it hurts”, not “how sad you are”"),
 ("6 years and up", "0 to 10", "The child gives a number. Check that the child can tell you which is more, 3 or 7"),
], "Source: Trottier et al. (2022). The ages overlap, but no scale here covers 1 to 2 months: use the one in your unit's policy. Choose by how the child thinks and speaks, and use the same scale each time.") + box("judge", "Early warning scores help, but they do not think", '''<p>Adult scores such as NEWS2 are not made for anyone under 16. Children's units use a pediatric early warning score (PEWS) or a system like it. It adds up behaviour, breathing and circulation for the age, and tells you when to call.</p>
<p>In a trial in 21 hospitals, one such system did not lower the number of deaths. It did lower the number of children who came to intensive care late and very ill (Parshuram et al., 2018). So use the score, and also use your eyes and the parent's. <strong>You may call with a low score.</strong> “I am worried” is a reason.</p>''') + box("life", "working with each age", '''<ul>
<li><strong>Infant:</strong> do it during sleep or on a lap. Let the baby suck. Warm your hands.</li>
<li><strong>1 to 3 years:</strong> give no question that can be answered “no”. Offer a real choice: “Which arm?” Do the hard part last, and do it fast.</li>
<li><strong>3 to 6 years:</strong> they may think that pain is a punishment. Use plain words. “Take your pulse” can sound as if you will not give it back. Say “count your heartbeats”.</li>
<li><strong>6 to 12 years:</strong> explain how the machine works. Let them help.</li>
<li><strong>Teenagers:</strong> offer time without the parent. Explain what stays private, and what cannot.</li>
<li><strong>Autism, or a child with many hospital visits:</strong> ask the parent what works. Show each tool, use the same order, and lower the noise and light.</li>
<li><strong>Blood pressure:</strong> Canadian guidelines advise regular checks from age 3 (Dionne et al., 2017). In a hospital, check it at any age when the unit's policy or the child's condition calls for it.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> hard work of breathing, saturation under 92% or under the child's target, blue or grey colour, a rate far outside the range at rest, refill of 3 seconds or more, systolic pressure under the low line in Table 20.16, a child who is limp or hard to wake, or fever under 3 months.</li>
<li><strong>Soon:</strong> a score that is going up, pain that is not settling, few wet diapers, or a parent who says that the child is not right.</li></ul>
''' + sbar("\"It's Joy on Pediatrics, Room 4. I'm worried about Samir Abdi. His breathing is much harder than it was an hour ago.\"",
 "\"He is 14 months old, admitted last night with bronchiolitis. He was on room air, and drinking.\"",
 "\"His breathing rate is 64 over a full minute, with flaring nostrils and skin pulling in under the ribs. Heart rate 178, asleep. Saturation 90%. Refill 3 seconds. His warning score went from 2 to 6. His mother says he has not looked like this before.\"",
 "\"I have started oxygen by our directive and sat him up with his mother. I need you here now. Should I call the rapid response team?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2027-02-05 1320 Age 3 y, sitting on father's lap, calm, watching a book. RR 26 (60 s), easy, no indrawing. Apical HR 112 (60 s), regular. Refill 2 s, hands warm. SpO2 98% room air, R index finger. BP 94/58 R arm, child cuff (arm 17 cm). T 36.9 °C axilla. FLACC 1/10. Early warning score 0. Drank 120 mL juice. Father says he is “back to himself”. Next check 1720. ——— J. Wabano, BScN student")

PEDMEDS = skill_open('''<p>Adults mostly get one standard dose. Children do not. The right dose for a 4 kg baby can be one-tenth of the dose for a 40 kg child, so almost every dose is worked out from weight. One wrong decimal point gives ten times too much. A wrong unit can give a thousand times too much. ISMP Canada (2021) described a child who was harmed by a gummy that a pharmacy had made with 25 mg of a drug instead of 25 mcg.</p>
<p>This section adds to Chapter 12 (the 10 rights, oral medicines and liquids). It covers the weight check, the oral syringe, and how to give the dose without a fight.</p>''',
 "giving medicine to a child", '''<p><strong>You need an order.</strong> Giving medicine by mouth is not one of the controlled acts, but in a hospital every medicine needs an order or a directive. Know the dose, the limit and the effect before you give it. RNs and RPNs both give medicines to children (CNO, {y:medication}).</p>
<p>Many units ask for an <strong>independent double check</strong> for children's doses, always for opioids, insulin, heparin and digoxin. Follow your policy on who checks, and how.</p>''',
 ["The order and the medication record", "The child's weight in kilograms, with the date", "A current pediatric drug reference", "The medicine, with the label in view", "An oral syringe, marked in mL only, close in size to the dose", "A bottle adapter, if the bottle takes one", "Calculator", "A cup or bottle with a drink the child likes", "Tissue, gloves, and a sticker or a book"]) + '''
<h2 id="{ID}-dose">Is the dose safe?</h2>
<p>The prescriber writes the dose, but <strong>you must check it</strong>. You need four facts: today's weight in kg, the safe dose for each kg, the most for one dose, and the most for one day.</p>
{{tab:dosecheck}}
{{fig:measure}}
<p><strong>The example, step by step.</strong> Hibo is 4 years old and weighs 16 kg. The order is acetaminophen 240 mg by mouth every 6 hours if needed. The reference says 15 mg/kg for each dose, every 4 to 6 hours, to a limit of 75 mg/kg a day (Trottier et al., 2022).</p>
<ol><li><strong>Dose:</strong> 15 mg/kg × 16 kg = 240 mg. The order matches.</li>
<li><strong>Day:</strong> every 6 hours is at most 4 doses. 4 × 240 mg = 960 mg. The limit is 75 × 16 = 1200 mg. It is safe.</li>
<li><strong>Volume:</strong> the bottle says 160 mg in 5 mL. 240 ÷ 160 × 5 = <strong>7.5 mL</strong>. Measure it in an oral syringe (<a href="#fig-measure">{{ref:measure}}</a>).</li>
<li><strong>Sense:</strong> 240 is one and a half times 160, and 7.5 is one and a half times 5. Good.</li></ol>
<p>The companion book <em>Survival Math</em> has more practice with doses by weight.</p>
''' + table("Table 20.21 Two common medicines, as printed in a Canadian guideline", ["Medicine by mouth", "One dose", "Limits"], [
 ("Acetaminophen", "15 mg/kg every 4 to 6 hours. Highest single dose 650 mg to 1 g", "75 mg/kg a day, never over 4 g. Not more than 5 doses in 24 hours. Count every product: many cold medicines contain it. <strong>Under 3 months: only when a provider has seen the baby and ordered it</strong> (Institut national de santé publique du Québec, 2026)"),
 ("Ibuprofen", "10 mg/kg every 6 to 8 hours. Highest single dose 600 mg", "40 mg/kg a day, never over 2400 mg. From 6 months of age. Not for a child who is dehydrated or bleeding, or has kidney disease or chickenpox, unless the prescriber agrees"),
], "Sources: AboutKidsHealth (2019); Trottier et al. (2022). Numbers help you to check an order. They do not replace the order, or your current drug reference.") + '''
{{tab:strength}}
''' + box("safety", "Where children's doses go wrong", '''<ul>
<li><strong>Pounds for kilograms:</strong> more than double the dose. Chart weight in kg only. Weigh the child, do not ask or guess.</li>
<li><strong>Decimal points:</strong> write 0.5 mL, never .5 mL. Write 5 mL, never 5.0 mL.</li>
<li><strong>mg and mL mixed up:</strong> “give 5” of what? Say and write both: “240 mg, which is 7.5 mL” (Huth et al., 2020).</li>
<li><strong>Two strengths:</strong> infant drops and children's liquid are not the same.</li>
<li><strong>Kitchen spoons and cups:</strong> in a study of more than 2000 parents, 84% made at least one dosing error out of nine, and dosing cups had over four times the odds of an error, compared with syringes (Yin et al., 2016).</li>
<li><strong>A dose above the adult maximum:</strong> a big teenager never gets more than the adult limit just because the math says so.</li></ul>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 20.23 Steps for giving an oral medicine to a child (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask the parent how the child takes medicine best, and about allergies, vomiting and the last dose at home.", "The parent may have given a dose an hour ago. The parent also knows what works.", "Section 12.1"),
 (True, "Find a <strong>weight in kg</strong> from this visit. If there is none, weigh the child now.", "The dose can only be as good as the weight. A child has been given the wrong dose because 18 kg was read as 18 pounds.", "ISMP Canada (2016); ISMP Canada (2017)"),
 (True, "<strong>Check the dose:</strong> mg for each kg, highest single dose, highest daily dose, and time since the last dose. If it is outside the limits, do not give it. Call.", "The nurse is the last check before the child.", "CNO ({y:medication}); ISMP Canada (2022a)"),
 (True, "Read the strength on the label. Work out the <strong>volume in mL</strong>. Ask for an independent double check if your policy requires it.", "The second person works it out alone. Looking at your answer is not a check.", "ISMP Canada (2022a, 2022b); " + POL),
 (False, "Shake the bottle if the label says so.", "Mixes the medicine evenly.", "Section 12.3"),
 (True, "Draw up the dose with an <strong>oral syringe</strong>, never a syringe for injections.", "An oral syringe does not fit a needle or an IV line, so the liquid cannot go into a vein by mistake.", "Yin et al. (2016); Section 12.3"),
 (True, "Read the edge of the plunger at eye level. Remove bubbles.", "A tilted view or a bubble makes the dose wrong.", "Yin et al. (2016); Section 12.3"),
 (True, "At the bedside, do the <strong>10 rights</strong>. Read the child's <strong>ID band</strong> and compare two identifiers, even if a parent tells you the name.", "Children answer to any name, trade beds and take off bands.", "Section 12.1; CNO ({y:medication})"),
 (False, "Tell the truth in short words: “This is medicine for your sore ear. It tastes strong, and then you can have juice.” <strong>Never call it candy.</strong>", "Children who think that medicine is candy look for more. A lie costs you the next dose.", "ISMP Canada (2011a); " + COM),
 (False, "Give a real choice: “Syringe or cup? Apple juice or water after?” Do not ask “Do you want your medicine?”", "A choice gives some control. A question that can be answered “no” will be.", COM),
 (True, "<strong>Take the cap off the oral syringe and throw it away</strong>, before the syringe goes near the child.", "A small cap can come off in the mouth and block the airway.", "Medicines and Healthcare products Regulatory Agency (2018), for one prefilled oral syringe; " + STD),
 (True, "Sit the child <strong>upright</strong> on a lap, with a hugging hold. Never give it lying flat, asleep, or crying hard.", "Liquid can run into the lungs.", COM + "; " + STD),
 (False, "Put the tip <strong>inside the cheek</strong>, beside the gum. Give 0.5 to 1 mL at a time. Wait for each swallow.", "A squirt to the back of the throat makes a child choke or gag.", STD),
 (False, "Give a drink or a comfort item. Praise the child. Stay until it is all swallowed.", "The last moment is what the child remembers next time.", COM),
 (False, "Do the after-care routine (Section 1.1). Chart the mg, the mL, the route and how the child took it. <strong>Come back to check the effect</strong>, and for a rash, vomiting or sleepiness.", "Young children cannot tell you that something feels wrong.", "Section 12.1"),
]) + '''<p class="small">Source note: No Canadian source for step 12 was found in December 2026. The one cited is British.</p>
{{tab:cheek}}
<h2 id="{ID}-hard">When it does not go well</h2>
<ul>
<li><strong>The taste is bad:</strong> ask the pharmacist what the medicine can be mixed with. Use <strong>one spoonful</strong> of applesauce or yogurt, not a full bowl or bottle. If the child leaves half, you do not know the dose. <strong>No honey under 1 year</strong>, because of infant botulism (CPS, 2020).</li>
<li><strong>The child spits some out:</strong> do not guess, and do not just repeat the dose. Chart what you saw, and call.</li>
<li><strong>The child vomits:</strong> note how many minutes after the dose, and whether you can see the medicine. Then call the prescriber or pharmacist. Many hospitals give it again if the child vomits within 15 to 30 minutes, but this comes from surveys and opinion, not from strong research (Garnemark et al., 2025; Kendrick et al., 2012). It also depends on the drug. Never repeat an opioid, digoxin or a seizure drug on your own.</li>
<li><strong>The child refuses:</strong> stop, take a break, and find out why. Do not hold the nose or force the mouth. Some medicines cannot wait, so tell the prescriber early. An older child who understands the treatment has the right to refuse it.</li>
<li><strong>Tablets:</strong> crush only if the pharmacist says that it is safe (Section 12.3). Many children can learn to swallow tablets with very small candies and practice, but never with medicine as the practice.</li>
<li><strong>Feeding tube:</strong> see Section 8.7. With ENFit syringes of 2 mL or less, use the low-dose tip, and clear the liquid from the space around the tip, because it can add to the dose (Guha et al., 2022).</li></ul>
''' + box("life", "medicines to be careful with", '''<ul>
<li><strong>Cough and cold medicines:</strong> not under 6 years. They do not help, and can harm (ISMP Canada, 2011b).</li>
<li><strong>Codeine:</strong> do not use it for children. Some bodies turn it into morphine very fast, and children have stopped breathing (Rieder &amp; 't Jong, 2021).</li>
<li><strong>Acetylsalicylic acid (ASA, Aspirin):</strong> not for fever or a viral illness in anyone under 18, because of Reye's syndrome (CPS, 2022). A heart specialist may still order it.</li>
<li><strong>Injections:</strong> thigh or upper arm by age, and small volumes (Section 13.8). Use numbing cream, a hold on a lap and, for a baby, breastfeeding or sucrose if ordered.</li>
<li><strong>Newborns:</strong> liver and kidneys are not ready. Doses and times are different, and tiny volumes matter.</li>
<li><strong>Teenagers:</strong> ask in private about other medicines, vaping, alcohol and pregnancy.</li></ul>''') + box("teach", "Parents at home", '''<p>Most children's medicine is given at home. Before they go, have the parent <strong>measure one dose in front of you</strong>, with the syringe they will use.</p>
<ul><li>Use mL only, and the syringe from the pharmacy. Never a kitchen spoon.</li><li>Fever under 3 months (over 37.5 °C in the armpit, or 38.0 °C or higher in the rectum): have the baby seen right away, before any acetaminophen.</li><li>Write down each dose and the time, on one list for all caregivers.</li><li>Check the label each time you buy a new bottle. The strength may have changed.</li><li>Lock medicines up and out of sight, also in a visitor's bag.</li><li>For a mistake, call the poison centre at <strong>1-844-POISON-X (1-844-764-7669)</strong>, or 1-800-463-5060 in Quebec. If the child is hard to wake, has a seizure or is not breathing well, call 911.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> a dose over the limit, given or ordered; trouble breathing, swelling, hives or great sleepiness after a dose; any medicine error, even if the child looks well.</li>
<li><strong>Soon:</strong> a missed, refused or vomited dose, no effect, or no weight on the chart.</li></ul>
''' + sbar("\"I'm calling about an order that I have not given, for Lucas Trudeau, 2 years old.\"",
 "\"He has an ear infection and pain. He has no allergies. His weight today is 12 kg.\"",
 "\"The order is ibuprofen 240 mg every 6 hours. The reference gives 10 mg/kg, which is 120 mg for him. The order is twice that. His pain is 6 out of 10 on FLACC, and his last dose of anything was at 0700.\"",
 "\"Could you review the dose? If you want 120 mg every 6 to 8 hours, please change the order, and I'll read it back to you.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-28 0905 Weight 16 kg (today, 0840). T 38.9 °C axilla, flushed, FLACC 3/10. Acetaminophen 240 mg (7.5 mL of 160 mg/5 mL) PO given by oral syringe, upright on mother's lap. Dose checked: 15 mg/kg, limit 1200 mg/day, last dose 0200 at home. Volume double-checked by P. MacIsaac, RPN, and R. Levy, RN. Took all, no vomiting, drank 60 mL water. 1005 T 37.9 °C, playing, FLACC 0/10. Mother measured 7.5 mL correctly with home syringe. ——— T. Nowak, BScN student")
