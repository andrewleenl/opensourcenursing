from lib import steps, box, table, doc, sbar, skill_open

YANKAUER = skill_open('''<p><strong>Oropharyngeal suction</strong> clears saliva, mucus, blood, food or vomit from the mouth, so that the client does not breathe it in. The nurse uses a rigid, curved plastic tip with large holes, called a <strong>Yankauer</strong> (<a href="#fig-yankauer">{{ref:yankauer}}</a>). It works for clients who cannot swallow, spit or turn their head, such as someone after a stroke, after a seizure or near the end of life.</p>
<p>It does not clear the lungs or the lower throat. For that, the client needs to cough (Section 16.1), or needs another kind of suction (Sections 16.5 and 16.7).</p>''',
"not a controlled act while the tip stays in the mouth",
'''<ul>
<li>Suction of the mouth is <strong>not a controlled act</strong>, because the tip does not go beyond the larynx. The law does not require an order for it, but your agency may. Agencies may also teach families and unregulated care providers to do it for a client whose needs are stable.</li>
<li>A <strong>flexible catheter through the nose</strong> is a controlled act (Section 16.5).</li>
<li>A client who needs mouth suction often may be choking on their own secretions. Ask for a swallowing assessment, and keep them from eating and drinking until it is done (Section 6.10).</li>
</ul>''',
["Wall suction or a portable unit, with a canister and connecting tubing", "Yankauer suction tip, kept clean and covered between uses", "Water in a clean basin or cup, to clear the tubing", "Clean gloves, medical mask and eye protection; gown if splashes are likely", "Towel or pad, tissues, and mouth care supplies (Section 4.3 or 4.4)", "Pulse oximeter, and oxygen if the client is already on it"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.10 Oropharyngeal suction with a Yankauer (★ critical step)", [
 (True, "At the start of every shift, check the suction at the bedside (<a href=\"#fig-wall_suction\">{{ref:wall_suction}}</a>): canister, lid, tubing and tip in place, and a strong pull when you block the end.", "When the client vomits, it is too late to look for a missing piece.", "College of Respiratory Therapists of Ontario (2010): every day, at home; WA Country Health Service (2019): every shift"),
 (False, "Do the before-care routine (Section 1.1).", "Sets up safe care.", "Section 1.1"),
 (False, "Explain the noise and the feeling. Ask the client to cough first, if they can.", "A cough brings mucus up to where the tip can reach it. It may be all that they need.", "WA Country Health Service (2019); Doyle &amp; McCutcheon (2015)"),
 (False, "Assess: gurgling, drooling, pooled fluid, breathing and SpO₂. Look for loose teeth, sores, stitches or recent mouth or throat surgery.", "Suction only when there is something to clear. After mouth or throat surgery, ask the surgeon first.", "Unified Referral and Intake System [URIS] (2015), a Manitoba guideline for children; Doyle &amp; McCutcheon (2015), for recent surgery and what to look for in the mouth"),
 (True, "Position: sit a client who is awake partly upright with the head turned to the side. Lay a client who is drowsy or unconscious <strong>on their side</strong>, facing you.", "Fluid runs out of the mouth instead of into the lungs.", "Djärv et al. (2025), for the side position; Doyle &amp; McCutcheon (2015); Ernstmeyer &amp; Christman (2023b)"),
 (False, "Put on gloves, mask and eye protection. Place the towel under the chin.", "Suction splashes.", "PIDAC (2025b)"),
 (False, "Set the suction to the agency level. Adult policies range from 80 to 150 mmHg. Use the lowest level that clears the mouth. Block the tubing to read the gauge, then test with a little water.", "Too little does not clear. Too much tears the lining of the mouth.", "WA Country Health Service (2019): 80 to 150; Doyle &amp; McCutcheon (2015); Ernstmeyer &amp; Christman (2023b)"),
 (False, "Leave nasal prongs on. If the client has a mask, lift it off only for the pass.", "Oxygen falls fast in a sick client.", "WA Country Health Service (2019), for low oxygen during suction; Doyle &amp; McCutcheon (2015), for the prongs and mask"),
 (True, "Slide the tip in along the side of the mouth (<a href=\"#fig-yank_where\">{{ref:yank_where}}</a>). Follow the gums and the pockets of the cheeks. <strong>Stay off the back of the throat, and never force the tip between the teeth.</strong>", "Touching the back of the throat makes the client gag and vomit.", "URIS (2015); Saskatchewan Health Authority (2026); WA Country Health Service (2019)"),
 (False, "Cover the hole on the handle to start the suction. Keep the tip moving.", "A still tip grabs the cheek or tongue and bruises it.", "URIS (2015); Saskatchewan Health Authority (2026); Doyle &amp; McCutcheon (2015)"),
 (True, "Stop after 10 to 15 seconds at most. Put the oxygen back. Let the client rest for 30 seconds to 1 minute.", "Suction removes air as well as mucus.", "URIS (2015): 15 seconds; WA Country Health Service (2019): 10 to 15 seconds; Doyle &amp; McCutcheon (2015), for the rest"),
 (False, "Suck up water to clear the tubing. Repeat only if you still hear or see fluid.", "Dried mucus blocks the tubing.", "URIS (2015); WA Country Health Service (2019); Doyle &amp; McCutcheon (2015)"),
 (False, "Give mouth care. Check the breathing, breath sounds and SpO₂ again, and note the colour and amount.", "A clean mouth has fewer germs to breathe in. You need to know whether the suction worked.", "URIS (2015), for mouth care; WA Country Health Service (2019)"),
 (False, "Do the after-care routine. Cover the tip and keep it off the bed and floor. Change the tip and canister as your agency directs. Document.", "The next person needs a clean tip within reach.", "Agency policy"),
]) + '''
<p class="small">Source note: Steps 1, 8, 9, 11, 12 and 13 rest partly or fully on a standard from Western Australia, and steps 4 and 9 to 13 on a Manitoba guideline written for children. We found no Ontario or Canadian guideline on mouth suction for adults in December 2026.</p>
{{fig:wall_suction}}
{{fig:yankauer}}
{{fig:yank_where}}
<h3>Vomiting, and a client who is not awake</h3>
<p>Turn the client on their side first. Then suction. If the client is choking and cannot cough, speak or breathe, that is a different emergency: use back blows and abdominal thrusts, and call for help (Section 19.4). Do not push a suction tip blindly after an object. It can go deeper.</p>
''' + box("life", "mouth suction at every age", '''<ul>
<li><strong>Infants:</strong> use a bulb or a small soft device for the mouth first, then the nose. A baby breathes through the nose and may gasp when the nose is touched, which pulls in fluid from the mouth. Use lower pressure: no more than 100 mmHg for infants, and 80 mmHg for newborns (Ernstmeyer &amp; Christman, 2023b).</li>
<li><strong>Children:</strong> no more than 120 mmHg (Ernstmeyer &amp; Christman, 2023b). Let the child hold and test the tip. Check for loose baby teeth.</li>
<li><strong>Older adults:</strong> take out loose dentures. The lining of the mouth is thin, and blood thinners make it bleed.</li>
<li><strong>End of life:</strong> noisy, wet breathing often upsets the family more than the client. Turning the client and giving mouth care may help more than suction, which can be distressing. Follow the palliative care plan.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Call for help now if the client cannot keep their airway clear, if the SpO₂ stays low after suction, or if there is fresh blood that does not stop. Report the same shift: a new need for suction, food in the mouth long after a meal, cough or a wet voice after drinking, or sores in the mouth.</p>
''' + sbar("\"This is Anneliese, RPN on the stroke unit. Mr. Baldev Randhawa in bed 3 can't clear his own saliva, and I'm worried about aspiration.\"",
"\"He had a left-sided stroke two days ago. He has been on a minced diet since yesterday.\"",
"\"Since breakfast I've suctioned his mouth four times. There was egg in his right cheek an hour after he ate. His voice is wet. His temperature is 37.9, respirations 22, and SpO₂ 93% on room air.\"",
"\"I've stopped food and fluids by mouth. Could you assess his chest, and order an urgent swallowing assessment? What about his morning pills?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0820 Gurgling at mouth, unable to spit. Positioned on left side. Mouth suctioned with Yankauer at 120 mmHg, 2 passes, each under 10 s. Moderate amount of thin, clear saliva with food particles. No bleeding, mouth lining intact. SpO₂ 94% before, 96% after, on room air. Resp 18, no gurgling. Mouth care given. Suction set up and tested, tip covered at bedside. ——— A. Vogt, RPN")

NPSUCTION = skill_open('''<p><strong>Nasopharyngeal suction</strong> uses a soft, flexible catheter (<a href="#fig-suction_catheter">{{ref:suction_catheter}}</a>). It goes in through the nose to the <strong>pharynx</strong> (throat), to take out mucus that the client cannot cough up or swallow. It is for a client with a weak cough, wet noisy breathing and no artificial airway.</p>
<p>It is unpleasant, and it can do harm: low oxygen, a slow or irregular heartbeat, bleeding, vomiting and spasm of the airway. Try other things first. Sit the client up, treat pain, give fluids if allowed, and help them to cough or huff (Section 16.1).</p>
<p><strong>Nasotracheal suction</strong> goes further, through the larynx into the trachea. The risks are higher. Respiratory therapists, or nurses with special training, do it. This section stops at the pharynx.</p>{{fig:np_path}}''',
"a controlled act",
'''<ul>
<li>The catheter goes <strong>beyond the point in the nasal passages where they normally narrow</strong>. That is a controlled act authorized to RNs and RPNs (CNO, {y:scope}).</li>
<li><strong>In a hospital</strong> you always need an order or directive. <strong>Outside hospitals</strong>, RNs and RPNs who have the competence may initiate it to help a client with health management, if the employer agrees (O. Reg. 275/94, ss. 15, 15.1).</li>
<li>An RPN consults the RN or RRT when the client's oxygen level is unstable, or when the need for suction keeps growing.</li>
</ul>''',
["Order or directive", "Suction unit, canister and connecting tubing, tested", "Sterile flexible suction catheter; 10 to 14 French fits most adults, and the smallest one that clears is best", "Sterile gloves, or one sterile and one clean glove", "Sterile container with sterile water or normal saline", "Water-based lubricant", "Medical mask, eye protection and gown", "Oxygen, pulse oximeter and stethoscope", "Towel and tissues"]) + box("safety", "stop and ask before you put anything in the nose", '''<p><strong>Never</strong> pass a catheter through the nose if the client may have <strong>croup or epiglottitis</strong> (drooling, noisy breathing in, leaning forward). It can close the airway completely. Call for help.</p><p>For the problems below, <strong>stop, and ask the prescriber or RRT</strong> to weigh the risk (American Association for Respiratory Care [AARC], 2004):</p><ul><li>a blocked nose or a nosebleed</li><li>a recent injury to the head, face or neck</li><li>a bleeding problem</li><li>spasm of the larynx, or an irritable airway</li><li>a cold in the nose or throat (an upper respiratory infection)</li><li>wheezing from tight airways (bronchospasm)</li><li>surgery on the trachea or upper stomach</li><li>a heart attack.</li></ul><p>The AARC wrote this list for suction that goes into the trachea, but the catheter takes the same path through the nose. Ask too if the client takes a blood thinner or has had nose or throat surgery.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.11 Nasopharyngeal suction of an adult (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order. Agree on a signal for “stop”.", "The client cannot speak during the pass. A signal gives them control.", "CNO ({y:scope}); standard nursing practice"),
 (True, "Assess the need: wet sounds in the throat, a weak cough, breathing rate and effort, SpO₂ and pulse. Check the list of reasons not to do it.", "Suction when it is needed, never by the clock. Some clients could be badly hurt.", "AARC (2004)"),
 (False, "Sit the client partly upright, with the neck in a neutral position or tipped back slightly. Put on a mask, eye protection and a gown.", "A straight path is easier and hurts less.", "Ernstmeyer &amp; Christman (2023b); PIDAC (2025a)"),
 (True, "Set the suction at 100 to 150 mmHg for an adult. Use the lowest level that clears the mucus, and <strong>never more than 150</strong>.", "Higher pressure tears the lining and pulls more air out of the lungs.", "AARC (2004); Ernstmeyer &amp; Christman (2023b)"),
 (False, "Open the sterile supplies on a clean table. Pour sterile water into the sterile container. Squeeze lubricant onto the sterile field.", "Sterile gloves cannot touch a bottle.", "Ernstmeyer &amp; Christman (2023b)"),
 (False, "Give extra oxygen first as ordered, or ask for several deep breaths. Keep the oxygen close to the nose or mouth.", "The oxygen level falls during suction.", "AARC (2004); Ernstmeyer &amp; Christman (2023b)"),
 (False, "Clean your hands. Put on sterile gloves. The stronger hand holds the catheter and stays sterile.", "It keeps new germs out of the airway.", "PIDAC (2025b), for hand hygiene; Ernstmeyer &amp; Christman (2023b)"),
 (False, "Pick up the catheter with the sterile hand. With the other hand, pick up the suction tubing and connect it.", "The hand on the tubing is no longer sterile. It works the suction port.", "Ernstmeyer &amp; Christman (2023b)"),
 (False, "Measure from the nostril to the tip of the earlobe, without touching the client: about 13 to 15 cm in most adults. Wet the catheter and test it in the sterile water. Put lubricant on the first 5 to 8 cm.", "The length reaches the throat. A dry catheter scrapes.", "Ernstmeyer &amp; Christman (2023b); Hospital for Sick Children (2020), a guide for children, for how to measure"),
 (True, "Port open, <strong>no suction</strong>. Slide the catheter in gently along the floor of the nose (<a href=\"#fig-np_path\">{{ref:np_path}}</a>), to the length you measured.", "Suction on the way in grabs the lining.", "AARC (2004); Ernstmeyer &amp; Christman (2023b)"),
 (True, "If it stops, do not push. Turn it slightly, or use the other side.", "Force causes bleeding.", "AARC (2004); Ernstmeyer &amp; Christman (2023b)"),
 (False, "Watch the oximeter. Take the catheter out at once if the pulse slows, the SpO₂ falls sharply, the voice is lost, or hard coughing goes on.", "It may be in the larynx, or slow the heart.", "AARC (2004), for the pulse and SpO₂; standard nursing practice"),
 (True, "Cover the port and turn the catheter between your fingers as you take it out. Aim for 10 seconds. <strong>Never go over 15.</strong>", "Hold your own breath as a reminder: the client is short of air too.", "AARC (2004); Ernstmeyer &amp; Christman (2023b)"),
 (True, "Put the oxygen back. Watch the SpO₂, the pulse and the colour. <strong>Stop</strong> if the pulse slows, the SpO₂ falls, there is fresh blood, or the breathing turns noisy.", "The catheter can trigger the vagus nerve and slow the heart, or close the larynx.", "AARC (2004)"),
 (False, "Rinse the catheter. Let the client rest for 30 seconds to 1 minute. Repeat only if needed, up to three passes.", "The oxygen level needs time to recover.", "Ernstmeyer &amp; Christman (2023b)"),
 (False, "Suction the mouth last with the same catheter or a Yankauer. Never go from the mouth to the nose.", "Work from the cleaner area to the dirtier one.", "Standard nursing practice"),
 (False, "Pull the glove off over the coiled catheter. Return the oxygen to the ordered level. Assess again, give mouth and nose care, do the after-care routine, and document.", "Oxygen that was turned up for suction is often left up by mistake.", "Ernstmeyer &amp; Christman (2023b)"),
]) + '''
{{fig:suction_catheter}}
<p><strong>If a client needs this often,</strong> each pass hurts the same tissue again. Ask the RRT or prescriber about a soft nasal airway, and about the cause: pain, dry secretions, sedation, a swallowing problem, or a chest infection.</p>
''' + box("life", "nasopharyngeal suction at every age", '''<ul>
<li><strong>Infants and children:</strong> the most suction pressure is lower: newborns 60 to 80 mmHg, infants 80 to 100, and children 100 to 120 (AARC, 2004). Try saline drops and gentle suction at the tip of the nose first. Deep suction swells a small nose.</li>
<li><strong>Older adults:</strong> blood thinners and dry, thin lining make nosebleeds likely. Use plenty of lubricant.</li>
<li><strong>Confused clients:</strong> do not hold a client down by force. A calm helper, one hand held, and a short explanation each time work better. If the client refuses, stop and tell the prescriber.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Get help now for: an SpO₂ that does not come back within a minute or two, a slow or irregular pulse, high-pitched noisy breathing, bleeding that does not stop, or a client who becomes drowsy. Report the same shift: thicker mucus, a new colour or smell, a fever, or a need for suction more often than before.</p>
''' + sbar("\"This is Marisol, RN on 3 North. I stopped nasopharyngeal suction on Mr. Thaddeus Wren in bed 9, because his heart rate dropped.\"",
"\"He is 81, with pneumonia and a weak cough. Suction is ordered as needed. This was the second pass this shift.\"",
"\"His pulse went from 92 to 48 with the catheter in. I took it out at once and gave him oxygen. His pulse was back to 88 within 30 seconds. He is alert, his blood pressure is 124 over 70, and his SpO₂ is 93% on 3 litres. His throat still sounds wet.\"",
"\"I'm holding any more suction. Please come and assess him. Can the respiratory therapist and physiotherapist see him today about other ways to clear his chest?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1340 Wet, gurgling sounds in throat; weak cough does not clear. Resp 24, SpO₂ 92% on nasal prongs 2 L/min. Suction explained; client agrees and will raise left hand to stop. Five deep breaths, then suction through right nostril with 12 Fr catheter at 120 mmHg, 2 passes of 8 s, 1 min apart. Moderate thick, pale yellow mucus. Pulse 84–92. One streak of old blood, no active bleeding. 1346 Resp 20, SpO₂ 95% on 2 L/min, throat clear. Mouth care given. ——— M. Escobedo, RN")
