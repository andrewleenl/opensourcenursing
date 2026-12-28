"""Chapter 19, skills 19.5 and 19.6."""
from lib import steps, box, table, doc, sbar, skill_open

ANA = skill_open('''<p><strong>Anaphylaxis</strong> is a sudden, severe allergic reaction that involves the whole body. It starts within minutes, and it can close the airway or drop the blood pressure. Common triggers are food, insect stings, medications such as antibiotics, and, rarely, vaccines. <strong>Epinephrine into the outer thigh is the treatment.</strong> It opens the airway, raises the blood pressure and slows the reaction. Everything else comes after it.</p>''',
"a controlled act, with an emergency exception",
'''<ul>
<li>Giving epinephrine by needle is a <strong>controlled act</strong> (giving a substance by injection). In an emergency, the exception in section 29 (1) (a) of the <em>Regulated Health Professions Act, 1991</em> lets registered nurses (RNs), registered practical nurses (RPNs) and students act at once, within their competence.</li>
<li>Where anaphylaxis can be expected, such as vaccine clinics, infusion rooms and surgical units, agencies keep a <strong>directive and a kit</strong>. A directive is an order, written ahead, for every client who meets its conditions (CNO, {y:scope}). Read yours before the first injection of the day.</li>
<li>Intravenous (IV) epinephrine for anaphylaxis is for critical care teams. It is not a ward procedure.</li>
<li>A student or colleague with their own auto-injector can use it, or you can help them. Do not use one client's device for another unless there is nothing else and life is at risk.</li>
</ul>''',
["Epinephrine 1 mg/mL ampule (<a href=\"#fig-ampoule\">{{ref:ampoule}}</a>) or vial, 1 mL syringe, filter needle for an ampule, and needles for an IM injection (Section 13.8)", "Or an epinephrine auto-injector: 0.3 mg, and 0.15 mg for small children", "The dose chart, in the kit", "Oxygen with a face mask, oral airway, bag-valve-mask", "Vital signs equipment, and a clock", "IV supplies and 0.9% sodium chloride, where staff can use them", "Phone or code button"]) + '''
{{fig:ampoule}}
<h2 id="{ID}-recognize">Is it anaphylaxis?</h2>
<p>Think of anaphylaxis when signs start suddenly, get worse over minutes, and involve <strong>two or more body systems</strong> (Public Health Agency of Canada [PHAC], 2026a). If the client has just met something that they are known to be allergic to, do not wait for a second system when the airway tightens or the blood pressure falls.</p>
<ul>
<li><strong>Skin:</strong> hives (<a href="#fig-hives_dark">{{ref:hives_dark}}</a>), itching, flushing, swollen lips or eyes (<a href="#fig-eyeswell">{{ref:eyeswell}}</a>). Present in 80 to 90% of cases. So <strong>1 in 10 to 1 in 5 people has no skin signs</strong>.</li>
<li><strong>Breathing:</strong> hoarse voice, tight throat, swollen tongue (<a href="#fig-tongueswell">{{ref:tongueswell}}</a>), stridor, wheeze, repeated cough.</li>
<li><strong>Circulation:</strong> fast pulse, low blood pressure, dizziness, collapse.</li>
<li><strong>Gut:</strong> vomiting, cramps, diarrhea.</li>
<li><strong>Mind:</strong> a sense that something terrible is about to happen. Believe it.</li>
</ul>
{{fig:hives_dark}}
{{fig:hives_light}}
{{fig:eyeswell}}
{{fig:tongueswell}}
''' + table("Table 19.16 Anaphylaxis or a faint?", ["Look at", "Anaphylaxis", "Faint (vasovagal)"], [
 ("Start after an injection", "Minutes, and up to 4 hours", "During it, or within minutes"),
 ("Skin", "Hives, itching, swelling, redness (<a href=\"#fig-hives_light\">{{ref:hives_light}}</a>)", "Pale, cold and clammy. No hives, no itch"),
 ("Breathing", "Cough, wheeze, stridor, distress", "Normal, or shallow. Not laboured"),
 ("Pulse", "Fast", "Slow"),
 ("Lying down", "Does not fix it", "Better within a minute or two"),
], "Adapted from PHAC (2026a). <strong>Not sure? Give epinephrine.</strong> There is no absolute reason not to give it in anaphylaxis, and waiting does more harm than an extra dose. Fainting is rare in babies and children. If a young child suddenly loses consciousness after an injection, treat it as anaphylaxis.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 19.17 Treating anaphylaxis (★ critical step)", [
 (True, "<strong>Call for help and take the trigger away.</strong> Press the code button or have someone call 911. Stop the infusion, and leave the IV catheter in.", "Help, epinephrine and position happen together if you have a team. The tubing is still full of the drug: do not flush it or run fluid through it.", "PHAC (2026a); agency policy"),
 (False, "<strong>Lay the client flat and raise the legs.</strong> Hard to breathe: sit them up with the legs out straight. Vomiting or unresponsive: on the side. Pregnant: on the left side.", "The blood vessels have opened wide. Flat keeps blood in the heart.", "PHAC (2026a); Resuscitation Council UK [RCUK] (2025c)"),
 (True, "<strong>Never let them stand or sit up suddenly</strong>, not even to go to a stretcher, and not even if they feel better. Wait until the team says that they are stable.", "The heart can empty, and death can follow within seconds.", "PHAC (2026a); Abrams et al. (2024)"),
 (True, "<strong>With an ampule or vial (<a href=\"#fig-ampoule\">{{ref:ampoule}}</a>), read the label aloud before you draw up</strong>: \"1 milligram in 1 millilitre, 0.5 millilitres, IM.\" Have a second person check it. Do not wait for one if you are alone.", "The box on the crash cart (0.1 mg/mL) is for IV use in cardiac arrest. In a Canadian review, epinephrine given into a vein by mistake was the most common cause of harm.", "ISMP Canada (2017)"),
 (False, "Draw up the dose for the weight (Table 19.20). An adult over 45 kg gets 0.5 mg (0.5 mL).", "The dose goes by weight.", "PHAC (2026a, 2026b)"),
 (True, "<strong>Give epinephrine 1 mg/mL, 0.01 mg for each kilogram, up to 0.5 mg, IM into the middle of the outer thigh.</strong> Go through clothing if you must.", "The thigh muscle takes it up faster than the arm does. It is never too early in anaphylaxis.", "PHAC (2026a)"),
 (False, "<strong>Or use the auto-injector:</strong> fist around it, blue cap off (<a href=\"#fig-injector\">{{ref:injector}}</a>, 1), orange tip against the outer thigh at a right angle (<a href=\"#fig-injector\">{{ref:injector}}</a>, 2). Push hard until it pops, and <strong>hold for 3 seconds</strong>. Keep your thumb off both ends.", "It works through clothes and in shaking hands. A thumb over the wrong end gets the dose.", "Viatris Specialty (2026)"),
 (False, "Say the time aloud and write it down.", "The next dose is counted from it.", "PHAC (2026a)"),
 (False, "Check the airway, breathing, pulse, blood pressure and SpO₂ now, and every few minutes. Give oxygen by mask if they are blue, short of breath, or need a second dose. If they stop breathing normally, start CPR.", "Signs can change from one minute to the next.", "PHAC (2026a); Section 19.2"),
 (True, "<strong>Not better after 5 minutes? Give a second dose.</strong>", "Most people improve after 1 or 2 doses.", "PHAC (2026a); RCUK (2025c); Abrams et al. (2024)"),
 (False, "Use the other thigh if you can.", "It spares the first site.", "PHAC (2026a); RCUK (2025c); Abrams et al. (2024)"),
 (True, "Repeat every 5 minutes while signs last.", "Some sources say every 5 to 15 minutes: in a client who is getting worse, use 5.", "PHAC (2026a); RCUK (2025c); Abrams et al. (2024)"),
 (False, "<strong>Do not give an antihistamine, a puffer or a steroid first.</strong> They may come later, and only beside epinephrine.", "An antihistamine eases itching. It does not open a throat or raise a blood pressure. Steroids do not prevent a second wave.", "Abrams et al. (2024)"),
 (False, "Still in shock after 1 or 2 doses: expect a rapid IV fluid bolus through new tubing, and transfer to critical care.", "Fluid leaks out of the blood vessels within minutes.", "Abrams et al. (2024); Section 14.8, for the new tubing"),
 (False, "<strong>Send every client to hospital, or call the physician to the bedside</strong>, even if they look well. Send the used device and the times with them.", "The epinephrine wears off, and the reaction can come back.", "PHAC (2026a)"),
 (False, "Record the allergy in the chart and on the wristband. Document, and report the reaction.", "The next dose of the same drug could be fatal.", "CNO ({y:documentation}); agency policy"),
]) + '''
{{tab:position}}
{{fig:injector}}
{{tab:epitime}}
''' + table("Table 19.20 Epinephrine for anaphylaxis by weight, IM in the thigh", ["Weight", "Measured dose of 1 mg/mL", "Auto-injector, only if you cannot measure"], [
 ("Under 5 kg", "0.01 mg/kg (0.01 mL/kg)", "Not recommended"),
 ("5 to 10 kg", "0.1 mg (0.1 mL)", "0.15 mg"),
 ("11 to 15 kg", "0.15 mg (0.15 mL)", "0.15 mg"),
 ("16 to 20 kg", "0.2 mg (0.2 mL)", "0.15 mg"),
 ("21 to 25 kg", "0.25 mg (0.25 mL)", "0.3 mg"),
 ("26 to 30 kg", "0.3 mg (0.3 mL)", "0.3 mg"),
 ("31 to 35 kg", "0.35 mg (0.35 mL)", "0.3 mg"),
 ("36 to 40 kg", "0.4 mg (0.4 mL)", "0.3 mg"),
 ("41 to 45 kg", "0.45 mg (0.45 mL)", "0.3 mg"),
 ("46 kg and over", "<strong>0.5 mg (0.5 mL)</strong>", "0.3 mg"),
], "Source: PHAC (2026b). The device monograph uses other cut-offs: 0.15 mg from 15 to 30 kg, and 0.3 mg from 30 kg (Viatris Specialty, 2026). Use your agency's chart.") + box("canada", "which devices are sold here?", '''<p>In December 2026 one brand of auto-injector, EpiPen, was on the Canadian market (PHAC, 2026a). Allerject and Emerade are no longer sold. A client may still have one at home: check the date, and read the steps printed on it.</p>
<p>Health Canada also approved an epinephrine <strong>nasal spray</strong>, neffy 2 mg, in April 2026 for people who weigh 30 kg or more. It is one spray straight up one nostril, with no sniffing. A second spray goes into the <strong>same</strong> nostril from 5 minutes if it is needed (ALK-Abelló, 2026). Check whether your agency stocks it, and follow its directive.</p>''') + box("deeper", "the second wave", '''<p>A <strong>biphasic reaction</strong> is a return of signs after they had cleared, with no new contact with the trigger. It usually comes within hours, and it can come up to 48 hours later (Abrams et al., 2024). How common is it? Canadian sources give 0.4 to 15% (Abrams et al., 2024), 16% in a Kingston study (Ellis et al., 2025), and up to 23% (PHAC, 2026a). In the Kingston study the second reaction began 19 hours after the first, on average.</p>
<p>So there is no safe number of hours for everyone. The physician decides how long to watch, by how bad the reaction was, how many doses it took, asthma, and how far the client lives from help. The Canadian allergy society accepts care at home without 911 only for a short list of people: a mild reaction that cleared with one dose, two devices at hand, no risk factors, and a trained, confident person there (Abrams et al., 2024). <strong>Teach everyone else to use it and call 911.</strong></p>''') + box("life", "babies, children, pregnancy and older adults", '''<ul>
<li><strong>Babies</strong> cannot tell you. Look for hives, sudden vomiting, a hoarse cry, drooling, and a baby who is suddenly quiet or limp (PHAC, 2026a). A measured dose from a syringe is safer than an auto-injector, because the needle can reach the bone.</li>
<li><strong>Young children:</strong> hold the leg still before and during the injection. Kicking has caused cuts and bent needles (Viatris Specialty, 2026). Fainting is rare at this age, so a sudden loss of consciousness after an injection is anaphylaxis until proven otherwise (PHAC, 2026a).</li>
<li><strong>Pregnancy:</strong> the same dose, and the left side. Low blood pressure harms the baby more than epinephrine does.</li>
<li><strong>Older adults and heart disease:</strong> still give it. Watch for chest pain and a fast rhythm. Beta blockers can make it work less well.</li>
</ul>''') + box("teach", "living with a severe allergy", '''<ul>
<li>Carry <strong>two</strong> devices, always, and not in a hot or frozen car. Check the dates, and look at the liquid: throw it out if it is brown.</li>
<li>Use it first, then call 911, then lie down. Do not wait to see if it gets worse.</li>
<li>Show family, friends and the school. Practise with a trainer.</li>
<li>Wear medical identification. Ask for a referral to an allergist.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: any suspected anaphylaxis, even if it cleared; a need for a second dose; a return of hives, cough, vomiting or dizziness in the next 48 hours; and an injection into a finger or thumb. A serious reaction to a vaccine or a medication also goes into the reporting system that your agency uses.</p>
''' + sbar("\"Anaphylaxis in the infusion clinic, chair 4. This is Marisol Quintero, RPN. One dose of epinephrine is in. I need you here now.\"",
"\"Ms. Keziah Blackwood, 34, 68 kilograms. Ceftriaxone started at 1005. No known allergies before today.\"",
"\"At 1009 she had hives, a tight throat and a wheeze. Blood pressure 82 over 44, pulse 128, SpO₂ 90%. I stopped the drug and gave 0.5 milligrams IM into the right thigh at 1010. It is 1014. She still has a wheeze, and her pressure is 88.\"",
"\"I'm giving the second dose at 1015 under the directive. She is flat with her legs up, on oxygen. Please order a fluid bolus, and I want her monitored in emergency.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1009 Four min into IV ceftriaxone: generalized hives, throat tightness, audible wheeze. BP 82/44, P 128, RR 30, SpO₂ 90% on room air. Infusion stopped, catheter left in place, drug tubing removed. Code called. 1010 epinephrine 0.5 mg (0.5 mL of 1 mg/mL) IM R outer thigh per directive. Supine, legs raised. Oxygen 8 L/min by mask, SpO₂ 95%. 1015 BP 88/50, wheeze persists: epinephrine 0.5 mg IM L outer thigh. 1017 0.9% NaCl 1,000 mL bolus started through new tubing by J. Osei, RN, as ordered by Dr. Malik. 1022 BP 108/66, P 112, wheeze resolved, hives fading. Transferred lying flat to emergency 1030. Allergy entered in chart, new wristband. Client told not to take this drug again until seen by an allergist. ——— M. Quintero, RPN")

OPI = skill_open('''<p>Opioids slow the breathing. Too much, or an opioid mixed with other sedatives, can stop it. This is <strong>opioid toxicity</strong>, also called an overdose or opioid poisoning. The person dies from lack of oxygen, so the first treatment is <strong>air</strong>. <strong>Naloxone</strong> is the second. It pushes opioids off their receptors for a short time, and the person starts to breathe. It happens to people who use street drugs, and it also happens on surgical wards, in long-term care, and to a child who finds a patch.</p>''',
"breathing needs no order, and naloxone has several routes",
'''<ul>
<li>Opening an airway and giving breaths are <strong>not controlled acts</strong>.</li>
<li>Naloxone <strong>by needle</strong> is a controlled act (giving a substance by injection). The emergency exception in section 29 (1) (a) of the <em>Regulated Health Professions Act, 1991</em> covers it. Registered nurses (RNs), registered practical nurses (RPNs), students and the public may give it in an emergency.</li>
<li>The <strong>nasal spray</strong> is not an injection. In Ontario, people can get kits for emergency use without a prescription (Government of Ontario, 2026).</li>
<li><strong>At work,</strong> follow the order or directive. In hospital it may call for small intravenous (IV) doses. Know where the naloxone is kept on your unit.</li>
</ul>''',
["Gloves", "Bag-valve-mask with a filter and oxygen, or the barrier in the kit", "Naloxone: nasal spray 4 mg/0.1 mL, or 0.4 mg/mL for injection with a syringe and needle", "Oral airway and suction", "Pulse oximeter", "Automated external defibrillator (AED)", "Phone or code button"]) + '''
<h2 id="{ID}-recognize">Recognize it</h2>
<ul>
<li><strong>Cannot be woken</strong> by a loud voice and a firm squeeze of the trapezius muscle, where the neck meets the shoulder (Section 6.6).</li>
<li><strong>Slow, shallow or no breathing.</strong> Snoring or gurgling can be the sound of a blocked airway, not of sleep.</li>
<li><strong>Blue, grey or very pale</strong> lips and nail beds. On darker skin, look inside the lips.</li>
<li><strong>Very small pupils.</strong> Large pupils do not rule it out.</li>
</ul>
<p>How slow is too slow? For people who use street drugs, a 2026 Canadian alert says to give naloxone when an opioid is suspected and there are <strong>fewer than 12 effective breaths a minute</strong> (Canadian Centre on Substance Use and Addiction [CCSA], 2026). For an adult on prescribed opioids in hospital, Section 7.5 uses a stricter warning system: fewer than 10 means stop the opioid and call, and <strong>fewer than 8, or hard to wake, is an emergency</strong>. The number differs because the hospital client is being watched and has a known dose. Look at the depth of the breaths and not only the count. These limits are for people who are expected to recover. For a client in the last days of life, follow the comfort care orders, and call the palliative team or the prescriber before you think of naloxone (Section 7.5).</p>
<h2 id="{ID}-steps">Steps</h2>
{{tab:opioid}}
''' + steps("Table 19.22 Responding to suspected opioid toxicity (★ critical step)", [
 (False, "Look around. Needles, other people, traffic? Put on gloves. Say who you are.", "You may startle someone who wakes up suddenly.", "Canadian Red Cross (2025)"),
 (False, "<strong>Shout their name and shake the shoulders.</strong> No response: squeeze the trapezius muscle firmly (Section 6.6), unless the collarbone or upper spine may be broken. Still no response: call the code or 911, and send for naloxone and the AED.", "A sleeping person wakes up. This one does not.", "Government of Ontario (2026), for the voice and the shoulders; Toronto Public Health (n.d.); Cook et al. (2025)"),
 (True, "<strong>In hospital: stop the PCA pump or opioid infusion now.</strong> One person can do it while another opens the airway.", "The opioid is still running in.", "NHS Highland (2025); Section 7.5"),
 (False, "<strong>Open the airway.</strong> Look for normal breathing and feel for a carotid pulse together, for no more than 10 seconds.", "Sometimes the tongue is the whole problem.", "Section 19.2"),
 (True, "<strong>Definite pulse, but not breathing normally: breathe for them now.</strong> Give 1 breath every 6 seconds with a bag-valve-mask and oxygen. The chest must rise.", "Breaths work in seconds. Naloxone takes minutes.", "Heart and Stroke Foundation of Canada [HSFC] (2025a); Canadian Red Cross (2012)"),
 (True, "<strong>No pulse, or not sure: start CPR with breaths, 30:2, and use the AED.</strong> Give naloxone only if it does not interrupt CPR.", "Naloxone does not restart a heart. Compressions and breaths do the work.", "HSFC (2025a)"),
 (True, "<strong>Give naloxone while the breaths go on.</strong> Spray: 4 mg, the whole device into one nostril (<a href=\"#fig-nasal\">{{ref:nasal}}</a>). Injection: 0.4 mg IM into the outer thigh or the upper arm.", "It reverses the opioid only. It does no harm if you guessed wrong about the cause.", "Emergent Operations Ireland (2026); Government of Ontario (2026)"),
 (False, "Note the time.", "The next dose depends on the time.", "Emergent Operations Ireland (2026); Government of Ontario (2026)"),
 (False, "<strong>Not breathing well after 2 to 3 minutes: give another dose</strong>, with a new device in the other nostril. Keep breathing for them in between.", "Strong opioids such as fentanyl may need more than one dose.", "Emergent Operations Ireland (2026)"),
 (False, "<strong>Aim for good breathing, not for a wide-awake person.</strong> Breathing well but still asleep? Stop giving naloxone, and keep watching.", "Other sedatives keep people asleep. Extra naloxone only brings on withdrawal.", "CCSA (2026)"),
 (False, "Take off every opioid patch as soon as someone is free. Look at the back, the arms and under dressings.", "The drug is still going in through the skin.", "Section 12.5"),
 (False, "Breathing well alone: put them in the recovery position (<a href=\"#fig-recovery\">{{ref:recovery}}</a>). Stay. Keep checking the breathing, colour and alertness.", "It keeps the airway open and lets vomit drain.", "Djärv et al. (2025)"),
 (True, "<strong>Do not leave, and do not let them leave alone.</strong> Tell them that the opioid can come back when naloxone wears off. Keep watching for as long as your policy says.", "Naloxone works for only 30 to 120 minutes. Most opioids last longer.", "Health Canada (2026b); Government of Ontario (2026); Emergent Operations Ireland (2026), the Health Canada monograph"),
 (False, "Be kind and plain: \"You stopped breathing. We gave you naloxone. You are safe.\" Expect nausea, shaking, sweating, pain and sometimes anger.", "Withdrawal and shame arrive together. Respect keeps people in care.", "Emergent Operations Ireland (2026)"),
 (False, "Offer a take-home kit, and document.", "The days after an overdose are dangerous. A kit only helps if it is in the room.", "HSFC (2025a); agency policy"),
]) + '''
<p class="small">Source note: For stopping the pump (step 3), we found no Ontario or Canadian source that we could open in December 2026. Guidance from Scotland is cited instead.</p>
{{fig:nasal}}
{{fig:recovery}}
''' + table("Table 19.23 Naloxone for emergencies", ["Form", "Dose", "Remember"], [
 ("Nasal spray", "4 mg in 0.1 mL, one nostril. Again every 2 to 3 minutes, other nostril.", "One spray in each device. <strong>Do not test it.</strong> It can freeze below −15 °C, so keep it in an inside pocket."),
 ("IM injection", "0.4 mg (1 mL of 0.4 mg/mL). Again every 2 to 3 minutes.", "Thigh or upper arm. Kits hold ampules, vials or filled syringes. Section 13.2 covers opening an ampule."),
 ("IV, in hospital", "As ordered. Often small doses, repeated until the breathing is good.", "It works fastest, and wears off fastest. Sudden full reversal after surgery brings severe pain."),
], "Naloxone lasts about 30 to 120 minutes (Health Canada, 2026b). Other sources: Emergent Operations Ireland (2026); Government of Ontario (2026). The IV row is general practice: follow your order.") + box("canada", "breaths or naloxone first?", '''<p>Public posters and professional guidelines give different orders, and both make sense.</p>
<ul>
<li><strong>The Ontario steps for the public:</strong> shout and shake, call 911, give naloxone, then breaths or compressions, or both (Government of Ontario, 2026). A bystander may not have a mask, or the confidence to give breaths. Public naloxone training may also teach a rub on the breastbone with the knuckles (Toronto Public Health, n.d.). It can bruise and tear the skin (Cook et al., 2025), so this book teaches the trapezius squeeze.</li>
<li><strong>The Canadian Red Cross course:</strong> anyone who is unresponsive and not breathing normally gets CPR and naloxone, with no pulse check (Canadian Red Cross, 2025).</li>
<li><strong>Nurses:</strong> you have a bag-valve-mask, and you can check a pulse. Start the breaths, and give naloxone as soon as it is in your hand. With two people, do both at once.</li>
</ul>''') + box("safety", "when naloxone does not wake them", '''<p>The street supply now often contains sedatives that naloxone cannot reverse: benzodiazepines, xylazine and <strong>medetomidine</strong>, an animal sedative. Medetomidine was in 85% of the opioid samples tested recently in Toronto (Miles et al., 2026). It causes very deep sleep, a slow heart and low blood pressure, and no drug that reverses it is approved for people.</p>
<ul>
<li><strong>Still give naloxone.</strong> There is almost always an opioid too.</li>
<li><strong>Watch the breathing, not the eyes.</strong> The person may breathe well and stay asleep for hours.</li>
<li>Support the airway, check the pulse and blood pressure, protect the skin, keep them warm, and test the blood sugar.</li>
<li>Withdrawal from medetomidine can start within 4 to 6 hours of the last use. It brings a fast heart, very high blood pressure, tremor and vomiting. It can need critical care: report it early.</li>
</ul>''') + box("life", "who is at risk at each age", '''<ul>
<li><strong>Newborns</strong> of a person who uses opioids: breaths come first. Naloxone can set off a dangerous withdrawal, so the newborn team decides (Emergent Operations Ireland, 2026).</li>
<li><strong>Children:</strong> one tablet, or one used patch, can kill. In a community emergency, use the kit you have. If the tip does not fit the nostril, seal it against the opening. Under 2 years, a smaller measured dose is preferred where staff have one (Emergent Operations Ireland, 2026).</li>
<li><strong>Pregnancy:</strong> breathe for her and give naloxone, at the lowest dose that brings good breathing back. Sudden withdrawal can start labour or harm the baby, but no oxygen harms both (Emergent Operations Ireland, 2026). Call the obstetric team.</li>
<li><strong>Older adults:</strong> kidney disease, sleep apnea and a benzodiazepine or gabapentin together with an opioid raise the risk. Their breathing can slow at a usual dose.</li>
</ul>''') + box("teach", "naloxone kits and the law", '''<ul>
<li>Kits are <strong>free</strong> at many Ontario pharmacies and community programs (<a href="#fig-kit">{{ref:kit}}</a>). No health card is needed, and a person may take up to two kits a day (Government of Ontario, 2026). Offer one to anyone who takes opioids, and to their family.</li>
<li>Call 911 every time. The <em>Good Samaritan Drug Overdose Act</em> protects the person and everyone at the scene from a charge of simple possession. It does not cover outstanding warrants or selling drugs (Health Canada, 2026a).</li>
<li>Try not to use alone. Go slowly with a new supply. Tell someone where the kit is.</li>
<li>Check the date on the kit. Take an expired one back to a pharmacy.</li>
<li>Offer the kit the same way to everyone, without judging. First Nations people in Ontario were about 10 times more likely than others to visit a hospital for opioid toxicity in 2023, and the rate of deaths tripled between 2019 and 2022 (Chiefs of Ontario, 2025). Ask whether the person would like an Indigenous health or harm reduction service, and help to make the link.</li>
</ul>
{{fig:kit}}''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: fewer than 10 breaths a minute in an adult, new heavy drowsiness in anyone who takes an opioid, any dose of naloxone, and a return of sleepiness in the hours after it. Also report a very slow pulse, or a person who breathes well but cannot be woken.</p>
''' + sbar("\"This is Anneliese Vogt, RPN on 6 North. My client was breathing 5 a minute, and he has had one dose of naloxone. He is breathing again, and the code team is here. I need you at the bedside.\"",
"\"Mr. Cyrus Daneshvar, 58, one day after shoulder surgery. He has hydromorphone by PCA, and he took his own sleeping pill at 2100.\"",
"\"At 2240 he did not wake to my voice. SpO₂ 79%, pulse 64. I stopped the pump and used the bag with oxygen, and the RN gave 0.4 mg of naloxone IM at 2242. Now respirations 14, SpO₂ 96% on oxygen. He opens his eyes when I speak.\"",
"\"Please assess him now, and change the pain plan. I'm checking him every 5 minutes. How long do you want him on continuous monitoring?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2240 Unresponsive to voice and trapezius squeeze. RR 5, shallow, snoring. SpO₂ 79% on room air, carotid P 64, pupils 1 mm. Code blue called, PCA stopped. Airway opened, bag-valve-mask with O₂, 1 breath every 6 s, chest rising. 2242 naloxone 0.4 mg IM L outer thigh by C. Abara, RN, per directive. 2244 RR 12, SpO₂ 95%. 2245 code team at bedside. 2246 opens eyes to voice, RR 14. On R side. Nauseated, pain 7/10. Remaining PCA dose secured. Took own zopiclone from home at 2100; medication secured with consent. VS and sedation score every 5 min, see flow sheet. Wife informed. ——— A. Vogt, RPN")
