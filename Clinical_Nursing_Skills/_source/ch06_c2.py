from lib import steps, box, table, doc, sbar, skill_open
from ch06_b import TMU, ORN, STD, SCOPE

BROD = "Brodovicz et al. (2009)"
CC = "Canadian Coalition for Seniors' Mental Health [CCSMH] (2024)"
FAT = "MacLullich (2026)"
HSF = "Heart and Stroke Foundation of Canada [HSF] (2022)"

PVA = skill_open(
 '<p>A peripheral vascular assessment checks whether blood is getting <em>to</em> the limbs (arteries) and back <em>from</em> them (veins). It uses three quick tests: pulses, capillary refill and edema. It can find a blocked artery or a clot in a deep vein, and it shows whether fluid is building up in the body.</p>{{fig:dvt}}',
 "Order and authority", SCOPE + "Measuring the ankle-brachial index, and choosing compression stockings, need extra training and an order. Never put compression on a leg before someone has checked that its blood supply is good.</p>",
 ["Watch or clock that shows seconds", "Tape measure in millimetres, and a skin marker", "Doppler device and gel", "Good light", "The client's last results"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.21 Peripheral vascular assessment (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Ask about leg pain when walking or at rest, swelling, numbness, wounds, recent surgery, long bed rest, cancer, past clots and smoking.", "The risk factors help you decide how worried to be.", ORN + "; Goodacre et al. (2005)"),
 (False, "Help the client to lie down. Take off both socks. Compare the two limbs for colour, hair, wounds, veins and size. Look between the toes and at the heels.", "The other limb is your best comparison.", ORN),
 (False, "Feel the warmth of both limbs at the same time with the backs of your hands, from thigh to toes.", "Cooling that starts at a clear line can mean a blocked artery. One warm, swollen leg can mean a clot or infection.", TMU),
 (False, "Feel the pulses on both sides: radial and brachial in the arms, dorsalis pedis and posterior tibial in the feet (<a href=\"#fig-pulse_sites\">{{ref:pulse_sites}}</a>). Grade them 0 to 3 (Table 6.22).", "A pulse that is weaker on one side may show a narrowed artery.", ORN),
 (True, "If you cannot feel a pulse, use a Doppler, and find out if this is new. <strong>A pulse that is newly gone, in a limb that is cold, pale, painful or numb, is an emergency (see <a href=\"#fig-ischemia\">{{ref:ischemia}}</a> for a blocked artery).</strong>", "Some people have a foot pulse that is always hard to feel. A newly blocked artery can cost the limb or the client's life.", "Olinic et al. (2019)"),
 (False, "<strong>Capillary refill.</strong> Hold the hand or foot at about heart level. Press a nail or fingertip for 5 seconds, until it is pale. Let go, and count until the colour is back (<a href=\"#fig-crt\">{{ref:crt}}</a>).", "Pressing too briefly, or with the limb hanging down, changes the result.", TMU),
 (False, "Chart the time in seconds. Up to 3 seconds is usually taken as normal. Warm a cold hand and test again before you decide.", "Cold fingers refill slowly, even in healthy people.", TMU + "; Schriger &amp; Baraff (1988)"),
 (False, "<strong>Edema.</strong> Press a thumb or finger over the top of the foot, behind the ankle bone and over the shin for 3 to 5 seconds. Let go, and look for a pit (<a href=\"#fig-pitting\">{{ref:pitting}}</a>). In a client who stays in bed, check the sacrum too.", "Fluid sinks to the lowest part. A pit means extra fluid in the tissue.", TMU),
 (False, "Chart the depth in millimetres, how long the pit lasts, how far up the limb it goes, and whether it is on one side or both. Add a grade only with your agency's scale.", "There is no single standard scale, so \"2+\" can mean different things.", TMU + "; " + BROD),
 (False, "To follow swelling over days, measure around the ankle or calf at a marked point, with the client in the same position each time. Use daily weight as well, if ordered (Section 5.10).", "Two nurses get nearly the same answer with a tape. They often do not with a pit.", BROD),
 (True, "Look for a possible <strong>deep vein thrombosis (DVT)</strong>: one leg more swollen, warm, painful, or a different colour (<a href=\"#fig-dvt\">{{ref:dvt}}</a>). Report it now. <strong>Do not rub or massage the leg, and do not test for Homans' sign.</strong>", "Rubbing could move a clot to the lungs. Homans' sign does not help, and bending the foot up may hurt.", "Sutham et al. (2020); Pennisi &amp; Costa (2026)"),
 (False, "Compare with the last results, report what is new, and complete the after-care routine (Section 1.1).", "The trend and the difference between sides matter most.", STD),
]) + '''
{{fig:pulse_sites}}
{{fig:ischemia}}
''' + table("Table 6.22 Grading a pulse", ["Grade", "What you feel"], [
 ["0", "No pulse. Use a Doppler, and report it if it is new."], ["1 (1+)", "Weak, thready, easy to lose"], ["2 (2+)", "Normal"], ["3 (3+)", "Bounding, very strong"]],
 "Based on Ernstmeyer and Christman (2023). Some agencies use 0 to 4. Write the scale as well: \"2/3\" or \"2+ on a 0 to 3 scale\".") + '''
<h2 id="{ID}-refill">Capillary refill: how slow is too slow?</h2>
{{fig:crt}}
<p>Sources give different limits. A Canadian text and an American text use 3 seconds (Ernstmeyer &amp; Christman, 2023; Lapum &amp; Hughes, 2024). An Australian guide uses 2 seconds (ACI, 2026). When the 2-second limit was tested, it had no research behind it. In healthy volunteers it would have wrongly labelled 29% of older adults as abnormal. The limits that included 95% of healthy people were 2.9 seconds for adult women and 4.5 seconds for older adults (Schriger &amp; Baraff, 1988).</p>
<p>So use the test for <strong>comparison</strong>: one side with the other, and now with an hour ago. Refill that is getting slower in a client who looks unwell is a warning sign, whatever the number is. In dark skin the colour change can be hard to see on a nail. Try the pad of the finger, the palm side of the hand or the sole, in good light.</p>
''' + box("safety", "Poor blood flow is missed in dark skin", '''<p>In one study, surgeons looked at the back of the forearm while a tourniquet cut off the blood flow of volunteers. After 10 minutes, they saw the problem in 93% of white volunteers, but in only 23% of Black volunteers (Polfer et al., 2018). These were hand surgeons, and they used colour and refill.</p>
<p>So in a client with dark skin, "colour good" is not enough. Ask about pain, numbness and tingling. Feel the warmth with the back of your hand. Ask for movement, find the pulse with a Doppler, and compare the two sides. Chart what you felt as well as what you saw. The Ontario Black Nurses' Network has a free toolbox with pictures of Black and Brown skin (Papadopoulos, 2026).</p>''') + '''
<h2 id="{ID}-edema">Edema: describe it, then grade it</h2>
{{fig:pitting}}
<p>Scales that run from 1+ to 4+ are in every textbook, but the cut-offs are not the same. Some use depth, some use the time the pit lasts, and some use both. When nurses checked the same legs, they did not agree well on the pit, but agreed closely on the ankle measured with a tape (Brodovicz et al., 2009). "Pit 4 mm deep over both shins, gone in 15 seconds, up to the knees" tells the next nurse much more than "2+ edema".</p>
<p><strong>Both legs</strong> swollen suggests heart, kidney or liver disease, poor veins, long sitting, or a medication such as amlodipine. <strong>One leg</strong> swollen (<a href="#fig-dvt">{{ref:dvt}}</a>) suggests a clot, an infection, an injury or blocked lymph flow.</p>
''' + box("safety", "A possible clot in the leg", '''<ul>
<li>No single sign can confirm or rule out a DVT (Goodacre et al., 2005). A physician or nurse practitioner combines the signs with the risk factors in a score, and orders a test.</li>
<li><strong>Homans' sign</strong> (calf pain when the foot is bent up) is still charted in some places. It should not be used to confirm or to rule out a DVT (Pennisi &amp; Costa, 2026). Measure both calves instead. A difference of 3 cm or more, 10 cm below the bump under the knee, is part of the score (Guidelines and Protocols Advisory Committee [GPAC], 2024).</li>
<li><strong>Never massage a calf that may have a clot.</strong> The evidence is mostly case reports. In one, a pregnant woman collapsed with a massive clot in the lungs during a leg massage (Sutham et al., 2020). The harm is so serious that the rule stands.</li>
<li><strong>Call for emergency help</strong> for sudden shortness of breath, chest pain, coughing blood or collapse. The clot may have reached the lungs.</li>
</ul>''') + '''
''' + box("life", "Circulation at different ages", '''<ul>
<li><strong>Infants and children:</strong> press on the breastbone or forehead if the hands are cold. In a child, 3 seconds or more is a warning sign of shock or fluid loss (Section 20.5). Feel the brachial pulse in a baby.</li>
<li><strong>Pregnancy and the weeks after birth:</strong> some ankle swelling is common. Sudden swelling of the face and hands with a headache can be pre-eclampsia. The risk of a clot is higher, so one swollen leg is urgent.</li>
<li><strong>Older adults:</strong> refill is slower, and foot pulses can be hard to feel. Thin, shiny, hairless skin, thick nails and pain when walking suggest narrowed arteries. Protect the heels.</li>
</ul>''') + '''
<h2 id="{ID}-angio">After an angiogram: check the site, and then the limb</h2>
<p>For an angiogram or a cardiac catheterization, a tube goes into an artery at the wrist (radial) or the groin (femoral). Afterward, two things can go wrong. The artery can bleed, or it can block. So each check has two parts: the site, and the limb past the site. Your order set says how often to check, how long the client stays in bed, and when a wrist band comes off.</p>
<p><strong>At each check</strong></p>
<ul>
<li><strong>Look at the site and feel it.</strong> A small, soft lump or bruise is common. A lump that suddenly gets bigger or harder is not (Vancouver Coastal Health [VCH], n.d.). Look under the client too, because blood runs down and pools behind the hip. Mark the edge of a bruise with a pen.</li>
<li><strong>Check the limb past the site:</strong> pulse, warmth, colour, feeling and movement. Compare it with the other side, and with the check before the procedure.</li>
<li><strong>Ask about pain.</strong> After a groin site, new pain in the back, belly or groin can mean bleeding behind the abdomen, where you cannot see it. In a study of 26 clients with this bleed, 92% had low blood pressure, 58% were sweating and 46% had groin pain (Farouque et al., 2005). The dressing can be dry.</li>
<li><strong>Remember the contrast dye.</strong> An allergic reaction can start an hour or more later, and the dye can harm the kidneys (Fresenius Kabi Canada, 2024). Watch for hives, and call for help at once for wheezing or swelling of the face or throat. Offer fluids if allowed, and watch the urine output. Tell the prescriber about kidney disease or metformin, which may have to be held.</li>
<li><strong>Do not rely on vital signs alone.</strong> Take them as ordered. But a review of 20 articles found little proof that frequent pulse and blood pressure checks find site problems early. It supported looking at the site often, and teaching the client what to report (Clark &amp; Hyrkas, 2024).</li>
</ul>
<p><strong>A wrist site with a pressure band.</strong> The band should stop the bleeding without stopping the blood flow to the hand. Check the pulse past the band, and put the oximeter on the thumb or index finger of that hand. If the waveform is flat, call now. A good waveform shows that the hand is getting blood, but the blood may come through the ulnar artery while the radial artery is blocked. To test this, a trained nurse presses the ulnar artery closed and watches whether the waveform stays (Jirous et al., 2020). Forearm pain can be the first sign of bleeding into the arm, which can lead to compartment syndrome (Section 6.7). The client does not push up from a chair with that hand for 24 hours (Nova Scotia Health, 2026). In Nova Scotia, only RNs look after these bands. Follow your policy and the order for letting air out.</p>
<p><strong>A groin site.</strong> The client keeps that leg straight, and presses on the dressing to cough or sneeze (VCH, n.d.). Offer a bedpan or urinal, so that nobody gets up too early.</p>
''' + box("safety", "If the site bleeds", '''<ol><li><strong>Press hard with a gloved hand, and call for help.</strong> Do not leave to get supplies. Do not only add gauze on top.</li><li><strong>Lay the client flat</strong> if it is the groin.</li><li><strong>Keep pressing without lifting to look.</strong> For the groin, press slightly above the hole in the skin from the start, for at least 10 minutes before you check (London Health Sciences Centre, 2000). One Canadian health authority teaches clients to press for a full 15 minutes (VCH, n.d.).</li><li><strong>Someone else</strong> takes the vital signs and calls the prescriber or the rapid response team (Section 19.1).</li></ol><p><strong>If a wrist bleeds with the band on,</strong> press by hand and call the prescriber. Tighten the band only as the order or policy says.</p><p>Call at once, without waiting for bleeding that you can see, for low blood pressure, new back or belly pain, or a limb that is cold, pale, numb or without a pulse.</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
''' + sbar("\"This is Olena, RPN on Rehab. Gerald Commanda, date of birth September 22, 1953, may have a clot in his left leg.\"",
 "\"He had a hip replacement 12 days ago. He has been walking less this week because of pain.\"",
 "\"His left calf is 41 cm around and his right is 37 cm, both measured 10 cm below the knee. The left is warm, darker and tender. Foot pulses are equal. He has no chest pain or shortness of breath. SpO₂ is 96%.\"",
 "\"Please see him today. Does he need an ultrasound? He is resting with the leg supported, and I have told the team not to massage it. Should he stay off his feet until you have seen him?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-11 0840. Legs same size and colour, warm to toes both sides. Dorsalis pedis and posterior tibial pulses 2/3 both sides. Capillary refill 2 s in both great toes, at heart level. Pitting edema both ankles: 3 mm, gone in 10 s, up to 8 cm above ankle bone; unchanged since yesterday. Ankles at marked line 25 cm right, 25.5 cm left. No calf pain, no wounds. Heels intact. ——— O. Hrynkiw, RPN")

DEL = skill_open(
 '<p><strong>Delirium</strong> is a sudden change in attention and thinking. It starts over hours or days, comes and goes, and has a physical cause, such as infection, a medication, low oxygen, pain, constipation or a full bladder. It is a medical emergency, it is common, and it is often missed. It can often be reversed if someone finds it. Screening with a short, tested tool is how nurses find it.</p>',
 "Screening, not diagnosis", SCOPE + "A screening tool does not diagnose. It tells you that the client needs a medical assessment (CCSMH, 2024). Ask for it now. Use the tool that your agency has chosen, and take its training. The Confusion Assessment Method (CAM) is protected by copyright, so this page describes how it works but does not reproduce it.</p>",
 ["The agency's delirium screening tool", "Hearing aids, glasses and dentures, on the client", "An interpreter if needed", "The client's usual thinking and function, from the chart and the family", "A quiet place"]) + '''
<h2 id="{ID}-three">Delirium, dementia or depression?</h2>
''' + table("Table 6.23 Comparing delirium, dementia and depression", ["", "Delirium", "Dementia", "Depression"], [
 ["Starts", "Over hours to days", "Over months to years", "Varies, often over weeks"],
 ["Through the day", "Comes and goes", "Mostly steady", "Often worse in the morning"],
 ["Attention", "<strong>Poor</strong>", "Normal until late in many types", "May be poor, but effort helps"],
 ["Alertness", "Drowsy, or restless and jumpy", "Normal until late", "Normal"],
 ["What it means", "<strong>Act now</strong>", "Plan care, and watch for delirium on top", "Assess mood and safety"]],
 "Based on CCSMH (2006). One person can have all three. A client with dementia is at high risk of delirium. If you cannot tell which it is, treat it as delirium first (NICE, 2023a).") + '''
<p><strong>Three forms.</strong> In <strong>hyperactive</strong> delirium, the client is restless, agitated or sees things that are not there. In <strong>hypoactive</strong> delirium, the client is quiet, sleepy and slow. This form is easily missed, because the client causes no trouble. In the <strong>mixed</strong> form, the client moves between the two (CCSMH, 2024).</p>
<h3 id="{ID}-mental">A quick mental status check</h3>
<p>You can do this with any client, during an ordinary conversation. It describes how the person looks, feels and thinks today. It is not a diagnosis (Ernstmeyer &amp; Christman, 2025). Compare what you find with the client's usual.</p>
<ul>
<li><strong>Look.</strong> Is the client alert or drowsy? Restless, or very slow? Do the clothing and self-care fit the day and the place? Does the face match the words? Eye contact varies with culture.</li>
<li><strong>Listen.</strong> Is the speech fast, slow, loud or very brief? Do the ideas follow each other, or jump about? Is there a belief that does not fit the facts, and that nothing will change?</li>
<li><strong>Ask.</strong> "How has your mood been?" "What is the date, and where are we?" "Have you seen or heard things that other people could not?" If the answer is yes: "What do you hear? Does it tell you to do something?" Then ask, "What do you think is causing this?" If the mood is low, or you are worried, ask directly about suicide (Section 18.6).</li>
<li><strong>Report now, and stay with the client,</strong> for thoughts of suicide or of hurting someone, a voice that tells the client to do harm, or a sudden change in alertness or thinking. Report the same day if a strange belief, a voice, very fast speech or a very low mood is new.</li>
</ul>
<p>Voices and beliefs feel real to the person. Do not argue, and do not agree. Say, "I don't hear the voice, but that must be frightening for you." Chart the client's own words and what you saw, not a label. <strong>Do not blame a known mental illness for a sudden change.</strong> A client with schizophrenia can also have delirium, so screen as you would for anyone.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.24 Screening for delirium (★ critical step)", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Make sure that the client's hearing aids and glasses are on, and that pain has been treated. Call an interpreter if needed.", "A person who cannot hear you, or who does not share your language, will seem confused. If language alone stops you from testing, chart which items you could not do. Do not give points for them.", CC + "; " + FAT),
 (False, "Ask someone who knows the client, \"Are they more confused or more drowsy than usual? Since when?\" Read the notes from the last few days.", "A sudden change is the key feature, and the client often cannot tell you about it.", FAT + "; NICE (2023a)"),
 (False, "Choose a quiet time and place. Sit down. Explain: \"I am going to ask some questions that we ask many people. Some are easy, and some are hard.\"", "Noise breaks attention. A test without warning can insult or frighten.", STD),
 (True, "Watch how awake the client is, before and during the talk. Are they alert, drowsy, hard to wake, or restless?", "Changed alertness in a hospital client is very likely to be delirium.", CC + "; " + FAT),
 (True, "Test <strong>attention</strong> with your tool's task, such as saying the months of the year backwards from December. Do not just chat.", "Poor attention is the core of delirium. It does not show in small talk.", FAT + "; Inouye et al. (1990)"),
 (False, "Test orientation and thinking as your tool says. Listen for rambling, jumping between ideas, or answers that make no sense.", "Muddled thinking is another feature.", "Inouye et al. (1990)"),
 (False, "Ask gently, \"Have you seen or heard anything strange? Do you feel frightened?\"", "Clients often hide hallucinations. Fear makes everything worse.", FAT),
 (False, "Score the tool as it is written. If the client cannot do a task because they are too drowsy or inattentive, score it as the tool tells you. Do not leave it out.", "Being unable to take the test is itself a finding.", FAT),
 (True, "<strong>If the screen is positive, tell the physician or nurse practitioner now.</strong> Take the vital signs, SpO₂ and blood glucose, and do the checks in the safety box.", "Delirium is a sign of a physical illness that needs to be found.", CC),
 (True, "If the screen is negative but you or the family are worried, report that too, and screen again later.", "Delirium comes and goes. A clear moment does not rule it out.", CC + "; " + FAT),
 (False, "Explain to the client and family: \"This is called delirium. It is common, it has a physical cause, and it usually gets better.\" Ask them to visit and to bring familiar things.", "Families are often frightened. A known face is calming.", "NICE (2023a); " + CC),
 (False, "Complete the after-care routine (Section 1.1), and start the fall precautions (Section 18.1). Chart the tool, the score and the change from usual. Screen again as your agency sets, usually once a shift or once a day.", "The score shows the next nurse whether the client is better or worse.", "Agency policy; NICE (2023a)"),
]) + '''
<h2 id="{ID}-cam">How the CAM works</h2>
{{tab:cam}}
<p>The CAM asks the nurse to decide whether each of four features is present. The screen is positive when <strong>features 1 and 2 are both present, with either 3 or 4</strong> (Inouye et al., 1990). When the results of seven high-quality studies were combined, it found 94% of cases, and was right about 89% of people without delirium (Wei et al., 2008). It works this well only when the nurse is trained, and does a short test of thinking first. Judging from an ordinary conversation misses cases.</p>
<p>In Canada, the <strong>3D-CAM</strong>, a short form with set questions, is recommended (CCSMH, 2024). It can start with two items: the day of the week, and the months backwards. If both are correct, the full form may not be needed. In intensive care, use the CAM-ICU, which works for clients who cannot speak.</p>
<h2 id="{ID}-4at">A free tool: the 4AT</h2>
<p>The 4AT takes about 2 minutes, needs no special training, and is free to use. In a review of 17 studies, it found 88% of cases, and was right about 88% of people without delirium (Tieges et al., 2021). NICE (2023a) recommends it outside intensive care.</p>
''' + table("Table 6.26 The 4AT (0 to 12 points)", ["Item", "What you do", "Points"], [
 ["1. Alertness", "Watch the client. If asleep, wake them with your voice or a light touch. Ask for name and address.", "Alert, or sleepy for less than 10 seconds and then normal: 0. Clearly abnormal: 4"],
 ["2. AMT4 (Abbreviated Mental Test)", "Ask for age, date of birth, place (hospital or building), and current year.", "No mistakes: 0. One: 1. Two or more, or cannot be tested: 2"],
 ["3. Attention", "\"Please tell me the months of the year in backwards order, starting at December.\"", "7 or more months correct: 0. Starts but fewer than 7, or refuses: 1. Cannot be tested: 2"],
 ["4. Sudden change", "From the family, notes or staff: a change in alertness or thinking in the last 2 weeks that is still present in the last 24 hours, or that comes and goes", "No: 0. Yes: 4"]],
 "<strong>4 or more: possible delirium. 1 to 3: possible cognitive impairment. 0: delirium is unlikely, but still possible if the history is incomplete.</strong> Adapted and shortened from MacLullich (2026), the4AT.com, licensed under CC BY 4.0. Use the full official form in practice.") + box("safety", "Positive screen: look for the cause, and keep the client safe", '''<ul>
<li><strong>Check now:</strong> airway and breathing, SpO₂, temperature, blood pressure, blood glucose, pain, bladder (scan it), last bowel movement, hydration, and signs of infection.</li>
<li><strong>Look at the medications</strong> with the pharmacist or prescriber. Opioids, sedatives, and drugs with anticholinergic effects, such as diphenhydramine and oxybutynin, are common causes (CCSMH, 2024). Ask about alcohol. Withdrawal is treated differently.</li>
<li><strong>Treat the person:</strong> hearing aids and glasses on, lights on by day and off at night, clock in view, out of bed if safe, drinks in reach if allowed, the same staff, and family at the bedside. Remove tubes that are not needed.</li>
<li><strong>Do not argue, and do not restrain.</strong> Using restraints to control wandering or to prevent falls is not justified (CCSMH, 2024; Section 18.3). Antipsychotic medication is not routine. It is for severe distress or danger only.</li>
</ul>''') + box("rn", "Consent when thinking comes and goes", '''<p>Delirium changes from hour to hour, and so can the client's capacity to consent. Ontario law says so directly: a person may be incapable of deciding about a treatment at one time and capable at another. If a substitute decision-maker has consented and the client then becomes capable, the client's own decision counts (<em>Health Care Consent Act, 1996</em>, ss. 15 and 16).</p>
<ul>
<li><strong>Assess for this decision, now.</strong> Do not use this morning's answer, the 4AT score or a diagnosis of dementia as proof of incapacity. Can the client understand the information and see what could happen with each choice?</li>
<li><strong>Use the clear times.</strong> If the treatment can wait, ask when the client is at their best, with hearing aids, glasses and an interpreter.</li>
<li><strong>Check again before a planned procedure.</strong> If the client is now capable and says no, the substitute's consent no longer stands. Stop, and tell the person who proposed the treatment.</li>
<li><strong>Lead the search for the cause.</strong> Put the medication list, the last few days of fluid balance, the results and the time of the change side by side. Then tell the physician which cause you think fits best.</li>
</ul>''') + box("life", "Confusion at different ages", '''<ul>
<li><strong>Children:</strong> delirium happens in very sick children too. Ask the parent, "Is this how your child usually is?" Units use special pediatric tools.</li>
<li><strong>Adults:</strong> think of alcohol or drug withdrawal, infection, low blood glucose and head injury.</li>
<li><strong>After birth:</strong> sudden confusion, mania or strange beliefs can be postpartum psychosis, an emergency.</li>
<li><strong>Older adults:</strong> screen on admission, after surgery, and with any change. New confusion is never "just old age".</li>
</ul>''') + '''
<h2 id="{ID}-prevent">Preventing delirium</h2>
<p>Delirium can often be prevented, and most of the work is ordinary nursing care. In a review of 14 trials, several simple measures given together lowered the number of hospital clients who developed it from about 18 in 100 to about 10 (Burton et al., 2021).</p>
<p><strong>Who is at risk?</strong> Anyone who is 65 or older, or who has dementia or another problem with thinking, a broken hip, a severe illness, delirium in the past, or a problem with alcohol or other substances (Ontario Health, 2021). Look for these on admission, chart them, and pass them on at each handover.</p>
<p><strong>What to do from the first day.</strong> Choose what fits the client (Ontario Health, 2021):</p>
<ul>
<li><strong>Orient.</strong> Say the day, the place and your name as part of each visit. Keep a clock and a calendar in view.</li>
<li><strong>Help the client to see, hear and chew.</strong> Glasses on, hearing aids working, dentures in.</li>
<li><strong>Protect sleep.</strong> Daylight by day, and low light and little noise at night. Ask the team which night checks can wait.</li>
<li><strong>Move.</strong> Help the client to walk. If they cannot, do range-of-motion exercises.</li>
<li><strong>Offer drinks and food</strong> through the day, if they are allowed.</li>
<li><strong>Keep to a toileting routine.</strong> Prevent constipation. Question a urinary catheter that has no clear reason.</li>
<li><strong>Treat pain,</strong> and ask for a medication review.</li>
<li><strong>Bring in people and interests.</strong> Family visits, music, reading, a crossword. Avoid room changes, and avoid restraints.</li>
</ul>
<p>Do not rely on one measure. The benefit was shown for several together. Orientation, activities for the mind and better sleep had the clearest link with less delirium (Burton et al., 2021). If delirium starts anyway, keep going: the same care helps to manage it (Ontario Health, 2021).</p>
<h2 id="{ID}-talk">Talking with a client who has dementia</h2>
<p>Your assessment is only as good as the conversation. The person can lose words, but still feel how you speak to them. What they say and do has meaning, even when it is hard to follow (Alzheimer Society of Canada, n.d.).</p>
<ul>
<li><strong>Set up first.</strong> Turn off the television. Check that glasses are clean and on, and that hearing aids work.</li>
<li><strong>Come from the front,</strong> at eye level. Say who you are each time, and use the name that the person prefers.</li>
<li><strong>Say one short thing at a time,</strong> slowly and calmly. Then wait. Count to ten in your head before you say it again, in the same words.</li>
<li><strong>Ask questions that need only a yes or a no,</strong> or offer two choices: "Tea or juice?" (Alzheimer Society of Canada, 2016).</li>
<li><strong>Show as well as tell.</strong> Hold up the cuff, or touch your own arm first.</li>
<li><strong>Connect, do not correct.</strong> If a client asks for her mother, who died long ago, do not argue, and do not break the news again. Answer the feeling: "You miss her. Tell me about her."</li>
<li><strong>Never talk over the person,</strong> or use baby talk. They may understand more than they can say.</li>
<li><strong>If the person pulls away or shouts, stop.</strong> Step back, and look for pain, fear, cold or a full bladder. Try again in 10 minutes. Care that can wait should wait.</li>
</ul>
<p>Ask the family what the person likes, fears and used to do, and write it where the whole team can see it. In a second language, people often go back to the first one that they learned (Alzheimer Society of Canada, 2016), so ask about an interpreter. A sudden change is not "just the dementia". Screen for delirium.</p>
<h2 id="{ID}-aphasia">Talking with a client who has aphasia</h2>
<p><strong>Aphasia</strong> is trouble with language after damage to the brain, most often from a stroke. The person may not find words, or may not follow yours. It does not take away intelligence (MyHealth.Alberta.ca, 2026). Aphasia that starts suddenly is a sign of stroke: call at once.</p>
{{fig:commboard}}
<ul>
<li><strong>Say that you know:</strong> "I know that you know what you want to say. Take your time."</li>
<li><strong>If words will not come:</strong> wait. Do not finish the sentence unless the person asks. Ask yes-or-no questions, or ask them to point (<a href="#fig-commboard">{{ref:commboard}}</a>), show or write. Then say back what you understood: "Your left arm hurts. Yes?"</li>
<li><strong>If your words do not get through:</strong> say one short thing, and pause. Write the key word in large letters, draw it, or point to the object. Do not raise your voice.</li>
<li><strong>Test the yes and the no.</strong> Some people say "yes" and mean "no". Ask something that you both know, such as "Are we in a hospital?", and turn a question around to check it.</li>
<li><strong>Tiredness makes it worse,</strong> so plan the important talks for the morning. Ask for a speech-language pathologist.</li>
</ul>
<p>These habits can be learned. In a controlled trial, people who had training in them were better at showing what their partner with aphasia knew (Kagan et al., 2001). A client with aphasia may still be able to consent. Give them the help to show it before anyone says that they cannot (Section 1.3).</p>
<h2 id="{ID}-report">What to report</h2>
''' + sbar("\"This is Anjali, RPN at Maple Grove long-term care. I am calling about Ruth Rosenberg, date of birth December 2, 1938. Her delirium screen is positive.\"",
 "\"She has mild dementia, but knows her family and dresses herself. She started oxybutynin 5 days ago.\"",
 "\"Since last night she has been very sleepy, and sees insects on the wall. Her 4AT score is 12: alertness 4, AMT4 2, attention 2, sudden change 4. Temperature is 37.2 °C, SpO₂ 95%, blood glucose 6.8 mmol/L. Her abdomen is full above the pubic bone, and the bladder scan shows 620 mL.\"",
 "\"I think that she is in urinary retention, perhaps from the new medication. Can you give an order now to drain her bladder, and review the oxybutynin today?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-13 1330. Daughter says client has been \"not herself\" since yesterday evening: loses track when talking, better at some times than others. Usually plays cards and manages own money. Hearing aids and glasses on. 4AT = 8 (alertness 0, AMT4 2, attention 2, sudden change 4). Vital signs, SpO₂ and glucose on flow sheet. Pain 0/10. Last stool 4 days ago. Dr. Eze informed at 1340; new orders received. Falls precautions started. Delirium explained to daughter, who will stay this evening. ——— A. Menon, RPN")

SWAL = skill_open(
 '<p>A stroke can weaken the muscles and reflexes of swallowing (<a href="#fig-throat">{{ref:throat}}</a> shows the throat). Trouble swallowing is called <strong>dysphagia</strong>. Food, fluid or saliva can then go into the lungs (<strong>aspiration</strong>; see <a href="#fig-swallow_steps">{{ref:swallow_steps}}</a> for a normal swallow), sometimes with no cough at all. A swallowing screen is a short, pass-or-fail check, done before the client has <em>anything</em> by mouth. It does not say what is wrong with the swallow. It sorts clients into "can start, with care" and "needs an expert first".</p>{{fig:throat}}',
 "Agency policy decides who may screen", "<p>Screening is not a controlled act, but Canadian stroke guidelines say that it must be done by someone <strong>trained to use a validated tool</strong> (HSF, 2022). RNs and RPNs may do it if their agency allows it, and if they have finished the training for that tool. If you are not trained, your job is just as important: keep the client nothing by mouth, and find someone who is. Screening tools such as the Toronto Bedside Swallowing Screening Test (TOR-BSST) are licensed. This page does not reproduce any of them.</p>",
 ["The agency's validated screening tool", "Water and a cup or spoon, as the tool says", "Suction, set up and tested", "Penlight and gloves", "Mouth care supplies (Section 4.3)", "Pulse oximeter (Section 5.9)", "\"Nothing by mouth\" sign"]) + '''
{{fig:swallow_steps}}
<h2 id="{ID}-rule">The rule: nothing by mouth until the screen is passed</h2>
{{tab:swallow}}
<p>The Canadian Stroke Best Practice Recommendations apply to <strong>every</strong> client with a stroke or a transient ischemic attack, however mild (HSF, 2022):</p>
<ul>
<li>Screen as soon as possible, ideally within 24 hours of arrival. Do not delay treatment of the stroke itself for it.</li>
<li>No food, fluid <strong>or oral medication</strong> until the screen is passed. Ask for another route.</li>
<li>If the screen is not passed, stay nothing by mouth and refer for a full swallowing assessment.</li>
<li>Keep watching after a pass. The client's condition can change in the first hours.</li>
</ul>
<p>In a study of 11,093 people with a stroke, pneumonia developed in 10.0% of those who failed the screen, and in 1.5% of those who passed it (Ouyang et al., 2020).</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 6.28 Bedside swallowing screen (★ critical step). Your agency's tool comes first if it differs.", [
 (False, "Complete the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (True, "Put up a \"nothing by mouth\" sign. Tell the client, the family and the whole team why.", "Families bring drinks out of kindness. One sip can be aspirated.", HSF),
 (False, "Check that you are trained in this tool. If not, stop here and find someone who is.", "The tool is only accurate in trained hands.", HSF),
 (True, "Check that the client is awake, can sit upright, and can follow the screen. If not, wait. Stay nothing by mouth, and try again later.", "Less alertness and attention make swallowing less safe.", "HSF (2020)"),
 (True, "Sit the client fully upright, with the head in the middle and support for the weak side.", "Gravity and a steady head make swallowing safer.", "HSF (2020)"),
 (False, "Have working suction ready. Note the voice, breathing and SpO₂ before you start.", "You need to be able to clear the airway, and to notice a change.", STD),
 (False, "Clean your hands and put on gloves. Give mouth care. Look for food, dryness, sores and drooling. Put in dentures if they fit. Take off the gloves and clean your hands. Then ask the client to speak, to cough, and to move the tongue from side to side.", "A clean mouth carries less bacteria into the lungs. A weak cough, slurred speech or a wet voice is a warning.", "HSF (2020)"),
 (False, "Give the tool's test amounts of water, exactly as written. Do not skip, add or guess.", "The tool was tested with these amounts, in this order.", "Agency tool"),
 (False, "Watch the neck rise with each swallow. Then have the client say \"ah\", and listen. Keep watching for at least 1 minute after the last sip.", "Coughing or choking, with or without a wet voice, suggests that water went into the airway. Most water tests also check 1 minute after the swallow.", "Brodsky et al. (2016)"),
 (True, "<strong>Stop at the first sign of trouble.</strong> That is a fail, even if the next sip goes well. Clear the mouth, check breathing and SpO₂, and stay with the client.", "Coughing, choking or a wet voice is the sign that the test looks for. A second chance is a second risk.", "Brodsky et al. (2016); " + HSF),
 (True, "<strong>Fail:</strong> nothing by mouth. Tell the physician or nurse practitioner, refer to a speech-language pathologist, and ask for other routes for medication and fluid.", "The client still needs medication, water and food.", HSF),
 (False, "<strong>Pass:</strong> tell the provider, and get the diet order. Sit with the client for the first meal (Section 8.1).", "A screen can miss silent aspiration.", HSF),
 (True, "Screen again if the client becomes drowsier, has new stroke signs, coughs at meals, or gets a fever or wet chest. Chart the tool, time and result, and complete the after-care routine (Section 1.1).", "Swallowing can get worse after a pass.", HSF),
]) + table("Table 6.29 Signs that swallowing may not be safe", ["When", "What you may see or hear"], [
 ["Before eating", "Drowsiness, drooling, slurred speech, a weak cough, a facial droop, a hoarse or wet voice"],
 ["During", "Coughing, choking, throat clearing, food left in the cheek, many swallows for one mouthful, a change in colour or breathing"],
 ["After", "Wet or gurgling voice, coughing within a minute, food coming back, tiredness"],
 ["Over days", "Fever, chest infections, weight loss, dehydration, meals that take very long"]],
 "Based on HSF (2020, 2022).") + box("safety", "Two common mistakes", '''<ul>
<li><strong>"They can have their pills with a little applesauce."</strong> No. Pills by mouth wait until the screen is passed (HSF, 2022). Call for another route or a delay.</li>
<li><strong>"The gag reflex is there, so they can eat."</strong> A gag reflex is not a swallowing screen. Use the validated tool. Some clients aspirate with no cough and no change in voice (HSF, 2022).</li>
</ul>''') + box("deeper", "Which tool is best?", '''<p>No single one. A Cochrane review looked at 37 screening tests used after a stroke, and could not name a best one. Most studies were small or had weaknesses (Boaden et al., 2021). The TOR-BSST (water only) and the Gugging Swallowing Screen (water and other textures) were among the better performers. A good screen is set up to miss almost no one, so some clients who fail turn out to swallow well. That is the price of safety, and a reason to ask for the full assessment quickly, so that nobody goes hungry without need.</p>''') + box("life", "Swallowing at different ages", '''<ul>
<li><strong>Infants and children:</strong> stroke tools are not made for them. Coughing, colour change or long feeds need a referral to a feeding specialist.</li>
<li><strong>Adults:</strong> surgery or radiation of the head and neck, Parkinson disease, multiple sclerosis and recent removal of a breathing tube can all affect swallowing. Ask whether your tool may be used for them.</li>
<li><strong>Older adults and clients with dementia:</strong> swallowing slows with age, and delirium makes it worse. Some clients choose to eat, knowing the risk. This is a decision for the client, or their substitute decision-maker, with the team.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Dysphagia precautions, safe feeding and thickened fluids are in Section 8.2.</p>
''' + sbar("\"This is Emmanuel, RN on the Stroke Unit. Lucia Ferraro, date of birth April 11, 1949, did not pass her swallowing screen at 1120.\"",
 "\"She was admitted this morning with a left-sided stroke. She has been nothing by mouth since she arrived.\"",
 "\"She was awake and upright. After the second teaspoon of water she coughed, and her voice is now wet. SpO₂ is 95%, the same as before. Her chest sounds clear.\"",
 "\"She is staying nothing by mouth. Please refer her to speech-language pathology today. She is due for aspirin and metoprolol at noon: which route would you like? Does she need IV fluids?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-08-16 1120. Swallowing screen done with agency tool by trained RN. Awake, sitting at 90 degrees, mouth care given first. Coughed after second teaspoon of water; voice wet afterward. Screen stopped: NOT PASSED. SpO₂ 95% before and after. Remains nothing by mouth; sign at bedside; client and husband told why. Dr. Holmgren informed at 1125. Speech-language pathology referral sent. Aspirin ordered rectally. ——— E. Tetteh, RN")
