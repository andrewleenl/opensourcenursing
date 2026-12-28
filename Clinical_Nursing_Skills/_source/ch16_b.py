from lib import steps, box, table, doc, sbar, skill_open

BREATHING = skill_open('''<p>After surgery, pain, opioids and lying still make people take small breaths and swallow their cough. The small air sacs at the bottom of the lungs then close. This is <strong>atelectasis</strong>, and it can lead to low oxygen and pneumonia. Deep breathing opens the air sacs. Coughing and huffing move mucus up and out. An <strong>incentive spirometer</strong> is a hand-held device that shows the client how big a breath they took.</p>{{fig:is_use}}''',
"no order needed, but check the surgery",
'''<ul>
<li>Teaching deep breathing, coughing and incentive spirometry is <strong>not a controlled act</strong>. RNs and RPNs may do it. Physiotherapists and respiratory therapists often start it.</li>
<li><strong>Check the order or care plan before you ask for a hard cough.</strong> A strong cough raises pressure in the head, the eye and the abdomen. Some surgeons do not want it, for example after brain or eye surgery or some hernia repairs.</li>
</ul>''',
["Pillow or folded blanket, to support an incision", "Incentive spirometer with the client's name on it, if ordered or used on the unit", "Tissues, a waste bag and alcohol-based hand rub", "Gloves, and a mask and eye protection if the cough is wet", "Pulse oximeter"]) + '''
<h2 id="{ID}-evidence">What works, and what does not</h2>
<p>Incentive spirometers are on almost every surgical unit. The evidence for them is weak. A Cochrane review of 12 studies with 1,834 people found no sign that they prevent lung complications after upper abdominal surgery, and the quality of the studies was low (do Nascimento Junior et al., 2014). The American Association for Respiratory Care does not recommend the device alone as a routine. It recommends it <strong>together with</strong> deep breathing, coughing, early walking and good pain relief, and says that deep breathing alone may work just as well (Restrepo et al., 2011).</p>
<p>Teaching before surgery has better evidence. In a trial of 441 adults before major upper abdominal surgery, one 30-minute session with a physiotherapist cut lung complications by half (Boden et al., 2018). The session taught people why to walk early and how to do breathing exercises as soon as they woke up.</p>
<p>So: teach early, treat pain, get the client up, and have them breathe deeply every hour while awake, as Canadian hospitals teach (Centre hospitalier de l'Université de Montréal, 2025). Use the spirometer as a reminder, not as the treatment.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.3 Deep breathing, coughing and incentive spirometry (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1): hand hygiene, two identifiers, explain, consent and privacy.", "Sets up safe care.", "Section 1.1"),
 (False, "If you can, teach this <strong>before</strong> surgery.", "People learn better before they are in pain and sleepy.", "Boden et al. (2018)"),
 (False, "Check the order or care plan for limits on coughing. If it says nothing after brain, eye or hernia surgery, ask before you go on.", "A hard cough raises pressure in the head, the eye and the abdomen.", "Chen et al. (2020)"),
 (False, "Ask about pain, and give pain medication early enough to work before the exercises. Count the respirations before an opioid (Section 7.5).", "A client in pain takes small breaths. Opioids also slow breathing.", "Restrepo et al. (2011); Centre hospitalier de l'Université de Montréal (2025)"),
 (False, "Sit the client up, in a chair or on the edge of the bed if they can. Otherwise raise the head of the bed.", "The lungs have more room to open.", "MyHealth.Alberta.ca (2026)"),
 (False, "Ask for a slow, deep breath in through the nose. The belly and lower ribs should move out. Hold for about 3 seconds.", "A slow breath reaches the bottom of the lungs. The hold keeps the air sacs open.", "Centre hospitalier de l'Université de Montréal (2025)"),
 (False, "Ask for a slow breath out through pursed lips, without force. Do 10 breaths, every hour while awake.", "Small air sacs close again if the breaths are not repeated.", "MyHealth.Alberta.ca (2026)"),
 (False, "With a spirometer: hold it level and upright. Breathe out normally, seal the lips around the mouthpiece, and breathe <strong>in</strong> slowly (<a href=\"#fig-is_use\">{{ref:is_use}}</a>). Hold at the top for 2 to 5 seconds, then take the mouthpiece out and breathe out.", "Many people blow into it by mistake. The marker rises only on a breath in.", "Restrepo et al. (2011); MyHealth.Alberta.ca (2024b)"),
 (True, "If the client feels dizzy or light-headed, stop and let them rest.", "Too many deep breaths in a row lower carbon dioxide. The client could faint and fall.", "Restrepo et al. (2011); MyHealth.Alberta.ca (2024b, 2026)"),
 (False, "Support the incision: press a pillow firmly over it with both hands.", "It eases the pain, so the cough is stronger. It also protects the incision.", "MyHealth.Alberta.ca (2026); Centre hospitalier de l'Université de Montréal (2025)"),
 (False, "Ask for a deep breath, then two or three firm coughs in a row. Repeat until the chest feels clear, with rests.", "The first cough loosens mucus. The next ones move it up.", "Centre hospitalier de l'Université de Montréal (2025): two coughs; Ottawa Hospital Research Institute (n.d.): three"),
 (False, "If coughing hurts too much or tires the client, teach the <strong>huff</strong>: a medium breath in, then a long breath out with the mouth open, like fogging a mirror.", "The airways stay open, and there is less pressure on the incision.", "Standard nursing practice"),
 (False, "Look at any mucus, and at the breathing rate and SpO₂. Help the client to walk or to sit in a chair.", "Getting up does more for the lungs than any device.", "Restrepo et al. (2011)"),
 (False, "Do the after-care routine. Leave the spirometer, tissues and call bell within reach. Clean the mouthpiece as your agency directs. Document.", "The client can do the next set alone.", "Agency policy"),
]) + '''
{{tab:cough}}
{{fig:is_types}}
<p>There are two kinds: a volume type (<a href="#fig-is_types">{{ref:is_types}}</a>, 1) and a flow type (<a href="#fig-is_types">{{ref:is_types}}</a>, 2). With either one, praise the trend, not one number. Supporting an incision is also covered in Section 17.5.</p>
''' + box("life", "breathing exercises at every age", '''<ul>
<li><strong>Children:</strong> blow bubbles, a pinwheel or a paper tissue across the table. A long breath out is followed by a deep breath in. A teddy bear makes a good splint.</li>
<li><strong>Older adults:</strong> the cough is weaker, and chest walls are stiffer. Plan shorter sets, more often. Someone with dementia may copy you better than they follow words.</li>
<li><strong>COPD:</strong> long sets can tire a client. Use pursed-lip breathing and huffs, with rests.</li>
<li><strong>After a spinal cord injury or with a muscle disease:</strong> the client may need an assisted cough or a machine. This is taught by physiotherapy or respiratory therapy.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: new shortness of breath, a breathing rate that keeps rising, SpO₂ below the target, chest pain, fresh blood in the mucus, or an incision that opens or leaks after a cough. Report the same shift: a fever, thick yellow or green mucus, or a client who cannot do the exercises because of pain.</p>
''' + sbar("\"This is Priyanka, RPN on 4 East. I'm calling about Mr. Desmond Tull in bed 6. He can't take a deep breath because of pain, and his oxygen need is going up.\"",
"\"He had an open bowel resection yesterday. He has oral hydromorphone as needed. His last dose was 5 hours ago, so I gave him one just now.\"",
"\"He is alert. His pain is 8 out of 10 when he coughs. His respirations are 24 and shallow. His SpO₂ was 95% on room air this morning. It is 91% now. The breath sounds are quiet at both bases. I think he is getting atelectasis because his pain is not controlled.\"",
"\"I've started oxygen under the directive, with a target of 92 to 96%. I'd like you to come and assess him now. Can we review a regular dose for pain?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1015 Pain 3/10 at rest, 4/10 with cough, 40 min after oral analgesic. Sitting in chair. 10 slow deep breaths with 3-second hold, then 3 coughs with pillow over abdominal incision. Small amount of thin white mucus. Incentive spirometer 1,250 mL (1,000 mL at 0800). Resp 18, SpO₂ 95% on room air. Breath sounds quieter at both bases, improved after cough. No dizziness. Incision dry, edges together. Client says they will do a set every hour while awake; return demonstration correct. Walked 20 m with one-person assist. ——— P. Sandhar, RPN")

OXYGEN = skill_open('''<p>Oxygen therapy treats <strong>hypoxemia</strong>, which is too little oxygen in the blood. It does not treat breathlessness when the oxygen level is normal (College of Respiratory Therapists of Ontario [CRTO], 2022). The skill is to pick a device that can deliver enough, set the flow, and then adjust it until the oxygen saturation (SpO₂) is <strong>inside the target range</strong>: not below it and not above it. This adjusting is called <strong>titration</strong>.</p>''',
"an order or directive is always needed",
'''<ul>
<li>Giving oxygen is a controlled act: <strong>administering a substance by inhalation</strong>. RNs and RPNs may do it with an <strong>order or a directive</strong>. It is not on the list of acts that nurses may initiate, in any setting (CNO, {y:scope}; O. Reg. 275/94).</li>
<li>A complete order gives a <strong>target SpO₂ range</strong>, and the device or the flow you may go up to. With a range, the nurse may raise and lower the oxygen without a new call each time, if agency policy agrees.</li>
<li><strong>In an emergency, start oxygen at once</strong> under your agency's directive or emergency process, then call. No client should be left short of oxygen while someone looks for an order.</li>
<li><strong>Who may titrate?</strong> RNs, RPNs and RRTs. Students do so with their supervising nurse. Unregulated care providers do not decide on a flow. An RPN calls the RN or RRT when the need keeps rising.</li>
</ul>''',
["Order or directive, with a target SpO₂ range", "Oxygen flow meter (checked: oxygen, not medical air) or a cylinder with a regulator", "The device: nasal prongs, simple mask, Venturi mask or non-rebreather mask, in the client's size", "Pulse oximeter and stethoscope", "Humidifier only if your agency uses one at that flow", "Water-based lubricant for a dry nose, and soft padding for the ears", "“Oxygen in use” sign, if your agency or the home needs one"]) + '''
<h2 id="{ID}-target">What is the target?</h2>
<p>Guidelines do not agree on one number for most adults. Table 16.5 shows four of them. No Canadian Thoracic Society guideline on oxygen for acutely ill adults was found when this chapter was written.</p>
''' + table("Table 16.5 Target oxygen saturation for adults on oxygen", ["Client", "Target in the guideline", "Who says so"], [
 ("Most adults", "<strong>92 to 96%</strong>", "Alberta Health Services (2026); the general target in a Canadian commentary (Rocker, 2017)"),
 ("Most adults", "94 to 98%", "British Thoracic Society (BTS) (O'Driscoll et al., 2017); American Association for Respiratory Care (Piraino et al., 2022)"),
 ("Most acutely ill adults", "90 to 94%. <strong>No higher than 96%</strong>", "BMJ guideline panel (Siemieniuk et al., 2018)"),
 ("At risk of carbon dioxide retention", "<strong>88 to 92%</strong>", "All four guidelines"),
 ("Critical illness, such as shock, in a client who <strong>is breathing</strong>", "Start with a reservoir mask at 15 L/min, then titrate down", "BTS (O'Driscoll et al., 2017)"),
 ("Cardiac arrest, or a client who is <strong>not breathing, or only gasping</strong>", "Not a reservoir mask: it does not breathe for the client. Call a code. Give breaths with a <strong>bag-valve-mask and oxygen</strong>, with CPR if there is no pulse", "Sections 19.2 and 19.6"),
], "The target in your client's order comes first. These ranges are for adults.") + '''
<h3>Who is at risk of holding on to carbon dioxide?</h3>
<p>People with moderate or severe COPD, especially if they have had high carbon dioxide before. Others are people with severe obesity and slow, shallow breathing, muscle weakness, or major chest wall deformity. Only a small number of people with COPD are sensitive (CRTO, 2022). Do not guess from the diagnosis. Ask: is there a target in the order, an oxygen alert card, or a blood gas result?</p>
<p><strong>Why does it happen?</strong> You may hear that oxygen "takes away the hypoxic drive", so the client stops breathing. That is mostly a myth. In badly damaged parts of the lung, the body narrows the blood vessels, so that blood goes where the air is. Extra oxygen opens those vessels again. Blood then flows past air sacs that cannot clear its carbon dioxide. Oxygen also pushes carbon dioxide off hemoglobin (the Haldane effect). A client with severe COPD cannot breathe harder to clear it (Abdo &amp; Heunks, 2012). Some Canadian teaching material still explains it by the hypoxic drive alone (CRTO, 2022).</p>
<p><strong>It matters.</strong> In an ambulance trial of 405 people with a flare-up of COPD, 4% died when oxygen was titrated to 88 to 92%, and 9% died with high-flow oxygen for everyone (Austin et al., 2010). <strong>But never stop oxygen suddenly</strong> in a client with high carbon dioxide. The SpO₂ can crash below where it started. Step down, and call for help (O'Driscoll et al., 2017).</p>
<h2 id="{ID}-devices">Which device?</h2>
{{fig:devices}}
''' + table("Table 16.6 Oxygen devices for adults", ["Device", "Flow and oxygen delivered", "Remember"], [
 ("Nasal prongs (nasal cannula)", "1 to 6 L/min. The concentration changes with the client's breathing.", "First choice for most. The client can eat and talk. Works for mouth breathers too. Over 4 L/min dries the nose."),
 ("Simple mask", "5 to 10 L/min. The concentration changes with breathing.", "<strong>Never under 5 L/min</strong>: the client breathes their own carbon dioxide again."),
 ("Venturi mask", "A fixed 24 to 50%. Each adapter has its own flow, for example 24% at 2 L/min and 28% at 4 L/min.", "Best when the exact amount matters, as in COPD. <strong>Read the flow printed on the adapter.</strong> Keep the air windows open."),
 ("Non-rebreather (reservoir) mask", "High concentration. Usually 10 to 15 L/min, enough to keep the bag at least two-thirds full on a breath in.", "For serious low oxygen. A short-term device, and a reason to call for help now."),
 ("Tracheostomy mask (collar)", "Sits over the tube in the neck. The concentration is set on the nebulizer or heated humidifier. A Venturi adapter can be used for a short trip.", "Always with humidity (Section 16.6). Keep it over the tube, and keep water in the tubing away from the client."),
 ("Heated high-flow nasal oxygen", "10 to 60 L/min, 30 to 100%", "Needs special training, an RRT and close monitoring."),
], "Sources: Alberta Health Services (2026); CRTO (2022); O'Driscoll et al. (2017). Venturi flows and colours differ between makers.") + '''
<p>Nasal prongs and simple masks are <strong>low-flow</strong> devices. Room air mixes in with every breath. A client who breathes fast and hard pulls in more air and gets a lower concentration, so any chart of the <strong>FiO₂</strong> is only a rough guess: 24 to 44% with prongs, 35 to 50% with a simple mask, and 60 to 80% with a non-rebreather (Ernstmeyer &amp; Christman, 2023b). A Venturi mask mixes air and oxygen in a fixed ratio at a high total flow.</p>
{{fig:prongs}}
{{fig:venturi}}
{{fig:nrb}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.7 Starting and titrating oxygen (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "If the client is in distress, start oxygen and call for help first.", "Routine must not delay oxygen in an emergency.", "O'Driscoll et al. (2017)"),
 (False, "Assess first: breathing rate and effort, speech, skin and lip colour, alertness, breath sounds and SpO₂ (Sections 5.5, 5.9 and 6.3). Sit the client up.", "You need a starting point. Never act on the SpO₂ alone.", "CRTO (2022)"),
 (True, "Read the order or directive. Find the <strong>target range</strong>.", "Too little and too much oxygen both do harm.", "CNO ({y:scope}); O'Driscoll et al. (2017)"),
 (True, "Ask about COPD, home oxygen and past high carbon dioxide.", "The range is different for clients at risk of carbon dioxide retention.", "O'Driscoll et al. (2017)"),
 (True, "No target? Ask the prescriber.", "Without a target, you cannot tell too little from too much.", "O'Driscoll et al. (2017)"),
 (True, "Check that the flow meter and the outlet both say <strong>oxygen</strong> (<a href=\"#fig-flowmeter\">{{ref:flowmeter}}</a>, 1). Remove a medical air meter that is not in use.", "Clients have been harmed when tubing was connected to air instead of oxygen.", "O'Driscoll et al. (2017)"),
 (False, "Choose the device (Table 16.6 and <a href=\"#fig-devices\">{{ref:devices}}</a>), connect it, and set the flow with the <strong>middle of the ball</strong> on the line (<a href=\"#fig-flowmeter\">{{ref:flowmeter}}</a>, 2). Feel the flow. Trace the tubing from the outlet to the device.", "A kinked or loose tube delivers nothing.", "Standard nursing practice"),
 (False, "Fit the device. <strong>Prongs:</strong> check that the nostrils are not blocked. Curve down (<a href=\"#fig-prongs\">{{ref:prongs}}</a>), tubing over the ears, snug under the chin.", "Prongs work less well when mucus or another tube blocks the nose.", "Alberta Health Services (2026)"),
 (True, "<strong>Simple mask:</strong> never under 5 L/min.", "A low flow means the client breathes in their own carbon dioxide.", "Alberta Health Services (2026)"),
 (True, "<strong>Venturi:</strong> flow as printed (<a href=\"#fig-venturi\">{{ref:venturi}}</a>).", "The adapter needs at least the flow printed on it to give its concentration.", "Alberta Health Services (2026)"),
 (True, "<strong>Non-rebreather:</strong> fill the bag first (<a href=\"#fig-nrb\">{{ref:nrb}}</a>), then keep it at least two-thirds full on a breath in.", "A flat bag means the client breathes in their own carbon dioxide.", "Alberta Health Services (2026)"),
 (False, "Stay and watch the SpO₂ for <strong>at least 5 minutes</strong> after you start or change oxygen. Look at the client as well.", "It takes a few minutes for the saturation to settle.", "O'Driscoll et al. (2017)"),
 (True, "<strong>Below the range?</strong> Quickly check the device, the tubing and the position, and go up one step (see under this table) if it is still low. In distress, go up first and check second.", "The cause may be simple. If not, the client needs more oxygen.", "Alberta Health Services (2026); O'Driscoll et al. (2017)"),
 (True, "If the need keeps rising, call the RN, the RRT or the rapid response team.", "A rising oxygen need is a warning sign, even if the SpO₂ looks fine.", "Alberta Health Services (2026)"),
 (True, "<strong>Above the range, go down one step now</strong> (see under this table). If the client is stable, also go down one step after 4 to 8 hours at the top of the range. Watch for 5 minutes again.", "Extra oxygen adds risk and hides a client who is getting worse.", "O'Driscoll et al. (2017); Alberta Health Services (2026)"),
 (False, "<strong>Stopping:</strong> step down to 1 to 2 L/min first. Stop when the SpO₂ is in range on two checks in a row. Watch for 5 minutes on room air, and check again at 1 hour.", "Most people who will need oxygen again show it early.", "O'Driscoll et al. (2017)"),
 (False, "Protect the skin: look at the ears, cheeks and nose every shift. Pad the tubing. Use water-based products on dry lips and nose. Offer mouth care (Section 4.3).", "Tubing causes pressure injuries. Oxygen is dry.", "Agency policy; Bauters et al. (2016)"),
 (True, "Teach fire safety to the client and visitors: no smoking or vaping, no flames, no oily products.", "Things burn faster and hotter in oxygen.", "Ontario Office of the Fire Marshal (2026)"),
 (False, "Do the after-care routine. Document the device, the flow, the target, the SpO₂ and the response.", "An SpO₂ means nothing without the oxygen that it took.", "Standard nursing practice"),
]) + '''
<h3>How big is one step?</h3>
<p>This is an example, from the British flow chart for hospital wards (O'Driscoll et al., 2017). Your order or directive comes first, and it says how high you may go. Wait at least 5 minutes at each step. If the SpO₂ drops suddenly or the client is in distress, do not wait: go up, and call.</p>
<ul>
<li><strong>Most adults:</strong> nasal prongs at 1 L/min, then 2, then 4. Next, prongs or a simple mask at 5 to 6 L/min. Then a simple mask at 7 to 10 L/min. The last step is a non-rebreather mask at 15 L/min, <strong>with a call for urgent help</strong>.</li>
<li><strong>At risk of carbon dioxide retention:</strong> a Venturi mask at 24%, then 28%, then 35%, then 40%, each at the flow printed on its adapter. If you have only prongs, start at 1 L/min, then 2. If 28% or 2 L/min does not bring the SpO₂ up to 88%, call the prescriber or RRT now, because the client needs a blood gas. Keep titrating to 88 to 92% while you wait.</li>
<li><strong>Going down:</strong> take the same steps in the other direction. From a simple mask at 5 L/min, change to prongs. Never turn the mask lower.</li>
</ul>
{{fig:flowmeter}}
<h3>Is a humidifier needed?</h3>
<p>Not at low flow. The CRTO (2022) does not call for humidity below 4 L/min, and the BTS does not require it for low-flow oxygen or for short-term high flow (O'Driscoll et al., 2017). The American guideline says to consider it above 4 L/min (Piraino et al., 2022), and some Ontario hospitals add a bubble bottle at that point. Do not put one on a reservoir mask. A client with a tracheostomy is different: they <strong>always</strong> need humidity (Section 16.6).</p>
<h3>Moving a client on oxygen</h3>
<p>Check the gauge on the cylinder before you leave (<a href="#fig-cylinder">{{ref:cylinder}}</a>). Work out how long it will last, add time for delays, and change it when it is low. Alberta Health Services (2026) changes cylinders at 500 pounds per square inch (psi). A small (E) cylinder at 500 psi holds only about 140 litres:</p>
<ul>
<li>500 psi × 0.28 = 140 L (0.28 is the factor for an E cylinder; CRTO, 2022)</li>
<li>140 L ÷ 4 L/min = 35 minutes at 4 L/min</li>
</ul>
{{fig:cylinder}}
''' + box("rn", "the blood gas comes back", '''<p>You are the nurse in charge of a client who may hold on to carbon dioxide. An arterial blood gas tells you what the oximeter cannot: the <strong>pH</strong> and the <strong>carbon dioxide (PaCO₂)</strong>. Write on the request how much oxygen the client was on. Compare with earlier results. Then act on the pattern. Usual adult values are pH 7.35 to 7.45, PaCO₂ 35 to 45 mmHg, bicarbonate 22 to 26 mmol/L and PaO₂ 80 to 100 mmHg. The actions for high carbon dioxide are from the British Thoracic Society (O'Driscoll et al., 2017).</p>
<ul>
<li><strong>PaCO₂ over 45 mmHg and pH under 7.35:</strong> carbon dioxide is rising faster than the body can adjust. This is an emergency. Call the prescriber and the RRT now. Titrate to 88 to 92%, and do not stop the oxygen suddenly. If the pH stays low for more than 30 minutes after the first treatment, expect <strong>noninvasive ventilation</strong>: a tight mask joined to a machine that supports each breath. Ask early where the client should be looked after.</li>
<li><strong>PaCO₂ over 45 mmHg and pH 7.35 or higher:</strong> the client has probably lived with high carbon dioxide for a long time. A high bicarbonate supports this. Keep the target at 88 to 92%. Expect another gas in 30 to 60 minutes.</li>
<li><strong>Both normal:</strong> the prescriber may raise the target to 94 to 98%, unless the client has needed a ventilator for high carbon dioxide before or usually runs lower. This needs a new order. Carbon dioxide can still rise, so expect another gas in 30 to 60 minutes.</li>
<li><strong>pH under 7.35 with a normal or low PaCO₂:</strong> the cause is not the lungs. Think of diabetic ketoacidosis, kidney failure or sepsis, and call now.</li>
</ul>
<p>A normal SpO₂ does not rule out any of these. Between gases, watch the breathing rate, the level of alertness and the work of breathing, and say the trend out loud when you call: "At 1000 he was chatting. Now he wakes only to touch."</p>''') + '''
''' + box("safety", "fire, and the petroleum jelly question", '''<p>Oxygen does not burn. It makes everything else burn faster and hotter, and it soaks into clothes, hair and bedding. The Ontario Office of the Fire Marshal (2026) says: no smoking of any kind in a home with oxygen, including cannabis and e-cigarettes; no candles, matches or lighters; and at least 1.5 metres between oxygen and stoves or heaters. Do not use electric shavers or hair dryers near it. Health Canada (2014) has also warned about burns from e-cigarettes during oxygen therapy. If a client will not stop smoking, do not argue at the bedside. Report it as a danger to everyone in the building.</p>
<p>What about petroleum jelly on dry lips? A pharmacy review found <strong>no good evidence</strong> that a thin layer has caused fires, and still advised against it (Bauters et al., 2016). Ontario's fire marshal and Alberta Health Services (2026) say not to use it. A water-based product works, so use that.</p>''') + box("life", "oxygen at every age", '''<ul>
<li><strong>Newborns and children:</strong> targets and flows are different, and too much oxygen can damage a premature baby's eyes and lungs. Use pediatric orders only. Let a parent hold the child and the mask.</li>
<li><strong>Pregnancy:</strong> the BTS uses 94 to 98% for an acutely ill pregnant client. After 20 weeks, a client who is very unwell lies on the left side or tilted to the left, so that the uterus does not press on the large blood vessels (O'Driscoll et al., 2017).</li>
<li><strong>Older adults:</strong> confusion may be the first sign of low oxygen. Thin skin breaks down fast behind the ears. Long tubing is a fall hazard at home.</li>
<li><strong>Dark skin:</strong> look for blue or grey colour inside the lips and on the palms. Remember that the oximeter may read too high (Section 5.9).</li>
</ul>''') + '''
<h2 id="{ID}-cpap">When the client has sleep apnea and a CPAP machine</h2>
<p>In obstructive sleep apnea, the throat closes again and again during sleep. A CPAP machine (continuous positive airway pressure) blows air through a mask to hold it open. A BiPAP machine gives two pressures, one to breathe in and one to breathe out. In hospital, sedatives, opioids and lying flat all make the throat close more easily. Most serious events after surgery happen in the first 24 hours. A common pattern is a client who is awake and well, and who then gets worse after falling asleep (Chaudhry et al., 2024).</p>
<ul>
<li><strong>Ask on admission:</strong> "Do you have sleep apnea? Do you use a machine at night? Did you bring it?" If not, ask the family to bring it, with the mask. Tell the prescriber and the respiratory therapist. Many agencies must check the client's machine before it is plugged in.</li>
<li><strong>Put it on for every sleep, and that includes naps.</strong> A client who normally uses it should go on using it after surgery (Holt et al., 2019). Do not change the pressure. That needs an order.</li>
<li><strong>Oxygen does not replace it</strong> (Holt et al., 2019). Oxygen can keep the SpO₂ up while the breathing slows and carbon dioxide rises. If oxygen is ordered as well, ask the respiratory therapist to connect it.</li>
<li><strong>Raise the head of the bed, or turn the client to the side,</strong> unless an order says not to. Avoid flat on the back.</li>
<li><strong>Watch the client asleep.</strong> Count the breathing for a full minute, listen for snoring that stops and starts, and check sedation before every opioid dose (Section 7.5). Ask for continuous oximetry if it is not ordered.</li>
<li><strong>Protect yourself.</strong> Within 2 metres while the machine runs, wear a medical mask, eye protection, a gown and gloves (PIDAC, 2025a). Ask about your agency's rule for home machines.</li>
<li><strong>Fit and skin:</strong> the mask should seal without being tight. Look at the bridge of the nose for redness at each check. Remove it at once if the client vomits or cannot take it off alone. A client who cannot remove a full face mask needs close watching.</li>
</ul>
<p><strong>Call for help right away</strong> if the client is hard to wake, breathes slowly, or stops breathing for long pauses. Wake them, open the airway, and follow Section 19.6 if they had an opioid. If a client refuses the machine, find out why (a dry mouth, a leak, fear), try to fix it, and tell the prescriber.</p>
<h2 id="{ID}-report">What to report</h2>
<p><strong>Call the rapid response team</strong> (Section 19.1) or 911 in the community for: severe distress, blue or grey lips, new confusion or drowsiness, or an SpO₂ that stays below the target after you raise the oxygen. <strong>Call the RN, RRT or prescriber now</strong> for an oxygen need that keeps rising, any client who needs a non-rebreather mask, or a drop of 3% or more from a steady SpO₂. In a client at risk of carbon dioxide retention, headache, warm or flushed skin, drowsiness or a flapping hand tremor can mean that carbon dioxide is rising.</p>
''' + sbar("\"This is Tobias, RPN on 5 West. Mrs. Corazon Ilagan in bed 12 needs more and more oxygen, and I need you to see her now.\"",
"\"She is 74, day 2 with pneumonia. She has no COPD. Her order is oxygen to keep the SpO₂ at 92 to 96%.\"",
"\"At 0800 she was 94% on 2 litres by nasal prongs. At 1000 she needed 4 litres. Now she is 89% on 6 litres, breathing at 28, and she can only say a few words at a time. Her pulse is 112. I checked the tubing and sat her up.\"",
"\"I've called the rapid response team and the RRT. I am switching her to a non-rebreather mask under the directive. Please come to the bedside now.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0930 Resp 24, speaking in full sentences, mild use of neck muscles. SpO₂ 89% on room air, good signal, warm finger. Breath sounds: crackles right base. Head of bed at 45 degrees. Oxygen started by nasal prongs at 2 L/min per order; target 92–96%. 0935 SpO₂ 93%, resp 20, says breathing is easier. Skin behind ears intact, tubing padded. Client and daughter told: no smoking, no flames, no oily lip products; daughter repeated these back. 1035 SpO₂ 94% on 2 L/min. Dr. A. Whitford informed of new oxygen need. ——— T. Bergeron, RPN")

PEAK = skill_open('''<p><strong>Peak expiratory flow (PEF)</strong>, or peak flow, is the fastest speed at which a person can blow air out after a full breath in. It is measured in litres per minute with a small hand-held meter. Narrow airways lower it, often before the client feels worse. It is used mostly in asthma: to see a pattern over days, to follow an action plan, and to check whether a treatment worked.</p>
<p>The result depends on effort. A poor effort looks like bad asthma, so your coaching is part of the test.</p>{{fig:pfmeters}}''',
"no order needed for the measurement",
'''<ul>
<li>Measuring peak flow is <strong>not a controlled act</strong>. RNs and RPNs may do it and teach it.</li>
<li>Giving or changing an inhaler needs an order, or an action plan signed by the prescriber (Section 12.9).</li>
<li><strong>Do not test a client in severe distress.</strong> Someone who cannot finish a sentence needs treatment and help now, not a number.</li>
</ul>''',
["Peak flow meter in the right range (low range for small children; <a href=\"#fig-pfmeters\">{{ref:pfmeters}}</a>)", "Clean or single-use mouthpiece, one per client", "The client's own best result and action plan", "Chart or diary, and a pen"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 16.8 Measuring peak flow (★ critical step)", [
 (False, "Do the before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Ask when the client last used a reliever inhaler.", "The result after an inhaler is higher. The time must be on the record.", "MyHealth.Alberta.ca (2024a)"),
 (True, "Check that the client is not in severe distress.", "Severe asthma needs a reliever, oxygen and a transfer at once. A test delays them.", "Global Initiative for Asthma [GINA] (2026)"),
 (False, "Have the client stand, or sit up straight. Use the same position each time. Take out gum or food.", "Posture changes the result.", "MyHealth.Alberta.ca (2024a)"),
 (False, "Put on a clean mouthpiece. Slide the marker to the bottom of the scale. Hold the meter level, with the fingers away from the marker and the vents.", "A marker that starts high, or is blocked, gives a false result.", "MyHealth.Alberta.ca (2024a)"),
 (False, "Ask for the deepest breath possible. Then the lips seal around the mouthpiece, with the tongue out of the way.", "Leaks and a tongue in the way lower the result.", "MedlinePlus (2026)"),
 (False, "“Blow as hard and as fast as you can!” One short, sharp blast.", "Only the first burst counts. A long breath out adds nothing.", "MedlinePlus (2026)"),
 (False, "Write down the number. Do not count a blow with a cough or a leak. Repeat it.", "A bad blow can read too high or too low.", "MedlinePlus (2026)"),
 (False, "Slide the marker back and repeat, for <strong>three good blows</strong>. Record the <strong>highest</strong>, not the average.", "The highest is the true peak. The others show whether the effort was steady.", "GINA (2026); MyHealth.Alberta.ca (2024a)"),
 (True, "Compare it with the client's personal best and zones. Follow the action plan. In the red zone, give the reliever as ordered and get help.", "The number is only useful if someone acts on it.", "Asthma Canada (n.d.); GINA (2026)"),
 (False, "If the order asks for a second set after a reliever, wait the time it gives, and label the results “before” and “after”.", "It shows whether the medication worked.", "Agency policy"),
 (False, "Do the after-care routine. Throw away or clean the mouthpiece. Document.", "Mouthpieces carry germs between clients.", "Agency policy"),
]) + '''
<h2 id="{ID}-zones">Personal best and the zones</h2>
<p>A client's <strong>personal best</strong> is the highest peak flow they reach over two to three weeks when the asthma is under control (MedlinePlus, 2026). The action plan turns it into three zones, like a traffic light (<a href="#fig-zones">{{ref:zones}}</a>). Canadian plans from Asthma Canada (n.d.) and the Canadian Lung Association (n.d.) use <strong>80% and 60%</strong>. Other plans, and many textbooks, use 80% and <strong>50%</strong>. GINA (2026) counts a peak flow below 50% of best as a sign of a severe attack. Use the numbers written on the client's own plan. Normal values change with sex, height and age (<a href="#fig-pfchart">{{ref:pfchart}}</a>), so one number does not fit everyone.</p>
{{fig:zones}}
{{tab:zones}}
{{fig:pfchart}}
''' + box("teach", "teaching peak flow at home", '''<ul>
<li>Use the same meter, at the same times of day. Two meters can differ, so bring your own to appointments.</li>
<li>Write down the best of three, not the last one.</li>
<li>Symptoms count as much as the number. If you feel worse and the number is green, believe your body and follow the yellow steps.</li>
<li>Red zone, or too breathless to talk: use your reliever and call 911.</li>
</ul>''') + box("life", "peak flow at every age", '''<ul>
<li><strong>Under 5 years:</strong> most children cannot do it well (MedlinePlus, 2026). Use symptoms.</li>
<li><strong>School age:</strong> make it a game, such as blowing out birthday candles. Personal best rises as the child grows, so the zones must be worked out again.</li>
<li><strong>Older adults:</strong> loose dentures and weak lips cause leaks. Arthritis makes the marker hard to move.</li>
<li><strong>Who should not blow:</strong> ask first after recent eye, chest or abdominal surgery, or a recent pneumothorax.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report at once: a red-zone result, a result that does not rise after the reliever, or a client who is too breathless to talk. Wheezing that stops while the client gets worse is an emergency: almost no air is moving. Report the same day: a drop into the yellow zone, or readings that fall day by day.</p>
''' + sbar("\"This is Simone, RN in the urgent care clinic. Kofi Mensah-Dube, 19, has asthma and is in the red zone.\"",
"\"His personal best is 520. He has had a cold for three days and has used his reliever six times today.\"",
"\"His best of three is 270, which is 52% of his best. He had 4 puffs of salbutamol with a spacer. Twenty minutes later his best is 290. His respirations are 26, pulse 118, and SpO₂ 93%. He speaks in short phrases.\"",
"\"I'd like you to see him now. Should I repeat the salbutamol, and do you want an oral steroid?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0745 Peak flow before inhalers, standing: 310, 335, 330 L/min; best 335 (84% of personal best 400), green zone per action plan. No cough or wheeze. Good effort, lips sealed. Inhaler technique checked: shakes and seals well, reminded to breathe in slowly. Client plotted the result in diary. Says they will call if below 320. ——— S. Arsenault, RN")
