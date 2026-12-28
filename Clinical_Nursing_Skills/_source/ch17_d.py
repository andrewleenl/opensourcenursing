from common import ref, about, link


def doi(d):
    return link("https://doi.org/" + d)


def coch(y, issue, title, art):
    return f'{title} <em>Cochrane Database of Systematic Reviews, {y}</em>({issue}), Article {art}. ' + doi("10.1002/14651858." + art)


SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>The surgeon gets the consent. You check it.</strong> If the client is unsure or the words do not match, the client stays with you until the surgeon has settled it.</li>
<li><strong>Fasting:</strong> a meal, milk, formula or fortified breast milk 6 hours; breast milk with nothing added 4 hours; clear fluids 2 hours, or 1 hour for children. Follow the order for this client.</li>
<li><strong>Ask for the last dose of every medicine.</strong> Say it out loud to the anesthesia team: blood thinners, insulin, SGLT2 inhibitors and GLP-1 drugs.</li>
<li><strong>Never shave.</strong> Glasses, hearing aids and dentures stay until the last moment.</li>
<li><strong>After surgery:</strong> airway, breathing, circulation, sedation, then the dressing and <strong>under the client</strong>.</li>
<li><strong>Check sedation before every opioid.</strong> Too sleepy means no more opioid, and a call.</li>
<li><strong>A schedule is the least that you do.</strong> Compare each set of vital signs with the one before, and check more often when something drifts.</li>
<li><strong>Weak or numb legs or new back pain after a spinal or epidural</strong> is an emergency.</li>
<li><strong>Stockings and compression devices need an order</strong> and a circulation check. Never put a stocking on a leg with poor blood flow. Never squeeze a leg that may have a clot.</li>
<li><strong>Stockings:</strong> measure both legs, heel in the pocket, no rolling or folding, off every day to look at the skin.</li>
<li><strong>Compression device:</strong> two fingers fit, alarms on, off to walk, and straight back on. Aim for 18 hours or more a day.</li>
<li><strong>First time up:</strong> assess in bed, splint, roll, sit, wait, stand, wait. If the client is dizzy, lie them back down.</li>
<li><strong>Incision:</strong> look for any change in colour and feel for heat and firmness, on every skin colour. Infection often shows after the client goes home.</li>
<li><strong>Ask, and do not assume:</strong> sacred items stay close if it is safe, plans for removed tissue are made before surgery, and consent has a trained interpreter.</li>
<li><strong>If an incision opens:</strong> stay, call, head low, knees bent, cover with sterile gauze wet with sterile saline, nothing by mouth.</li>
</ol>
'''

CASE = '''<p class="case-intro">Lourdes Tagaban is 67. She is booked for an open operation to remove her uterus and a large growth on her left ovary. She has type 2 diabetes. She takes empagliflozin every day, and semaglutide by injection once a week. She has brown skin, wears hearing aids, and lives with her sister Corazon. Stefan Radu, RPN, works with Danielle Whitehorse, a student nurse.</p>

<h3 class="stage">Stage 1 · 0640, day of surgery</h3>
<p>Danielle goes through the checklist. Ms. Tagaban ate supper at 1800, and drank water at 0430. Her surgery is at 0800. Her glucose is 7.9 mmol/L. Her last semaglutide injection was 3 days ago, and she took empagliflozin yesterday morning. She says, "My stomach feels full, and I was a bit sick last night."</p>
<div class="qslot" data-qids="q1"></div>

<h3 class="stage">Stage 2 · 0705</h3>
<p>The anesthesiologist has come, scanned her stomach with ultrasound, changed the plan for her airway, and ordered extra glucose and ketone checks. Danielle now asks, "What are you having done today?" Ms. Tagaban says, "They are taking out my womb and the left ovary. I am keeping the right one." The signed form says, "Removal of uterus and both ovaries".</p>
<div class="qslot" data-qids="q2"></div>

<h3 class="stage">Stage 3 · 1430</h3>
<p>The surgeon talked with her. She chose to keep the right ovary, and the form was corrected. The operation went well. She came to the unit at 1215 with a pulse of 80 and a blood pressure of 132/78. Now she is restless, and says that she is thirsty. Pulse 112, breathing rate 22, blood pressure 112/74, oxygen saturation 95% on 2 L/min. Her dressing is dry.</p>
<div class="qslot" data-qids="q3"></div>

<h3 class="stage">Stage 4 · Next day, 0915</h3>
<p>Danielle's gloved hand found blood under Ms. Tagaban's back. It came from a small vessel at the end of the incision. The surgeon closed it at the bedside, and she stayed stable all night. Her hemoglobin this morning is 98 g/L. Now she sits on the edge of the bed for the first time, with a pillow on her incision. After one minute, she says, "The room is going grey." Her lips look grey, and she is sweating.</p>
<div class="qslot" data-qids="q4"></div>

<h3 class="stage">Stage 5 · Day 8, at home</h3>
<p>She went home on day 4. Amandeep Sohal, a home care nurse, is visiting. Ms. Tagaban coughs hard, holds her belly and says, "Something gave way." Her dress is wet with pink fluid. The incision has opened for 6 cm, and a loop of bowel shows. Corazon is already speaking to 911.</p>
<div class="qslot" data-qids="q5"></div>
<p><strong>What happened next.</strong> Amandeep stayed with her, and kept the gauze wet. The ambulance came in 9 minutes. The surgeon washed the wound and closed it again that afternoon. A weak closure and a hard cough from a cold had both played a part. This time, she went home with a pillow that she uses, a sister who knows what to look for, and a phone number on the fridge.</p>
'''

Q = [
 dict(id="q1", skill=["17.1"], n=1, tag="Core", level="Applying", multi=False,
  stem="What should Danielle and Stefan do first?",
  opts=["Write down the times, and carry on with the rest of the checklist",
        "Tell the anesthesia team about both drugs and her stomach symptoms now",
        "Tell her that the operation is postponed, and call her sister to take her home",
        "Give her an antacid from the unit's stock, and check on her again in 30 minutes"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Semaglutide slows the stomach, so food can still be there after a normal fast, and her nausea and fullness make that more likely (Health Canada, n.d.). Health Canada (2024) also advises stopping SGLT2 inhibitors at least 3 days before surgery, and she took hers yesterday. The anesthesia team needs both facts before she leaves the unit. <strong>A:</strong> her fasting times are right, but the usual times do not make her safe. <strong>C:</strong> only the surgeon and the anesthesiologist can postpone the operation. <strong>D:</strong> a drug needs an order, and the wait hides the problem."),
 dict(id="q2", skill=["17.1"], n=2, tag="Core", level="Applying", multi=False,
  stem="What should Danielle do about the consent form?",
  opts=["Explain why surgeons often remove both ovaries, and ask her to think about it again",
        "Cross out \"both ovaries\" on the form, write \"left ovary\", and add her own initials",
        "Send her to the operating room, where the team will sort it out at the time out",
        "Keep her on the unit, and call the surgeon to speak with her"],
  ans=["d"],
  rat="<strong>D is correct.</strong> The person who proposes the treatment must give the information and get the consent. Here, the client and the form do not agree, so there is no valid consent for both ovaries (<em>Health Care Consent Act, 1996</em>; CNO, {y:consent}). <strong>A:</strong> explaining the operation and the choice is the surgeon's task, and this answer also pushes her. <strong>B:</strong> a nurse does not change what a client has signed. <strong>C:</strong> she may be sedated by then, and can no longer explain what she agreed to."),
 dict(id="q3", skill=["17.2"], n=3, tag="Core", level="Analyzing", multi=True,
  stem="Which actions are right at this point? Select all that apply.",
  opts=["Give the ordered opioid for her restlessness before anything else",
        "Slide a gloved hand under her back, and look at the sheet",
        "Call for help, and report the trend since 1215",
        "Offer her a large glass of water for her thirst",
        "Check her abdomen, her urine and any drains",
        "Keep the IV open, and repeat her vital signs every few minutes"],
  ans=["b", "c", "e", "f"],
  rat="<strong>B, C, E and F are correct.</strong> Her pulse has gone from 80 to 112, with fast breathing, restlessness and thirst. Together, these point to bleeding. Blood runs down and collects under the client (Bowen et al., 2024a), and a dry dressing does not rule it out. Report the trend early, because the blood pressure may fall late. She is now unstable, so Stefan, an RPN, also calls the RN, who works with him or takes over (CNO, {y:rpn}, {y:scope}). <strong>A:</strong> restlessness can be a sign of low blood flow or low oxygen, and an opioid would hide it and could slow her breathing. <strong>D:</strong> she may need to go back to the operating room, so give nothing by mouth until the surgeon decides."),
 dict(id="q4", skill=["17.5"], n=4, tag="Core", level="Applying", multi=False,
  stem="What should Danielle do first?",
  opts=["Help her to lie back down, and call Stefan",
        "Ask her to take slow breaths and stay sitting until it passes",
        "Help her to stand, and hold her up until it passes",
        "Leave to get the blood pressure machine"],
  ans=["a"],
  rat="<strong>A is correct.</strong> She is about to faint. Lying down brings blood back to the brain, and prevents a fall. Then check her blood pressure, pulse, incision and the sheet under her, because she bled yesterday, and report it. <strong>B:</strong> if she stays upright, she can faint and fall forward. <strong>C:</strong> standing lowers the blood pressure more. The Canadian pathway says not to start mobilizing with low blood pressure (Healthcare Excellence Canada, 2023). <strong>D:</strong> never leave a client who is faint on the edge of the bed."),
 dict(id="q5", skill=["17.6"], n=5, tag="Core", level="Applying", multi=False,
  stem="What should Amandeep do while they wait for the ambulance?",
  opts=["Put on sterile gloves, ease the bowel back in gently, and hold the edges together",
        "Sit her upright in a chair, with a dry towel pressed firmly on the wound",
        "Lay her down with her knees bent, and cover the bowel with sterile wet gauze",
        "Give her a glass of water and her usual pain tablet, and keep her talking"],
  ans=["c"],
  rat="<strong>C is correct.</strong> A low position with bent knees takes the pull off the abdomen, and sterile gauze wet with sterile saline keeps the bowel from drying (Downey, 2020; Riesberg et al., 2021). Keep it wet, stay with her, and watch for shock. <strong>A:</strong> pushing the bowel in can tear or twist it. <strong>B:</strong> sitting raises the pressure in the abdomen, and a dry towel sticks to the bowel. <strong>D:</strong> she will need surgery, so nothing goes in by mouth."),
 dict(id="q6", skill=["17.3"], n=6, tag="Core", level="Analyzing", multi=True,
  stem="Anti-embolism stockings are ordered for five clients. For which clients should the nurse call the prescriber before applying them? Select all that apply.",
  opts=["A client whose calves measure 36 cm and 38 cm",
        "A client with diabetes who cannot feel a light touch on the toes",
        "A client who will have a knee replacement tomorrow and walks well",
        "A client who was admitted yesterday with a new stroke",
        "A client who finds the stockings from an earlier operation hard to put on"],
  ans=["b", "d"],
  rat="<strong>B and D are correct.</strong> Loss of feeling is a reason not to use stockings, because the client will not notice that one is too tight (NICE, 2018). After a stroke, thigh-length stockings did not prevent clots, and they damaged skin (CLOTS Trials Collaboration, 2009). Canadian guidelines do not recommend them (Heart and Stroke Foundation of Canada, 2022). <strong>A:</strong> legs often differ. Give each leg its own size. <strong>E:</strong> help and a size check come first, and not a call. <strong>C:</strong> nothing here makes stockings unsafe. You may still ask if they are needed, because they add little for clients who get a blood thinner (Shalhoub et al., 2020)."),
 dict(id="q7", skill=["17.4"], n=7, tag="Core", level="Applying", multi=False,
  stem="A client with sequential compression sleeves on both legs rings the bell at 0200 and says that they need the toilet right now. What should the nurse do?",
  opts=["Unplug the pump, and let the client walk with the sleeves on",
        "Help the client to walk with the pump running, and carry the tubing",
        "Take the sleeves off, and leave them off until morning",
        "Take the sleeves off, walk with the client, and then put them back on"],
  ans=["d"],
  rat="<strong>D is correct.</strong> Sleeves come off for walking, because the tubing and the sleeves can trip the client. Then they go straight back on (Moore et al., 2013). Aim for at least 18 hours a day (Gould et al., 2012). <strong>A</strong> and <strong>B:</strong> both leave the client walking with something to trip on. In one review, 69% of falls that had to do with these devices happened on the way to the toilet (Boelig et al., 2011). <strong>C:</strong> the protection ends soon after the pump stops."),
 dict(id="q8", skill=["17.2"], n=8, tag="Core", level="Applying", multi=False,
  stem="Two hours after surgery, a client says that the pain is 8 out of 10, and falls asleep in the middle of the sentence. The breathing rate is 9, with snoring. An opioid dose is due. What should the nurse do first?",
  opts=["Hold the opioid, wake the client, and call for help",
        "Give half of the dose, and come back to check in 30 minutes",
        "Give the full dose, and check the pain score again in an hour",
        "Let the client sleep, and write that the pain is now under control"],
  ans=["a"],
  rat="<strong>A is correct.</strong> A client who cannot stay awake while talking is oversedated. In one hospital, 94% of oversedated clients had a charted fall in consciousness before the event (Vila et al., 2005). Keep waking the client, support the airway and breathing, and have naloxone ready (Section 7.5). <strong>B</strong> and <strong>C:</strong> any more opioid can stop the breathing, and a pain score alone does not make a dose safe. <strong>D:</strong> snoring with slow breaths is a partly blocked airway, and not rest."),
 dict(id="q9", skill=["17.2"], n=9, tag="RN", level="Analyzing", multi=False,
  stem="A client has an epidural for pain after lung surgery. At 0800, both legs moved well. At 1200, the client cannot lift the right leg, and has new pain in the middle of the back. The epidural rate has not changed. Blood pressure is 124/72. What is the most important action?",
  opts=["Turn the client on the left side, and check the legs again at 1600",
        "Give the ordered acetaminophen, and write down the new back pain",
        "Call anesthesia now as an emergency, and stay with the client",
        "Ask physiotherapy to see the client today"],
  ans=["c"],
  rat="<strong>C is correct.</strong> New weakness with new back pain can mean blood or infection pressing on the spinal cord. The Canadian guidelines say that any change in neurologic status or new back pain must be investigated immediately (Dobson et al., 2026), because delay can mean lasting paralysis (Yentis et al., 2020). <strong>A:</strong> four hours is far too long to wait. <strong>B:</strong> treating the pain hides the sign and loses time. <strong>D:</strong> this is not a problem of muscle strength. Agency policy says whether the nurse also stops the epidural pump while waiting."),
 dict(id="q10", skill=["17.6"], n=10, tag="Core", level="Analyzing", multi=False,
  stem="A client with dark brown skin is 6 days past abdominal surgery. The edges meet, and the staples are in place. The line is thin, dry and slightly darker than the skin on both sides. A firm ridge can be felt under the whole line. The skin beside it is soft, and no warmer than elsewhere. Pain is 2 out of 10, and it was 4 yesterday. Temperature is 36.8 °C. What should the nurse do?",
  opts=["Report the firm ridge to the surgeon now as a likely infection",
        "Chart the findings as expected, and look again at the next check",
        "Mark the edge of the darker line, and check it every hour for spread",
        "Put a warm compress on the ridge, and feel it again in the afternoon"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Every finding is expected on day 6. The firm ridge is a healing ridge of new collagen, felt from about day 5 to 9, and pain that goes down each day is a good sign (Tecson et al., 2025). On dark skin, a thin, darker line is expected too. <strong>A:</strong> infection would give heat, firmness that spreads beside the line, or growing pain. These are signs that you can find on any skin colour (Dhoonmoon et al., 2023). <strong>C:</strong> a line that is thin and close to the edge is not spreading. Hourly checks are for a new bruise or swelling. <strong>D:</strong> the ridge is healing tissue, and it needs no treatment. <strong>Do not wait</strong> if the skin gets hot or firm, or the pain grows. Lack of redness does not rule infection out: in a large database, surface infections were recorded less often in Black clients, probably because the early signs were missed (Yi et al., 2026)."),
 dict(id="n1", n=11, tag="Core", level="Applying", type="calc", skill=["17.2"],
  stem="A client who weighs 78 kg has a urinary catheter after surgery. The order says to report urine output below 0.5 mL/kg/h. What is the lowest hourly amount, in mL, that you do not have to report?",
  ans=["39"], unit="mL", tol=0,
  rat="<strong>39 mL.</strong> 0.5 mL × 78 kg = 39 mL in 1 hour. Less than that needs a call (London Health Sciences Centre, 2023). Look at the trend too. A client who makes 40 mL an hour after making 90 is going the wrong way, and low urine can be an early sign of bleeding or too little fluid."),
 dict(id="n2", n=12, tag="Core", level="Applying", type="order", skill=["17.5"],
  stem="A client with an abdominal incision is getting up for the first time after surgery. Put the steps in order, from first to last.",
  opts=["Stand, with one person on each side",
        "Check alertness, blood pressure and the strength of both legs in bed",
        "Sit on the edge of the bed for a few minutes, with feet on the floor",
        "Check the pulse, the breathing and the dressing in the chair",
        "Roll to the side in one piece, with a pillow held on the incision"],
  ans=["b", "e", "c", "a", "d"],
  rat="<strong>B, E, C, A, D.</strong> Assess first, because a client who is very sleepy, has low blood pressure or has a weak leg after a nerve block should not start (Healthcare Excellence Canada, 2023). Rolling with the pillow spares the incision. Sitting gives the blood pressure time to settle, and a fall in pressure shows within 3 minutes of standing (Freeman et al., 2011). Look again in the chair, because movement can start a bleed or open a wound."),
 dict(id="n3", n=13, tag="Core", level="Analyzing", type="matrix", skill=["17.6"],
  stem="It is day 4 after abdominal surgery. The incision is closed with staples. Is each finding expected on this day, or does it need a report?",
  rows=["Mild swelling close to the line", "A sudden gush of thin pink fluid", "Edges that meet along the whole line",
        "Skin beside the line that is hotter and firmer than yesterday", "Pain that went from 3 to 6 since yesterday"],
  cols=["Expected", "Report"], ans=[0, 1, 0, 1, 1],
  rat="<strong>Expected: 1 and 3.</strong> Mild swelling is normal in days 1 to 5, and the surface should be sealed by about day 4 (Tecson et al., 2025). <strong>Report: 2, 4 and 5.</strong> Report the gush right away. It can mean that the deep layers have opened under closed skin (Davis, 2022; Downey, 2020). Heat, firmness and pain that grow point to infection on any skin colour (Dhoonmoon et al., 2023; Ontario Health, 2023). Report them the same shift, or right away with a fever, a fast pulse or confusion."),
 dict(id="n4", n=14, tag="RN", level="Analyzing", type="bowtie", skill=["17.2", "17.1"],
  data='''<p><strong>Day 1 after bowel surgery, 1000.</strong> The client is 61 and has type 2 diabetes. The last empagliflozin tablet was the day before surgery. The client has had only sips of water since then.</p>
<table><caption>Findings since last evening</caption><thead><tr><th scope="col">Finding</th><th scope="col">2000</th><th scope="col">1000</th></tr></thead><tbody>
<tr><th scope="row">Breathing rate</th><td>16</td><td>28, deep</td></tr>
<tr><th scope="row">Pulse</th><td>84</td><td>108</td></tr>
<tr><th scope="row">Blood pressure</th><td>126/74</td><td>118/70</td></tr>
<tr><th scope="row">Oxygen saturation, room air</th><td>96%</td><td>97%</td></tr>
<tr><th scope="row">Glucose</th><td>8.1 mmol/L</td><td>9.4 mmol/L</td></tr>
<tr><th scope="row">How the client feels</th><td>Pain 3 of 10</td><td>Nausea, belly pain, very tired</td></tr>
</tbody></table>''',
  stem="Complete the bow-tie. Choose 2 actions to take, 1 condition that is most likely, and 2 things to monitor.",
  groups=[dict(label="Actions to take", opts=["Give the missed empagliflozin dose", "Call the surgical team now", "Ask for blood ketones and a blood gas", "Give an opioid, and look again in 4 hours"], ans=["b", "c"]),
          dict(label="Most likely condition", opts=["Opioid overdose", "Normal pain after bowel surgery", "Ketoacidosis with a near-normal glucose", "Low blood glucose"], ans=["c"]),
          dict(label="What to monitor", opts=["Breathing rate and alertness", "Colour of the toes", "Length of the incision", "Blood ketones and acid level over time"], ans=["a", "d"])],
  rat="<strong>Actions B and C, condition C, monitor A and D.</strong> The client took an SGLT2 inhibitor close to surgery, and then fasted. Deep, fast breathing with good oxygen, nausea, belly pain and tiredness fit ketoacidosis (Health Canada, 2024). The glucose can be normal, so a glucose of 9.4 does not rule it out. Blood ketones and the acid level give the answer, and a negative urine strip does not exclude it (Park &amp; Hong, 2026). <strong>Not the others:</strong> an opioid overdose slows the breathing. Low glucose does not fit a result of 9.4. Another dose of empagliflozin could make it worse, and an opioid could hide it. The team must also look for bleeding and a leak from the bowel, which can look the same at first."),
 dict(id="n5", n=15, tag="Core", level="Applying", multi=False, skill=["17.1"],
  stem="A First Nations client wears a small medicine pouch on a cord around the neck. The operation is on the left knee. The checklist says that all jewellery must come off. What should the nurse do?",
  opts=["Take the pouch off gently, and lock it away with the client's ring and watch",
        "Ask the client about the pouch, and plan with the team how to keep it safe",
        "Tell the client that the rules about metal and infection leave no choice",
        "Send the client with the pouch on, and let the operating room deal with it"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Staff should not touch a sacred item without permission (Winnipeg Regional Health Authority, 2023). Where it can be done safely, it is taped in place or kept close, and the client or the family takes it off if it must come off (Vancouver Coastal Health, 2017). Call before the client leaves, so that the plan is ready. <strong>A:</strong> nobody asked, and a sacred item is not a valuable to lock up. <strong>C:</strong> the pouch is far from the knee, and there is often a safe way. <strong>D:</strong> a surprise at the door of the operating room can end with the pouch being pulled off in a hurry."),
 dict(id="w1", tag="Core", level="Analyzing", multi=False, skill=["17.2"],
  stem="On the morning after a knee replacement, a client's temperature is 38.1 °C. At bedtime it was 37.2 °C. The pulse, breathing rate and blood pressure are as usual. The client is alert and feels well. What should the nurse do first?",
  opts=["Call the rapid response team about a likely infection",
        "Give the ordered acetaminophen, and recheck at noon",
        "Call the surgeon for blood cultures and an antibiotic",
        "Check the incision, lungs, urine and IV site, and then report it"],
  ans=["d"],
  rat="<strong>D is correct.</strong> A mild fever is common in the first 48 hours, and infection is less likely then than later (Pile, 2006). It still needs a report, and the report is more useful when every likely site has been checked. <strong>A</strong> is incorrect: a team call is right for a client who looks ill, with shaking chills, a fast pulse, low blood pressure or confusion. This client does not. <strong>B</strong> is incorrect: acetaminophen alone lowers the number and leaves the cause unknown. <strong>C</strong> is incorrect: the surgeon decides on tests and drugs, and needs the findings to do it."),
]

PRACTICE_QIDS = ["q6", "n5", "q7", "n2", "q8", "n1", "q9", "n4", "q10", "n3", "w1"]

TERMS = [
 ("Ankle-brachial index", "The blood pressure at the ankle divided by the blood pressure in the arm. A low result means poor arterial blood flow to the leg."),
 ("Anti-embolism stocking", "An elastic stocking that squeezes the leg gently, to lower the risk of clots in clients who walk little."),
 ("Atelectasis", "Closed air sacs in part of a lung. It is common after surgery."),
 ("Briefing", "The first stop of the surgical safety checklist, before anesthesia starts."),
 ("Clear fluids", "Drinks that you can see through, such as water, juice without pulp, and black tea or coffee."),
 ("Debriefing", "The last stop of the surgical safety checklist, before the client leaves the operating room."),
 ("Deep vein thrombosis (DVT)", "A blood clot in a deep vein, usually in the leg or pelvis."),
 ("Dehiscence", "The edges or layers of a closed wound come apart."),
 ("Enhanced recovery", "A plan that joins many small steps before, during and after surgery, so that clients recover faster."),
 ("Epidural hematoma", "Blood that collects around the spinal cord. After an epidural or spinal, it can cause paralysis."),
 ("Evisceration", "Bowel or other tissue comes out through an open wound."),
 ("Healing by primary intention", "Healing of a wound whose edges are held together, in a thin line."),
 ("Healing ridge", "A firm line of new collagen under a closed incision, felt from about day 5 to 9."),
 ("Hematoma", "A collection of blood in the tissue. It may be firm, swollen and bruised."),
 ("Ileus", "The bowel stops moving for a time. It is common after abdominal surgery."),
 ("Malignant hyperthermia", "A rare, inherited, life-threatening reaction to some anesthetic drugs, with stiff muscles and a very fast metabolism."),
 ("Neuraxial block", "A spinal or an epidural. Medication near the spinal cord numbs the lower body."),
 ("Perioperative", "The whole time around an operation: before, during and after."),
 ("Post-anesthesia care unit (PACU)", "The recovery room, where clients are watched closely until the anesthetic wears off."),
 ("Pulmonary embolism (PE)", "A clot that has travelled to the arteries of the lung."),
 ("Sequential compression device (SCD)", "A pump with sleeves that squeeze the legs in order, from the ankle up, to move blood toward the heart."),
 ("Serosanguineous", "Thin and pink: a mix of clear fluid and a little blood."),
 ("Site marking", "The surgeon marks the place of the operation on the skin while the client is awake."),
 ("Splinting", "Holding a pillow or the hands firmly over an incision while moving or coughing."),
 ("Surgical site infection", "An infection of the incision, or of the deeper tissue or space that was operated on, within 30 days, or later if there is an implant."),
 ("Time out", "The second stop of the surgical safety checklist. Everyone stops before the incision, to agree on the client, the operation and the site."),
 ("Venous thromboembolism (VTE)", "Deep vein thrombosis and pulmonary embolism together."),
]

HEC = "Healthcare Excellence Canada"
WCED = 'In J. L. Kuhnke, C. A. Burrows, R. M. Evans, H. L. Orsted, &amp; S. Rosenthal (Eds.), <em>Best practice recommendations for skin health and wound management 2025</em>. Wounds Canada. '
TCG = "https://thrombosiscanada.ca/hcp/practice/clinical_guides?language=en-ca&amp;guideID="

REFS = [
 ref("rn"), ref("scope"), ref("rpn"), ref("consent"), ref("hcca"),
 'Accreditation Canada. (2020). <em>Required organizational practices: 2021 handbook</em>. Vitalité Health Network. ' + link("https://vitalitenb.ca/images/files/documents/medecins/2021_rop_handbook.pdf"),
 'Aggarwal, A. N., Agarwal, R., Dhooria, S., Prasad, K. T., Sehgal, I. S., &amp; Muthu, V. (2023). Impact of fingernail polish on pulse oximetry measurements: A systematic review. <em>Respiratory Care, 68</em>(9), 1271–1280. ' + doi("10.4187/respcare.10399"),
 'Alberta Health Services. (2009). <em>Safe surgery checklist</em> (Version 8). ' + link("https://www.albertahealthservices.ca/assets/about/scn/ahs-scn-surg-ssc-checklist.pdf"),
 'Alberta Health Services. (2022). <em>Surgical site verification and marking procedure</em>. ' + link("https://www.albertahealthservices.ca/assets/about/scn/ahs-scn-surg-surgical-site-veri-and-mark-procedure.pdf"),
 'Aldecoa, C., Bettelli, G., Bilotta, F., Sanders, R. D., Aceto, P., Audisio, R., Cherubini, A., Cunningham, C., Dabrowski, W., Forookhi, A., Gitti, N., Immonen, K., Kehlet, H., Koch, S., Kotfis, K., Latronico, N., MacLullich, A. M. J., Mevorach, L., Mueller, A., . . . Spies, C. D. (2024). Update of the European Society of Anaesthesiology and Intensive Care Medicine evidence-based and consensus-based guideline on postoperative delirium in adult patients. <em>European Journal of Anaesthesiology, 41</em>(2), 81–108. ' + doi("10.1097/EJA.0000000000001876"),
 'American Society of Anesthesiologists. (2021). <em>Guidelines for neuraxial analgesia or anesthesia in obstetrics</em>. ' + link("https://www.asahq.org/~/media/sites/asahq/files/public/resources/standards-guidelines/guidelines-for-neuraxial-anesthesia-in-obstetrics.pdf"),
 'Anderson, D. R., Morgano, G. P., Bennett, C., Dentali, F., Francis, C. W., Garcia, D. A., Kahn, S. R., Rahman, M., Rajasekhar, A., Rogers, F. B., Smythe, M. A., Tikkinen, K. A. O., Yates, A. J., Baldeh, T., Balduzzi, S., Brożek, J. L., Ikobaltzeta, I. E., Johal, H., Neumann, I., . . . Dahm, P. (2019). American Society of Hematology 2019 guidelines for management of venous thromboembolism: Prevention of venous thromboembolism in surgical hospitalized patients. <em>Blood Advances, 3</em>(23), 3898–3944. ' + doi("10.1182/bloodadvances.2019000975"),
 'Arevalo-Rodriguez, I., Ciapponi, A., Roqué i Figuls, M., Muñoz, L., &amp; Bonfill Cosp, X. (2016). Posture and fluids for preventing post-dural puncture headache. <em>Cochrane Database of Systematic Reviews, 2016</em>(3), Article CD009199. ' + link("https://doi.org/10.1002/14651858.CD009199.pub3"),
 'Boden, I., Reeve, J., Jernås, A., Denehy, L., &amp; Fagevik Olsén, M. (2024). Preoperative physiotherapy prevents postoperative pulmonary complications after major abdominal surgery: A meta-analysis of individual patient data. <em>Journal of Physiotherapy, 70</em>(3), 216–223. ' + doi("10.1016/j.jphys.2024.02.012"),
 'Boelig, M. M., Streiff, M. B., Hobson, D. B., Kraus, P. S., Pronovost, P. J., &amp; Haut, E. R. (2011). Are sequential compression devices commonly associated with in-hospital falls? A myth-busters review using the patient safety net database. <em>Journal of Patient Safety, 7</em>(2), 77–79. ' + doi("10.1097/PTS.0b013e3182110706"),
 'Bowen, C., Draper, L., &amp; Moore, H. (2024a). Postoperative phase. In <em>Fundamentals of nursing</em>. OpenStax. ' + link("https://openstax.org/books/fundamentals-nursing/pages/31-4-postoperative-phase"),
 'Bowen, C., Draper, L., &amp; Moore, H. (2024b). Preoperative phase. In <em>Fundamentals of nursing</em>. OpenStax. ' + link("https://openstax.org/books/fundamentals-nursing/pages/31-2-preoperative-phase"),
 'Busse, J. W., Ranker, A., Gogol, M., Macke, C., Liodakis, E., Strack, D., Hinken, L., &amp; Jung, C. (2025). Reduced perioperative sensory impairment could lower postoperative delirium incidence: A before-and-after study in older patients with hip fracture. <em>BMC Geriatrics, 25</em>(1), Article 673. ' + doi("10.1186/s12877-025-06318-5"),
 'Canadian Cancer Society. (2024). <em>Thoracentesis</em>. ' + link("https://cancer.ca/en/treatments/tests-and-procedures/thoracentesis"),
 'Canadian Cancer Society. (2026a). <em>Lumbar puncture</em>. ' + link("https://cancer.ca/en/treatments/tests-and-procedures/lumbar-puncture"),
 'Canadian Cancer Society. (2026b). <em>Paracentesis</em>. ' + link("https://cancer.ca/en/treatments/tests-and-procedures/paracentesis"),
 'Canadian Patient Safety Institute. (2009). <em>Surgical safety checklist: Canada</em> (Version 1). ' + link("https://www.nygh.on.ca/wp-content/uploads/2024/01/ps-check-list-surgical-safety-en.pdf"),
 'Canadian Patient Safety Institute. (2014). <em>Prevent surgical site infections: Getting started kit</em>. Safer Healthcare Now! ' + link("https://picnet.ca/wp-content/uploads/SSI-Getting-Started-Kit_SaferHealthcareNow.pdf"),
 'Castelino, T., Fiore, J. F., Niculiseanu, P., Landry, T., Augustin, B., &amp; Feldman, L. S. (2016). The effect of early mobilization protocols on postoperative outcomes following abdominal and thoracic surgery: A systematic review. <em>Surgery, 159</em>(4), 991–1003. ' + doi("10.1016/j.surg.2015.11.029"),
 'Charoenkwan, K., Nantasupha, C., Muangmool, T., &amp; Matovinovic, E. (2024). ' + coch(2024, 8, "Early versus delayed oral feeding after major gynaecologic surgery.", "CD004508.pub5"),
 'Chen, R., Tang, L.-h., Sun, T., Zeng, Z., Zhang, Y.-y., Ding, K., &amp; Meng, Q.-t. (2020). Mechanism and management of fentanyl-induced cough. <em>Frontiers in Pharmacology, 11</em>, Article 584177. ' + doi("10.3389/fphar.2020.584177"),
 'Chrouser, K., Fowler, K. E., Mann, J. D., Quinn, M., Ameling, J., Hendren, S., Krapohl, G., Skolarus, T. A., Bernstein, S. J., &amp; Meddings, J. (2024). Urinary retention evaluation and catheterization algorithm for adult inpatients. <em>JAMA Network Open, 7</em>(7), Article e2422281. ' + doi("10.1001/jamanetworkopen.2024.22281"),
 'Clark, M., &amp; Bailey, S. (2023). Single-use wearable wireless sensors for vital sign monitoring. <em>Canadian Journal of Health Technologies, 3</em>(11). ' + doi("10.51731/cjht.2023.780"),
 'CLOTS Trials Collaboration. (2009). Effectiveness of thigh-length graduated compression stockings to reduce the risk of deep vein thrombosis after stroke (CLOTS trial 1): A multicentre, randomised controlled trial. <em>The Lancet, 373</em>(9679), 1958–1965. ' + doi("10.1016/S0140-6736(09)60941-7"),
 'College of Physicians and Surgeons of British Columbia. (2026). <em>Handling patient requests for explanted medical devices, human tissue or specimens</em> [Policy, version 1.0]. ' + link("https://www.cpsbc.ca/files/pdf/NH-P-Handling-Patient-Requests.pdf"),
 'Covidien. (2013). <em>Kendall SCD 700 sequential compression system: Operation and service manual</em>. ' + link("https://www.medcomgroup.com/content/Kendall%20700%20Series%20SCD%20Operations%20Manual.pdf"),
 'Davis, C. R., Beeson, T., Porter, H. M., &amp; Giuliano, K. K. (2024). Evaluation of a novel mechanical compression device. <em>AJN, American Journal of Nursing, 124</em>(11), 54–60. ' + doi("10.1097/01.NAJ.0001081748.24595.eb"),
 'Davis, R. (2022). Closure of laparotomy wound dehiscence. In <em>Open manual of surgery in resource-limited settings</em>. Vanderbilt University Medical Center. ' + link("https://www.vumc.org/global-surgical-atlas/sites/default/files/public_files/PDF/Closure%20of%20laparotomy%20dehiscence.pdf"),
 'Dhoonmoon, L., Nair, H. K. R., Abbas, Z., Andrews, E., McConnie, S., Pearson, J., Waheed, M., &amp; Wijeyaratne, M. (2023). <em>Wound care and skin tone: Signs, symptoms and terminology for all skin tones</em>. Wounds International. ' + link("https://woundsinternational.com/wp-content/uploads/2023/05/MULTI23_CD_SkinTones_WINT-web.pdf"),
 'Dobson, G. R., Bak, A. B., Chau, A., Denomme, J., Fuda, G., Mc Donnell, C., Milkovich, R., Milne, A. D., Murdoch, J., Sparrow, K., Subramani, Y., &amp; Young, C. (2026). Guidelines to the practice of anesthesia—Revised edition 2026. <em>Canadian Journal of Anesthesia, 73</em>(1), 13–60. ' + doi("10.1007/s12630-026-03075-w"),
 'Downey, W. R. (2020, February 9). Wound dehiscence. <em>American Nurse</em>. ' + link("https://www.myamericannurse.com/wound-dehiscence/"),
 'Duceppe, E., Parlow, J., MacDonald, P., Lyons, K., McMullen, M., Srinathan, S., Graham, M., Tandon, V., Styles, K., Bessissow, A., Sessler, D. I., Bryson, G., &amp; Devereaux, P. J. (2017). Canadian Cardiovascular Society guidelines on perioperative cardiac risk assessment and management for patients who undergo noncardiac surgery. <em>Canadian Journal of Cardiology, 33</em>(1), 17–32. ' + doi("10.1016/j.cjca.2016.09.008"),
 'Dumville, J. C., Gray, T. A., Walter, C. J., Sharp, C. A., Page, T., Macefield, R., Blencowe, N., Milne, T. K., Reeves, B. C., &amp; Blazeby, J. (2016). ' + coch(2016, 12, "Dressings for the prevention of surgical site infection.", "CD003091.pub4"),
 'El-Boghdadly, K., Dhesi, J., Fabb, P., Levy, N., Lobo, D. N., McKechnie, A., Mustafa, O., Newland-Jones, P., Patel, A., Pournaras, D. J., Clare, K., &amp; Dhatariya, K. (2025). Elective peri-operative management of adults taking glucagon-like peptide-1 receptor agonists, glucose-dependent insulinotropic peptide agonists and sodium-glucose cotransporter-2 inhibitors: A multidisciplinary consensus statement. <em>Anaesthesia, 80</em>(4), 412–424. ' + doi("10.1111/anae.16541"),
 'Elvir-Lazo, O. L., White, P. F., Yumul, R., &amp; Cruz Eng, H. (2020). Management strategies for the treatment and prevention of postoperative/postdischarge nausea and vomiting: An updated review. <em>F1000Research, 9</em>, Article 983. ' + link("https://doi.org/10.12688/f1000research.21832.1"),
 'Ernstmeyer, K., &amp; Christman, E. (Eds.). (2023). <em>Nursing skills</em> (2nd ed.). WisTech Open. ' + link("https://wtcs.pressbooks.pub/nursingskills/"),
 'Ernstmeyer, K., &amp; Christman, E. (Eds.). (2025). Postoperative nursing care. In <em>Health alterations</em>. WisTech Open. ' + link("https://wtcs.pressbooks.pub/healthalts/chapter/2-5-postoperative-nursing-care/"),
 'Fernandez, R., &amp; Griffiths, R. (2005). A comparison of an evidence based regime with the standard protocol for monitoring postoperative observation: A randomised controlled trial. <em>Australian Journal of Advanced Nursing, 23</em>(1), 15–21.',
 'Freeman, R., Wieling, W., Axelrod, F. B., Benditt, D. G., Benarroch, E., Biaggioni, I., Cheshire, W. P., Chelimsky, T., Cortelli, P., Gibbons, C. H., Goldstein, D. S., Hainsworth, R., Hilz, M. J., Jacob, G., Kaufmann, H., Jordan, J., Lipsitz, L. A., Levine, B. D., Low, P. A., . . . van Dijk, J. G. (2011). Consensus statement on the definition of orthostatic hypotension, neurally mediated syncope and the postural tachycardia syndrome. <em>Clinical Autonomic Research, 21</em>(2), 69–72. ' + doi("10.1007/s10286-011-0119-5"),
 'Gould, M. K., Garcia, D. A., Wren, S. M., Karanicolas, P. J., Arcelus, J. I., Heit, J. A., &amp; Samama, C. M. (2012). Prevention of VTE in nonorthopedic surgical patients. <em>Chest, 141</em>(2, Suppl.), e227S–e277S. ' + doi("10.1378/chest.11-2297"),
 'Haines, K. J., Skinner, E. H., &amp; Berney, S. (2013). Association of postoperative pulmonary complications with delayed mobilisation following major abdominal surgery: An observational cohort study. <em>Physiotherapy, 99</em>(2), 119–125. ' + doi("10.1016/j.physio.2012.05.013"),
 'Health Canada. (n.d.). <em>Summary safety review: Glucagon-like peptide 1 receptor agonists: Pulmonary aspiration</em>. Government of Canada. Retrieved December 19, 2026, from ' + link("https://dhpp.hpfb-dgpsa.ca/review-documents/resource/SSR1773942015728"),
 'Health Canada. (2022). <em>Pulse oximeters: For health care providers</em>. Government of Canada. ' + link("https://www.canada.ca/en/health-canada/services/drugs-medical-devices/pulse-oximeters/health-care-providers.html"),
 'Health Canada. (2024). <em>Summary safety review: Sodium-glucose cotransporter-2 (SGLT2) inhibitors: Diabetic ketoacidosis</em>. Government of Canada. ' + link("https://dhpp.hpfb-dgpsa.ca/review-documents/resource/SSR1724175682293"),
 HEC + '. (2023). <em>Enhanced Recovery Canada: Clinical pathway for colorectal surgery</em> (Version 2). ' + link("https://a-ca.storyblok.com/f/850807391887861/a95e12a328/hec-11265-erc-colorectal-pathway-bowel-surgery-en-110123.pdf"),
 'Heart and Stroke Foundation of Canada. (2022). <em>Canadian stroke best practice recommendations: Acute stroke management: Inpatient prevention and management of complications following stroke</em> (7th ed., update 2022). ' + link("https://www.strokebestpractices.ca/recommendations/acute-stroke-management/inpatient-prevention-and-management-of-complications-following-stroke"),
 'Hopkins, P. M., Girard, T., Dalay, S., Jenkins, B., Thacker, A., Patteril, M., &amp; McGrady, E. (2021). Malignant hyperthermia 2020. <em>Anaesthesia, 76</em>(5), 655–664. ' + doi("10.1111/anae.15317"),
 'Kakkos, S., Kirkilesis, G., Caprini, J. A., Geroulakos, G., Nicolaides, A., Stansby, G., &amp; Reddy, D. J. (2022). ' + coch(2022, 1, "Combined intermittent pneumatic leg compression and pharmacological prophylaxis for prevention of venous thromboembolism.", "CD005258.pub4"),
 'Kindel, T. L., Wang, A. Y., Wadhwa, A., Schulman, A. R., Sharaiha, R. Z., Kroh, M., Ghanem, O. M., Levy, S., Joshi, G. P., &amp; LaMasters, T. (2025). Multi-society clinical practice guidance for the safe use of glucagon-like peptide-1 receptor agonists in the perioperative period. <em>Surgical Endoscopy, 39</em>(1), 180–183. ' + doi("10.1007/s00464-024-11263-2"),
 'Kristensen, P., Ramsgaard Jensen, A., Hvarregaard, N., Desirée Kjaersgaard, E., &amp; Holte, K. (2026). Fascial dehiscence despite declared adoption of European Hernia Society guidelines: A retrospective study following laparotomy. <em>Hernia, 30</em>(1), Article 380. ' + doi("10.1007/s10029-026-03886-2"),
 'Lee, L. A., Caplan, R. A., Stephens, L. S., Posner, K. L., Terman, G. W., Voepel-Lewis, T., &amp; Domino, K. B. (2015). Postoperative opioid-induced respiratory depression: A closed claims analysis. <em>Anesthesiology, 122</em>(3), 659–665. ' + doi("10.1097/ALN.0000000000000564"),
 'Legrand, M., Falcone, J., Cholley, B., Charbonneau, H., Delaporte, A., Lemoine, A., Garot, M., Joosten, A., Meistelman, C., Cheron-Leroy, D., Rives, J.-P., Pastene, B., Dewitte, A., Sigaut, S., Danguy des Deserts, M., Truc, C., Boisson, M., Lasocki, S., Cuvillon, P., . . . Gayat, E. (2024). Continuation vs discontinuation of renin-angiotensin system inhibitors before major noncardiac surgery: The Stop-or-Not randomized clinical trial. <em>JAMA, 332</em>(12), 970–978. ' + doi("10.1001/jama.2024.17123"),
 'Lim, C. S., &amp; Davies, A. H. (2014). Graduated compression stockings. <em>Canadian Medical Association Journal, 186</em>(10), E391–E398. ' + doi("10.1503/cmaj.131281"),
 'London Health Sciences Centre. (n.d.). <em>Delirium care: Preparing for surgery</em>. Retrieved December 19, 2026, from ' + link("https://www.lhsc.on.ca/delirium-care/preparing-for-surgery"),
 'London Health Sciences Centre. (2023). <em>Standards for fluid balance monitoring</em>. Critical Care Trauma Centre. ' + link("https://www.lhsc.on.ca/critical-care-trauma-centre/standards-for-fluid-balance-monitoring"),
 'Malcolm, J., Halperin, I., Miller, D. B., Moore, S., Nerenberg, K. A., Woo, V., &amp; Yu, C. H. (2018). In-hospital management of diabetes. <em>Canadian Journal of Diabetes, 42</em>(Suppl. 1), S115–S123. ' + doi("10.1016/j.jcjd.2017.10.014"),
 'Martin, D., Hübner, M., Moulin, E., Pache, B., Clerc, D., Hahnloser, D., Demartines, N., &amp; Grass, F. (2018). Timing, diagnosis, and treatment of surgical site infections after colonic surgery: Prospective surveillance of 1263 patients. <em>Journal of Hospital Infection, 100</em>(4), 393–399. ' + doi("10.1016/j.jhin.2018.09.011"),
 'McVicar, J. A., Poon, A., Caron, N. R., Bould, M. D., Nickerson, J. W., Ahmad, N., Kimmaliardjuk, D. M., Sheffield, C., Champion, C., &amp; McIsaac, D. I. (2021). Postoperative outcomes for Indigenous Peoples in Canada: A systematic review. <em>Canadian Medical Association Journal, 193</em>(20), E713–E722. ' + doi("10.1503/cmaj.191682"),
 'Moore, K. D., Nichols-Willey, J., &amp; Orlosky-Novack, J. (2013, August 11). Enhancing patient outcomes with sequential compression device therapy. <em>American Nurse</em>. ' + link("https://www.myamericannurse.com/enhancing-patient-outcomes-with-sequential-compression-device-therapy/"),
 'MyHealth.Alberta.ca. (2026). <em>Deep breathing, coughing, and moving after abdominal surgery</em>. ' + link("https://myhealth.alberta.ca/Alberta/Pages/deep-breathing-coughing-after-abdominal-surgery.aspx"),
 'National Institute for Health and Care Excellence. (2007). <em>Acutely ill adults in hospital: Recognising and responding to deterioration</em> (CG50). ' + link("https://www.nice.org.uk/guidance/cg50"),
 'National Institute for Health and Care Excellence. (2018). <em>Venous thromboembolism in over 16s: Reducing the risk of hospital-acquired deep vein thrombosis or pulmonary embolism</em> (NG89, updated 2019). ' + link("https://www.nice.org.uk/guidance/ng89"),
 'National Institute for Health and Care Excellence. (2020). <em>Surgical site infections: Prevention and treatment</em> (NICE guideline NG125; original work published 2019). ' + link("https://www.nice.org.uk/guidance/ng125"),
 'NHS Learning Hub. (n.d.). <em>Procedure guideline: Step-by-step guide to measuring and applying antiembolism stockings</em>. Retrieved December 19, 2026, from ' + link("https://content.learninghub.nhs.uk/content/4e5202f5-5c43-44d4-8ab7-ae2ebc20a512/story_content/external_files/Procedure%20guideline%20Step-by-step%20guide%20to%20measuring%20and%20applying%20AES.pdf"),
 'Niagara Health. (2017). <em>Consent or refusal for transfusion of blood components and/or products</em> (Form 900055, version 5). ' + link("https://www.niagarahealth.on.ca/files/CONS3900055ConsentorRefusalforTransfusionofBloodComponentsandorProductsv5Fillable.pdf"),
 'Norfolk and Norwich University Hospitals. (n.d.). <em>Anti-embolism stockings: A patient\'s guide</em>. Retrieved December 19, 2026, from ' + link("https://www.nnuh.nhs.uk/publication/download/anti-embolism-stockings-6"),
 'Norman, G., Shi, C., Goh, E. L., Murphy, E. M., Reid, A., Chiverton, L., Stankiewicz, M., &amp; Dumville, J. C. (2022). ' + coch(2022, 4, "Negative pressure wound therapy for surgical wounds healing by primary closure.", "CD009261.pub7"),
 'Nova Scotia Health. (2025). <em>Gradient compression stockings</em> [Patient and family guide]. ' + link("https://www.nshealth.ca/sites/default/files/documents/2055-2025.07.22.pdf"),
 'Ontario Health. (2023). <em>Surgical site infections: Care in all settings: Prevention, identification, and care coordination</em> [Quality standard]. ' + link("https://www.ontariohealth.ca/content/dam/ontariohealth/documents/filter-list/qs/qs-surgical-site-infections-quality-standard-en.pdf"),
 'Park, E. J., &amp; Hong, J.-M. (2026). Whether to hold and what to measure: Perioperative euglycemic ketoacidosis in patients taking SGLT2 inhibitors. <em>Anesthesia and Pain Medicine, 21</em>(4), 465–485. ' + doi("10.17085/apm.26812"),
 'Pasquina, P., Tramér, M. R., Granier, J.-M., &amp; Walder, B. (2006). Respiratory physiotherapy to prevent pulmonary complications after abdominal surgery: A systematic review. <em>Chest, 130</em>(6), 1887–1899. ' + doi("10.1378/chest.130.6.1887"),
 'Pile, J. C. (2006). Evaluating postoperative fever: A focused approach. <em>Cleveland Clinic Journal of Medicine, 73</em>(Suppl. 1), S62–S66. ' + doi("10.3949/ccjm.73.suppl_1.s62"),
 'Pusey-Reid, E., Quinn, L., Samost, M. E., &amp; Reidy, P. A. (2023). Skin assessment in patients with dark skin tone. <em>AJN, American Journal of Nursing, 123</em>(3), 36–43. ' + doi("10.1097/01.NAJ.0000921800.61980.7e"),
 'Resuscitation Council UK. (2025). <em>First aid guidelines</em>. ' + link("https://www.resus.org.uk/professional-library/2025-resuscitation-guidelines/first-aid-guidelines"),
 'Riesberg, J. C., Gurney, J. M., Morgan, M., Northern, D. M., Onifer, D. J., Gephart, W. J., Remley, M. A., Eickhoff, E., Miller, C., Eastridge, B. J., Montgomery, H. R., Butler, F. K., &amp; Drew, B. (2021). The management of abdominal evisceration in tactical combat casualty care: TCCC guideline change 20-02. <em>Journal of Special Operations Medicine, 21</em>(4), 138–142. ' + doi("10.55460/9U6S-1K7M"),
 'Royal Children\'s Hospital Melbourne. (2025). <em>Routine post anaesthetic observation</em> [Nursing guideline]. ' + link("https://www.rch.org.au/rchcpg/hospital_clinical_guideline_index/Routine_post_anaesthetic_observation/"),
 'Sachdeva, A., Dalton, M., &amp; Lees, T. (2018). ' + coch(2018, 11, "Graduated compression stockings for prevention of deep vein thrombosis.", "CD001484.pub4"),
 'Scottish Stroke Nurses Forum. (2014). <em>Guidance on the use of intermittent pneumatic compression (IPC) for the prevention of venous thromboembolism (VTE) after stroke</em>. Chest, Heart &amp; Stroke Scotland. ' + link("https://www.chss.org.uk/documents/2014/08/guidance-on-the-use-of-intermittent-pneumatic-compression-ipc-for-the-prevention-of-venous-thromboembolism-vte-after-stroke-pdf.pdf"),
 'Shalhoub, J., Lawton, R., Hudson, J., Baker, C., Bradbury, A., Dhillon, K., Everington, T., Gohel, M. S., Hamady, Z., Hunt, B. J., Stansby, G., Warwick, D., Norrie, J., &amp; Davies, A. H. (2020). Graduated compression stockings as adjuvant to pharmaco-thromboprophylaxis in elective surgical patients (GAPS study): Randomised controlled trial. <em>BMJ, 369</em>, Article m1309. ' + doi("10.1136/bmj.m1309"),
 'Spence, J., LeManach, Y., Chan, M. T. V., Wang, C. Y., Sigamani, A., Xavier, D., Pearse, R., Alonso-Coello, P., Garutti, I., Srinathan, S. K., Duceppe, E., Walsh, M., Borges, F. K., Malaga, G., Abraham, V., Faruqui, A., Berwanger, O., Biccard, B. M., Villar, J. C., . . . Devereaux, P. J. (2019). Association between complications and death within 30 days after noncardiac surgery. <em>Canadian Medical Association Journal, 191</em>(30), E830–E837. ' + doi("10.1503/cmaj.190221"),
 'Strickland, S. L., Rubin, B. K., Drescher, G. S., Haas, C. F., O\'Malley, C. A., Volsko, T. A., Branson, R. D., &amp; Hess, D. R. (2013). AARC clinical practice guideline: Effectiveness of nonpharmacologic airway clearance therapies in hospitalized patients. <em>Respiratory Care, 58</em>(12), 2187–2193. ' + doi("10.4187/respcare.02925"),
 'Tanner, J., &amp; Melen, K. (2021). ' + coch(2021, 8, "Preoperative hair removal to reduce surgical site infection.", "CD004122.pub5"),
 'Team, V., Gethin, G., Ivory, J. D., Crawford, K., Bouguettaya, A., &amp; Weller, C. D. (2019). Ankle brachial pressure index and compression application: Review summary. <em>Wound Practice and Research, 27</em>(2), 74–77. ' + doi("10.33235/wpr.27.2.74-77"),
 'Tecson, A., Lewis, K., Somayaji, R., Arsenault, A., Fry, N. J., &amp; Kuhnke, J. L. (2025). Best practice recommendations for the prevention and management of surgical wound complications. ' + WCED + doi("10.56885/PULG8219"),
 'Thrombosis Canada. (2026a). <em>DOACs: Perioperative management</em> [Clinical guide, version October 13, 2026]. ' + link(TCG + "PERIOPERATIVEMANAGEMENTOFPATIE"),
 'Thrombosis Canada. (2026b). <em>Perioperative management of antiplatelet therapy</em> [Clinical guide, version July 11, 2026]. ' + link(TCG + "95"),
 'Thrombosis Canada. (2026c). <em>Thromboprophylaxis: Non-orthopedic surgery</em> [Clinical guide, version July 22, 2026]. ' + link(TCG + "THROMBOPROPHYLAXISAFTERNONORTH"),
 'Thrombosis Canada. (2026d). <em>Warfarin: Perioperative management</em> [Clinical guide, version June 24, 2026]. ' + link(TCG + "PERIOPERATIVEMANAGEMENTOFPATIE_1"),
 'Toon, C. D., Sinha, S., Davidson, B. R., &amp; Gurusamy, K. S. (2015). ' + coch(2015, 7, "Early versus delayed post-operative bathing or showering to prevent wound complications.", "CD010075.pub3"),
 'University Health Network. (2016). <em>Paracentesis order set</em> (Form D-6902). ' + link("https://www.uhn.ca/UHNReferrals/Paracentesis_Order_Set.pdf"),
 'University Health Network. (2026). <em>Interpretation services</em> (Policy 3.40.011). ' + link("https://www.uhn.ca/corporate/AboutUHN/Governance_Leadership/Policies/Documents/3.40.011_Interpretation_Translation_Services.pdf"),
 'Urbach, D. R., Govindarajan, A., Saskin, R., Wilton, A. S., &amp; Baxter, N. N. (2014). Introduction of surgical safety checklists in Ontario, Canada. <em>New England Journal of Medicine, 370</em>(11), 1029–1038. ' + doi("10.1056/NEJMsa1308261"),
 'Vancouver Coastal Health. (2017). <em>Aboriginal cultural practices: A guide for physicians and allied health care professionals</em> [Archived copy]. ' + link("https://web.archive.org/web/20240320052655/http://vchnews.ca/wp-content/uploads/2017/09/61459-VCH-AH-Cultural-Practices-042017-V6R3.pdf"),
 'Vila, H., Smith, R. A., Augustyniak, M. J., Nagi, P. A., Soto, R. G., Ross, T. W., Cantor, A. B., Strickland, J. M., &amp; Miguel, R. V. (2005). The efficacy and safety of pain management before and after implementation of hospital-wide pain management standards: Is patient safety compromised by treatment based solely on numerical pain ratings? <em>Anesthesia &amp; Analgesia, 101</em>(2), 474–480. ' + doi("10.1213/01.ANE.0000155970.45321.A8"),
 'Webster, J., &amp; Osborne, S. (2015). ' + coch(2015, 2, "Preoperative bathing or showering with skin antiseptics to prevent surgical site infection.", "CD004985.pub5"),
 'Winnipeg Regional Health Authority. (2023). <em>Respecting use of traditional medicines &amp; sacred tobacco in Indigenous ceremonies</em>. ' + link("https://wrha.mb.ca/files/indigenous-health-traditional-medicines-and-sacred-tobacco.pdf"),
 'Woodcock, T., Barker, P., Daniel, S., Fletcher, S., Wass, J. A. H., Tomlinson, J. W., Misra, U., Dattani, M., Arlt, W., &amp; Vercueil, A. (2020). Guidelines for the management of glucocorticoids during the peri-operative period for patients with adrenal insufficiency: Guidelines from the Association of Anaesthetists, the Royal College of Physicians and the Society for Endocrinology UK. <em>Anaesthesia, 75</em>(5), 654–663. ' + doi("10.1111/anae.14963"),
 'Yentis, S. M., Lucas, D. N., Brigante, L., Collis, R., Cowley, P., Denning, S., Fawcett, W. J., &amp; Gibson, A. (2020). Safety guideline: Neurological monitoring associated with obstetric neuraxial block 2020. <em>Anaesthesia, 75</em>(7), 913–919. ' + doi("10.1111/anae.14993"),
 'Yi, V. N., Tang, R., &amp; Jung, J. J. (2026). Are superficial surgical site infections underrecognized in Black patients? A NSQIP database analysis. <em>Surgical Endoscopy, 40</em>(3), 2230–2237. ' + doi("10.1007/s00464-025-12500-y"),
 'Zeitz, K., &amp; McCutcheon, H. (2002). Policies that drive the nursing practice of postoperative observations. <em>International Journal of Nursing Studies, 39</em>(8), 831–839. ' + doi("10.1016/S0020-7489(02)00024-X"),
 'Zeitz, K., &amp; McCutcheon, H. (2006). Observations and vital signs: Ritual or vital for the monitoring of postoperative patients? <em>Applied Nursing Research, 19</em>(4), 204–211. ' + doi("10.1016/j.apnr.2005.09.005"),
]

ABOUT = about(17, "Perioperative care", 17)
