from common import ref, about, link

SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Look first.</strong> Breathing, colour and alertness from the doorway come before any routine.</li>
<li><strong>Compare three ways:</strong> with the other side, with last time, and with the client's own normal.</li>
<li><strong>Use the same order every time,</strong> on bare skin, with clean equipment and with permission.</li>
<li><strong>In dark skin, cyanosis can look grey, and poor blood flow is easy to miss.</strong> Look at the lips, the tongue and the inside of the mouth. Give more weight to warmth, feeling, pain and pulses than to colour.</li>
<li><strong>Clear lungs do not rule out disease.</strong> Stridor and absent air entry are emergencies.</li>
<li><strong>S1 is the mitral and tricuspid valves closing. S2 is the aortic and pulmonic valves closing.</strong> Report any new sound or rhythm.</li>
<li><strong>Bowel sounds tell you little.</strong> Ask about gas, stool, nausea and pain, and look at the whole client. A rigid abdomen, or a pulsing lump with pain, fainting or low blood pressure, is an emergency.</li>
<li><strong>Chart the GCS in three parts.</strong> Write NT, never 1, for a part that cannot be tested. A drop of 1 point that lasts is a reason to call.</li>
<li><strong>Pain out of proportion, or pain when you move the fingers or toes, is compartment syndrome until proven otherwise.</strong> A pulse does not rule it out.</li>
<li><strong>Keep a limb with possible compartment syndrome at heart level,</strong> and get the cast or dressing opened.</li>
<li><strong>Never massage a calf that may have a clot,</strong> and do not test for Homans' sign.</li>
<li><strong>Sudden confusion or sleepiness is delirium until proven otherwise.</strong> Screen, report, and look for the cause.</li>
<li><strong>After a stroke, nothing by mouth, not even pills,</strong> until a trained person has done the swallowing screen and the client has passed.</li>
</ol>
'''

CASE = '''
<p class="case-intro">This case follows one client through four days in an Ontario hospital. Work through the stages in order, and answer each stage's question using only what is known at that point.</p>
<h3 class="stage">Stage 1 · Monday 1530, arrival on the unit</h3>
<p>Wanda Kowalczyk, 78, slipped on ice and broke her right tibia. The skin is not broken. Her leg is in a splint wrapped with bandages, and surgery is planned for the morning. She has heart failure, and wears two hearing aids. At home she lives alone and does her own banking. Tariq, RN, does a head-to-toe assessment. Her pain is 4/10.</p>
<div class="qslot" data-qids="q1"></div>
<h3 class="stage">Stage 2 · Monday 1900, a change</h3>
<p>The surgeon saw Mrs. Kowalczyk at 1600, loosened the bandage, and ordered checks every hour. Her pain was 4/10 until 1800. Now it is 9/10, even though she had hydromorphone 40 minutes ago. When Tariq gently bends her toes up, she cries out. The calf above the bandage feels tight. The foot is warm, the foot pulse is present, and capillary refill is 2 seconds.</p>
<div class="qslot" data-qids="q2"></div>
<h3 class="stage">Stage 3 · Tuesday 1400, after surgery</h3>
<p>She had an emergency fasciotomy on Monday night. The leg is warm, and she can move her toes. The morning report was "quiet, resting nicely". Her daughter Ewa says, "Mom has been asleep since I came in. When she wakes up she stops in the middle of a sentence. This is not my mother." The hearing aids are in the drawer.</p>
<div class="qslot" data-qids="q3"></div>
<h3 class="stage">Stage 4 · Tuesday 1430, looking for the cause</h3>
<p>Her 4AT score is 8. Her respiratory rate is 24, and her oxygen saturation is 90% on room air. The physician is on the way. Tariq wants to listen to her lungs. She can sit forward with help, but gets tired after three or four deep breaths.</p>
<div class="qslot" data-qids="q4"></div>
<h3 class="stage">Stage 5 · Thursday 0900, a new finding</h3>
<p>After treatment for fluid in her lungs, Mrs. Kowalczyk is clear-headed again, and asks for her crossword. During the morning assessment, the calf of her <em>left</em> leg, the one that was not injured, is warm and sore. It measures 4 cm more than it did yesterday. She says, "Could you rub it for me, dear? It feels like a cramp."</p>
<div class="qslot" data-qids="q5"></div>
'''

Q = [
 dict(id="q1", skill=["6.2", "6.7"], tag="Core", level="Analyzing", multi=False,
  stem="Which finding should Tariq report first?",
  opts=["Ankle swelling with a 2 mm pit on both sides, which she has had for years",
        "Capillary refill of 3 seconds in both hands, which are cool from the cold",
        "Tingling in her right toes, which started after the splint was put on",
        "A sore bruise on her left hip, about the size of a coin, from the fall"],
  ans=["c"],
  rat="<strong>C is correct.</strong> New tingling in the toes of an injured leg is an early sign that a nerve is short of blood. It may be a tight bandage or the start of compartment syndrome, and it needs a call now (ACI, 2026). <strong>A</strong> is incorrect: this is her usual state, so chart it as a baseline. <strong>B</strong> is incorrect: 3 seconds is at the usual limit, it is the same on both sides, and cold hands refill slowly (Schriger &amp; Baraff, 1988). <strong>D</strong> is incorrect: a small bruise is expected after a fall. Chart it, and check that she can move the hip, but it does not come first."),
 dict(id="q2", skill=["6.7"], tag="Core", level="Applying", multi=False,
  stem="What should Tariq do first?",
  opts=["Raise the leg above her heart on two pillows, and put ice on the calf",
        "Call the surgeon now, and ask for the splint and bandage to be opened",
        "Give the next dose of hydromorphone early, and check the leg in an hour",
        "Keep checking every hour while the foot stays warm and has a pulse"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Pain that is out of proportion, pain on passive movement, pain that medication no longer helps, and a tight calf point to acute compartment syndrome. It is a surgical emergency. Dressings are released to the skin, and the limb is checked again within 30 minutes (BOA, 2025). <strong>A</strong> is incorrect: raising the leg above the heart lowers its blood flow. Keep it at heart level (ACI, 2026). <strong>C</strong> is incorrect: pain relief matters, but waiting an hour could cost her the leg. <strong>D</strong> is incorrect: a pulse and normal refill are often present even when compartment syndrome is well established (Taylor et al., 2012)."),
 dict(id="q3", skill=["6.9"], tag="Core", level="Applying", multi=True,
  stem="Which actions should Tariq take now? Select all that apply.",
  opts=["Let her sleep, and look at her thinking again in the morning when she is rested",
        "Put her hearing aids in, and check that they work",
        "Screen her with the agency's delirium tool, such as the 4AT",
        "Take vital signs, oxygen saturation and blood glucose, and scan her bladder",
        "Put soft wrist restraints on her, in case she pulls at her dressing or drain",
        "Tell the physician now if the screen is positive"],
  ans=["b", "c", "d", "f"],
  rat="<strong>B, C, D and F are correct.</strong> A sudden change that a family member notices, with sleepiness and poor attention, suggests hypoactive delirium, the quiet form that is easily missed (CCSMH, 2024). <strong>B:</strong> a person who cannot hear can look confused, and correcting hearing is part of care. <strong>C:</strong> a validated screen is the next step. <strong>D:</strong> delirium has a physical cause, and these checks find common ones. <strong>F:</strong> a positive screen needs a medical assessment now. <strong>A</strong> is incorrect: waiting delays finding a cause that may be dangerous. <strong>E</strong> is incorrect: restraints are not justified here, and can make delirium worse."),
 dict(id="q4", skill=["6.3"], tag="Core", level="Applying", multi=False,
  stem="How should Tariq listen to her lungs?",
  opts=["Start low on her back, go side to side on bare skin, and let her rest",
        "Start at the top of her back as usual, and work down without stopping",
        "Listen through the gown at the front, and let her lie still",
        "Leave the lungs for now, and wait until her oxygen level has come up"],
  ans=["a"],
  rat="<strong>A is correct.</strong> When a client is short of breath or tires easily, start at the bases, so that the most important area is heard before they are exhausted (Ernstmeyer &amp; Christman, 2023). Bare skin and side-to-side comparison always apply. <strong>B</strong> is incorrect: she tires after a few breaths, and the bases would be missed. <strong>C</strong> is incorrect: cloth makes false sounds, and most of the lower lobes can be heard only from the back. <strong>D</strong> is incorrect: the saturation shows that there is a problem. What he hears helps the physician to find the cause."),
 dict(id="q5", skill=["6.8"], tag="Core", level="Applying", multi=False,
  stem="What should Tariq do about the left calf?",
  opts=["Rub the calf gently, and offer a warm pack to ease the cramp",
        "Bend the foot up, and report the calf only if this is painful",
        "Put on a compression stocking, and measure the calf tomorrow",
        "Report it now, and tell her and the team not to rub the calf"],
  ans=["d"],
  rat="<strong>D is correct.</strong> One warm, sore calf that is 4 cm larger, in a client who has had surgery and bed rest, may be a deep vein thrombosis. She needs an assessment and a test today. Rubbing could move a clot to the lungs (Sutham et al., 2020). Explain this kindly, and offer another way to make her comfortable. <strong>A</strong> is incorrect for that reason. <strong>B</strong> is incorrect: this is Homans' sign, which can neither confirm nor rule out a clot (Pennisi &amp; Costa, 2026). <strong>C</strong> is incorrect: waiting a day is unsafe, and compression is not started until the cause is known."),
 dict(id="q10", skill=["6.1"], tag="Core", level="Applying", multi=False,
  stem="A client with dark brown skin is breathing fast. The pulse oximeter reads 94%. Where should the nurse look for cyanosis, and for what colour?",
  opts=["The lips, tongue and inside of the mouth, for a grey colour",
        "The cheeks and forehead, for a blue or purple colour",
        "The whites of the eyes, for a yellow colour near the iris",
        "The backs of the hands, for a pink or red colour"],
  ans=["a"],
  rat="<strong>A is correct.</strong> In darker skin, central cyanosis can look grey or whitish, and shows best in the lips, tongue and mouth (Lapum &amp; Hughes, 2024). <strong>B</strong> is incorrect: waiting for a blue face means that cyanosis will be missed. <strong>C</strong> describes jaundice. <strong>D</strong> describes redness from more blood flow, which is also hard to see in dark skin. Do not let the 94% reassure you. Pulse oximeters can read higher than the true level in people with darker skin (Health Canada, 2022), and the fast breathing still needs an explanation."),
 dict(id="n1", skill=["6.3", "6.4"], tag="Core", level="Analyzing", type="matrix",
  stem="A nurse listens to the lungs and hearts of four clients. What should the nurse do about each finding?",
  rows=["A harsh, high sound over the neck with each breath in",
        "New fine crackles at both bases. The client speaks in full sentences, and SpO₂ is 94%",
        "Soft sounds, like a light wind, over the outer parts of both lungs",
        "A whoosh between S1 and S2 that is not in the chart. The client feels well"],
  cols=["Expected: chart it", "Report promptly", "Call for emergency help"],
  ans=[2, 1, 0, 1],
  rat="<strong>1 is an emergency.</strong> Stridor means that the upper airway is narrowing, and it can close. <strong>2 is reported promptly.</strong> New crackles may be fluid or infection. This client is not in distress, but needs an assessment today, before it gets worse. <strong>3 is expected.</strong> These are vesicular sounds, the normal sounds of most of the lung. <strong>4 is reported promptly.</strong> It may be an old, harmless murmur that nobody charted, or a valve problem. You cannot tell which, so someone else needs to listen (Ernstmeyer &amp; Christman, 2023)."),
 dict(id="q8", skill=["6.4"], tag="Core", level="Remembering", multi=False,
  stem="Where should the nurse place the stethoscope to hear the mitral valve best in an adult?",
  opts=["Second intercostal space, at the right edge of the sternum",
        "Fifth intercostal space, at the left midclavicular line",
        "Fourth intercostal space, at the left edge of the sternum",
        "Second intercostal space, at the left edge of the sternum"],
  ans=["b"],
  rat="<strong>B is correct.</strong> The mitral area is at the apex of the heart, in the fifth space at the left midclavicular line (Ernstmeyer &amp; Christman, 2023). The apical pulse is counted here too. <strong>A</strong> is the aortic area. <strong>C</strong> is the tricuspid area. <strong>D</strong> is the pulmonic area."),
 dict(id="q7", skill=["6.5"], tag="Core", level="Understanding", multi=True,
  stem="A student is preparing to assess the abdomen of a client who had bowel surgery 2 days ago. Which statements show that the student understands the evidence? Select all that apply.",
  opts=["\"I will ask about gas, stool and nausea, because these tell me more than the sounds do.\"",
        "\"If I hear bowel sounds, the bowel has recovered, and the client can start to eat.\"",
        "\"I need to count the sounds in each quadrant for a full minute, and chart the number.\"",
        "\"If the abdomen is hard and rigid, I will stop, keep the client nothing by mouth, and call for help.\"",
        "\"I will press on the painful area first, so that I know where to be careful after that.\""],
  ans=["a", "d"],
  rat="<strong>A and D are correct.</strong> <strong>A:</strong> the return of bowel sounds was not related to the first passing of gas after surgery (Massey, 2012). <strong>D:</strong> a rigid abdomen suggests infection or bleeding inside it (Sartelli et al., 2017), and surgery may be needed. <strong>B</strong> is incorrect for the same reason that A is correct. <strong>C</strong> is incorrect: counting is not recommended, because bowel activity comes in cycles of up to an hour (Ernstmeyer &amp; Christman, 2023). <strong>E</strong> is incorrect: the painful area comes last. Pain makes the muscles tighten, and then nothing else can be felt."),
 dict(id="n2", skill=["6.6"], tag="Core", level="Applying", type="order",
  stem="A nurse starts a Glasgow Coma Scale check on a client who was sleepy at the last check. Put the steps in order.",
  opts=["Check for anything that could hide a response, such as deafness or a breathing tube",
        "Speak to the client, and then shout",
        "Chart the eye, verbal and motor scores, and then the total",
        "Press on a fingertip, building up the pressure slowly",
        "Watch for eye opening, speech and movement without speaking or touching"],
  ans=["a", "e", "b", "d", "c"],
  rat="<strong>The order is A, E, B, D, C:</strong> check, observe, stimulate, rate (Teasdale, 2015). Looking for barriers comes first, so that deafness is not scored as a brain injury. Watching comes before speaking, because eyes that are already open score 4 and eyes that open to your voice score 3. Sound comes before pressure, and pressure is used only if sound gets no response. The three parts are charted with the total, because the same total can mean very different things."),
 dict(id="q6", skill=["6.6"], tag="Core", level="Analyzing", multi=False,
  stem="A client opens the eyes only when the nurse speaks loudly, talks in sentences but thinks that it is 1998, and reaches up to push the nurse's hand away from the trapezius muscle. The client does not follow requests. Which score should the nurse chart?",
  opts=["E2 V4 M5 = 11/15", "E3 V3 M4 = 10/15", "E3 V4 M6 = 13/15", "E3 V4 M5 = 12/15"],
  ans=["d"],
  rat="<strong>D is correct.</strong> Eyes open to sound: 3. Sentences, but not orientated: confused, 4. A hand that comes up above the clavicle to the place of pressure: localizes, 5 (Teasdale, 2015). The total is 12. <strong>A</strong> is incorrect: E2 means that the eyes open only to pressure. <strong>B</strong> is incorrect: V3 is single words without a conversation, and M4 is bending the arm without reaching the site. <strong>C</strong> is incorrect: M6 needs the client to obey a two-part request."),
 dict(id="n3", skill=["6.9"], tag="Core", level="Applying", type="calc",
  stem="Use Table 6.26. A nurse does a 4AT. The client is fully alert. The client gives the right age, date of birth and place, but the wrong year. On the months backwards, the client starts well and stops after 4 months. The family says that the client has been muddled on and off since yesterday. What is the 4AT score?",
  ans=["6"], unit="points", tol=0,
  rat="<strong>The score is 6.</strong> Alertness is normal: 0. One mistake on the AMT4: 1. Fewer than 7 months in the right order: 1. A sudden change that comes and goes: 4. The total is 0 + 1 + 1 + 4 = 6. A score of 4 or more means possible delirium (MacLullich, 2026), so tell the physician or nurse practitioner now and look for the cause. The family's answer made the difference: without it, the score would have been 2."),
 dict(id="q9", skill=["6.10"], tag="Core", level="Applying", multi=False,
  stem="A client was admitted 3 hours ago with a stroke. The swallowing screen has not been done. The client is alert, has a gag reflex, and is due for aspirin 81 mg by mouth. What should the nurse do?",
  opts=["Crush the tablet, give it in applesauce, and watch for coughing",
        "Give it with a small sip of water, with the client sitting upright",
        "Hold the tablet, and ask for another route and a swallowing screen",
        "Ask the family about trouble with swallowing, and give it if there is none"],
  ans=["c"],
  rat="<strong>C is correct.</strong> No oral medication is given until a screen with a validated tool is done and is normal. Other routes, such as rectal or intravenous, are considered (HSF, 2022). <strong>A</strong> and <strong>B</strong> are incorrect: applesauce and water can both be aspirated, sometimes with no cough, and a gag reflex or being alert does not replace the screen. <strong>D</strong> is incorrect: swallowing before the stroke says nothing about swallowing now."),
 dict(id="n4", skill=["6.7", "6.8"], tag="RN", level="Evaluating", type="bowtie",
  data='<table><caption>A client aged 66 with dark brown skin, 3 hours after an angiogram through the right groin</caption><thead><tr><th scope="col">Foot check</th><th scope="col">1300</th><th scope="col">1400</th><th scope="col">1500</th></tr></thead><tbody><tr><th scope="row">Right foot pulse</th><td>2/3</td><td>1/3</td><td>Not felt</td></tr><tr><th scope="row">Left foot pulse</th><td>2/3</td><td>2/3</td><td>2/3</td></tr><tr><th scope="row">Right foot, warmth</th><td>Warm</td><td>Cool</td><td>Cold</td></tr><tr><th scope="row">Right foot, feeling</th><td>Normal</td><td>Normal</td><td>Numb toes</td></tr><tr><th scope="row">Colour, as charted</th><td>Good</td><td>Good</td><td>Good</td></tr></tbody></table>',
  stem="The RN reviews the flow sheet at 1500. Complete the bow-tie: two actions to take now, the most likely problem and two things to monitor.",
  groups=[dict(label="Actions to take now", opts=["Warm the foot with a heating pad", "Call the vascular team or the rapid response team", "Look for the pulse with a Doppler, and check the groin", "Raise the leg on two pillows"], ans=["b", "c"]),
          dict(label="Most likely problem", opts=["Deep vein thrombosis", "Normal effect of lying flat", "Nerve pain from diabetes", "Blocked artery in the leg"], ans=["d"]),
          dict(label="What to monitor", opts=["Feeling and movement in the toes", "Ankle size with a tape measure", "Pulse, warmth and pain in both feet", "Depth of pitting in the shin"], ans=["a", "c"])],
  rat="<strong>The likely problem is a blocked artery.</strong> Within 2 hours the pulse has gone, the foot has turned cold and the toes are numb, on one side only. Acute limb ischemia threatens the limb in a very short time (Olinic et al., 2019). <strong>Act now:</strong> call the team, use a Doppler, and look at the groin for bleeding or swelling. Heat can burn a numb foot, and raising the leg above the heart lowers its blood flow (ACI, 2026). <strong>Monitor</strong> feeling, movement, pulse, warmth and pain, and compare with the other foot. A clot in a vein makes a leg warm and swollen, not cold. <strong>The trap is the last row.</strong> \"Colour good\" is weak evidence in dark skin: in one study, surgeons saw poor blood flow in 23% of Black volunteers and 93% of white volunteers (Polfer et al., 2018)."),
 dict(id="n5", skill=["6.9"], tag="RN", level="Evaluating", type="cloze",
  data='<table><caption>A client, 81, with delirium from an infection</caption><thead><tr><th scope="col">Time</th><th scope="col">What happened</th></tr></thead><tbody><tr><th scope="row">0900</th><td>Very drowsy. Cannot say what the feeding tube is for. The son, who is the substitute decision-maker, consents to it.</td></tr><tr><th scope="row">1500</th><td>Awake. Explains in his own words what the tube does, and what may happen without it. Says, \"No. I do not want it.\"</td></tr><tr><th scope="row">1530</th><td>The RN is asked to insert the tube.</td></tr></tbody></table>',
  stem="Complete the sentence about what the RN should do.",
  text="The decision that counts now is [[1]], because in Ontario capacity [[2]]. The RN should [[3]].",
  drops=[["the son's consent", "the client's refusal", "the order for the tube"],
         ["can change with time", "ends with delirium", "is set by age"],
         ["insert the tube", "wait for the son", "hold, and call the prescriber"]],
  ans=[1, 0, 2],
  rat="<strong>The client's own refusal counts.</strong> A person may be incapable of deciding about a treatment at one time and capable at another. If the client becomes capable after a substitute has consented, the client's own decision governs (<em>Health Care Consent Act, 1996</em>, ss. 15 and 16). At 1500 he understood the treatment and saw what could happen without it. That is the test, not the diagnosis of delirium or the morning's answer. The RN does not insert the tube, tells the prescriber what the client said and how he showed that he understood, and charts it. His thinking may change again, so a clear time is the time to ask what matters to him."),
]

PRACTICE_QIDS = ["q10", "n1", "q8", "q7", "n2", "q6", "n3", "q9", "n4", "n5"]

TERMS = [
 ("4AT", "A free, 2-minute test for delirium. A score of 4 or more means possible delirium."),
 ("acute compartment syndrome", "An emergency in which pressure inside a closed space of muscle cuts off its blood supply."),
 ("adventitious sounds", "Added lung sounds that are not expected, such as crackles and wheezes."),
 ("aneurysm", "A weak, widened part of an artery. In the abdomen it can burst."),
 ("apex of the heart", "The lower tip of the heart, felt and heard at the fifth left intercostal space in most adults."),
 ("aspiration", "Food, fluid or saliva going into the airway or lungs. Silent aspiration happens with no cough."),
 ("auscultation", "Listening to the body, usually with a stethoscope."),
 ("bruit", "A whooshing sound over an artery, caused by rough blood flow."),
 ("capillary refill", "The time that it takes for colour to return to skin or a nail after it has been pressed pale."),
 ("Confusion Assessment Method (CAM)", "A delirium screening tool based on four features."),
 ("crackles", "Short popping sounds in the lungs, fine or coarse."),
 ("cyanosis", "A blue, purple, grey or whitish colour of the skin or mucous membranes, caused by low oxygen in the blood."),
 ("deep vein thrombosis (DVT)", "A blood clot in a deep vein, most often in the leg."),
 ("delirium", "A sudden change in attention and thinking that comes and goes and has a physical cause."),
 ("diastole", "The part of the heartbeat when the ventricles relax and fill."),
 ("dysphagia", "Difficulty swallowing."),
 ("fasciotomy", "Surgery that opens the tissue around a muscle to release pressure."),
 ("Glasgow Coma Scale (GCS)", "A scale of eye, verbal and motor responses, used to measure level of consciousness. Totals run from 3 to 15."),
 ("inspection", "Looking at the client in a planned and careful way."),
 ("localizing", "Bringing a hand up to the place where pressure is applied. A motor score of 5 on the GCS."),
 ("murmur", "A whooshing or blowing sound between the heart sounds."),
 ("neurovascular assessment", "A check of the nerves and blood supply of a limb."),
 ("palpation", "Using touch to assess."),
 ("paresthesia", "Tingling, prickling or numbness."),
 ("percussion", "Tapping the body to hear whether air, fluid or solid tissue lies underneath."),
 ("pitting edema", "Swelling in which a pit stays in the skin after it has been pressed."),
 ("pronator drift", "Slow turning and sinking of one outstretched arm, a sign of weakness."),
 ("rhonchi", "Low, snoring lung sounds, often from mucus in large airways."),
 ("S1 and S2", "The two normal heart sounds. S1 is the mitral and tricuspid valves closing, and S2 is the aortic and pulmonic valves closing."),
 ("stridor", "A harsh, high sound, usually on the breath in, from a narrowed upper airway."),
 ("systole", "The part of the heartbeat when the ventricles squeeze."),
 ("wheeze", "A long, high, musical lung sound from narrowed airways."),
]

D = "https://doi.org/"
REFS = [
 'Arts, L., Lim, E. H. T., van de Ven, P. M., Heunks, L., &amp; Tuinman, P. R. (2020). The diagnostic accuracy of lung auscultation in adult patients with acute pulmonary pathologies: A meta-analysis. <em>Scientific Reports, 10</em>(1), Article 7347. ' + link(D + "10.1038/s41598-020-64405-6"),
 'BC Guidelines. (2023, July 26). <em>Atrial fibrillation: Diagnosis and management</em>. Government of British Columbia. ' + link("https://www2.gov.bc.ca/gov/content/health/practitioner-professional-resources/bc-guidelines/atrial-fibrillation"),
 'Boaden, E., Burnell, J., Hives, L., Dey, P., Clegg, A., Lyons, M. W., Lightbody, C. E., Hurley, M. A., Roddam, H., McInnes, E., Alexandrov, A., &amp; Watkins, C. L. (2021). Screening for aspiration risk associated with dysphagia in acute stroke. <em>Cochrane Database of Systematic Reviews, 2021</em>(10), Article CD012679. ' + link(D + "10.1002/14651858.CD012679.pub2"),
 'Brennan, P. M., Murray, G. D., &amp; Teasdale, G. M. (2018). Simplifying the use of prognostic information in traumatic brain injury. Part 1: The GCS-Pupils score: An extended index of clinical severity. <em>Journal of Neurosurgery, 128</em>(6), 1612–1620. ' + link(D + "10.3171/2017.12.JNS172780"),
 'British Orthopaedic Association. (2025). <em>Diagnosis and management of compartment syndrome of the extremities</em> [BOA standard, updated July 2025]. ' + link("https://www.boa.ac.uk/resource/boast-10-pdf.html"),
 'Brodovicz, K. G., McNaughton, K., Uemura, N., Meininger, G., Girman, C. J., &amp; Yale, S. H. (2009). Reliability and feasibility of methods to quantitatively assess peripheral edema. <em>Clinical Medicine &amp; Research, 7</em>(1–2), 21–31. ' + link(D + "10.3121/cmr.2009.819"),
 'Brodsky, M. B., Suiter, D. M., González-Fernández, M., Michtalik, H. J., Frymark, T. B., Venediktov, R., &amp; Schooling, T. (2016). Screening accuracy for aspiration using bedside water swallow tests: A systematic review and meta-analysis. <em>Chest, 150</em>(1), 148–163. ' + link(D + "10.1016/j.chest.2016.03.059"),
 'Çalış, A. S., Kaya, E., Mehmetaj, L., Yılmaz, B., Demir, E. N., Öztuna, D., Üstüner, E., Açar, H. İ., Tokgöz, S., Akkoca, M., &amp; Kuzu, M. A. (2019). Abdominal palpation and percussion maneuvers do not affect bowel sounds. <em>Turkish Journal of Surgery, 35</em>(4), 309–313. ' + link(D + "10.5578/turkjsurg.4291"),
 'Canadian Coalition for Seniors\' Mental Health. (2006). <em>National guidelines for seniors\' mental health: The assessment and treatment of delirium</em>. ' + link("https://baycrest.echoontario.ca/wp-content/uploads/2021/03/National-Guidelines-for-Seniors-Mental-Health_Delirium-2006.pdf"),
 'Canadian Coalition for Seniors\' Mental Health. (2024). <em>Delirium: Assessment and treatment of older adults</em> [Pocket card]. ' + link("https://ccsmh.ca/wp-content/uploads/2024/02/CCSMH-Delirium-Pocket-Card.pdf"),
 'Canadian Red Cross. (2025). <em>First aid &amp; CPR</em> [Learner guide]. ' + link("https://cdn.redcross.ca/prodmedia/crc/azure/documents/first-aid-program-2025/fa_cpr_learner_guide_en.pdf"),
 ref("rn"), ref("scope"), ref("rpn"), ref("consent"), ref("documentation"),
 'Cook, N., Trout, R., Waterhouse, C., Braine, M., Barrett, C., Brennan, P., Teasdale, G., Hansen, O. A., Caponnetto, V., Santana, P. R. C., Küçükakgün, H., Lynch, C., Shepherd, A., Tulek, Z., &amp; Wahl, Z. (2025). The Glasgow Coma Scale: An international standard for education and practice with adults. <em>British Journal of Neuroscience Nursing, 21</em>(Suppl. 1c), S1–S36. ' + link(D + "10.12968/bjnn.2025.21.Sup1c.S1"),
 'Ernstmeyer, K., &amp; Christman, E. (Eds.). (2023). <em>Nursing skills</em> (2nd ed.). Open RN. ' + link("https://wtcs.pressbooks.pub/nursingskills/"),
 'Felder, S., Margel, D., Murrell, Z., &amp; Fleshner, P. (2014). Usefulness of bowel sound auscultation: A prospective evaluation. <em>Journal of Surgical Education, 71</em>(5), 768–773. ' + link(D + "10.1016/j.jsurg.2014.02.003"),
 'Fernando, S. M., Tran, A., Cheng, W., Rochwerg, B., Strauss, S. A., Mutter, E., McIsaac, D. I., Kyeremanteng, K., Kubelik, D., Jetty, P., Nagpal, S. K., Thiruganasambandamoorthy, V., Roberts, D. J., &amp; Perry, J. J. (2022). Accuracy of presenting symptoms, physical examination, and imaging for diagnosis of ruptured abdominal aortic aneurysm: Systematic review and meta-analysis. <em>Academic Emergency Medicine, 29</em>(4), 486–496. ' + link(D + "10.1111/acem.14475"),
 'Global Initiative for Asthma. (2026). <em>Asthma management and prevention for adults, adolescents and children 6–11 years: A summary guide for healthcare providers</em>. ' + link("https://ginasthma.org/wp-content/uploads/2026/07/GINA-Summary-Guide-2026-WEB-WMS.pdf"),
 'Goodacre, S., Sutton, A. J., &amp; Sampson, F. C. (2005). Meta-analysis: The value of clinical assessment in the diagnosis of deep venous thrombosis. <em>Annals of Internal Medicine, 143</em>(2), 129–139. ' + link(D + "10.7326/0003-4819-143-2-200507190-00012"),
 'Guidelines and Protocols Advisory Committee. (2024). <em>Venous thromboembolism: Diagnosis and management</em>. Government of British Columbia. ' + link("https://www2.gov.bc.ca/assets/gov/health/practitioner-pro/bc-guidelines/vte-guideline.pdf"),
 'Health Canada. (2022). <em>Pulse oximeters: For health care providers</em>. Government of Canada. ' + link("https://www.canada.ca/en/health-canada/services/drugs-medical-devices/pulse-oximeters/health-care-providers.html"),
 ref("hcca"),
 'Heart and Stroke Foundation of Canada. (2020). <em>Taking action for optimal community and long-term stroke care (TACLS): Swallowing and nutrition</em> [Slides]. ' + link("https://www.strokebestpractices.ca/resources/professional-resources/tacls"),
 'Heart and Stroke Foundation of Canada. (2022). <em>Canadian stroke best practice recommendations: Acute stroke management</em> (7th ed., update 2022, with a 2025 interim update on thrombectomy). ' + link("https://www.strokebestpractices.ca/recommendations/acute-stroke-management"),
 'Inouye, S. K., van Dyck, C. H., Alessi, C. A., Balkin, S., Siegal, A. P., &amp; Horwitz, R. I. (1990). Clarifying confusion: The Confusion Assessment Method. <em>Annals of Internal Medicine, 113</em>(12), 941–948. ' + link(D + "10.7326/0003-4819-113-12-941"),
 'Lapum, J., &amp; Hughes, M. (2024). <em>Introduction to health assessment for the nursing professional</em> (Canadian ed.). Toronto Metropolitan University Pressbooks. ' + link("https://pressbooks.library.torontomu.ca/assessmentnursingmain/"),
 'Lederle, F. A., &amp; Simel, D. L. (1999). Does this patient have abdominal aortic aneurysm? <em>JAMA, 281</em>(1), 77–82. ' + link(D + "10.1001/jama.281.1.77"),
 'MacLullich, A. (2026). <em>4AT delirium detection test: Complete clinical user guide</em>. The 4AT. ' + link("https://www.the4at.com/userguide"),
 'Massey, R. L. (2012). Return of bowel sounds indicating an end of postoperative ileus: Is it time to cease this long-standing nursing tradition? <em>MEDSURG Nursing, 21</em>(3), 146–150.',
 'Melbye, H., Garcia-Marcos, L., Brand, P., Everard, M., Priftis, K., &amp; Pasterkamp, H. (2016). Wheezes, crackles and rhonchi: Simplifying description of lung sounds increases the agreement on their classification: A study of 12 physicians\' classification of lung sounds from video recordings. <em>BMJ Open Respiratory Research, 3</em>(1), Article e000136. ' + link(D + "10.1136/bmjresp-2016-000136"),
 'Napolitani, M., Bezzini, D., Moirano, F., Bedogni, C., &amp; Messina, G. (2020). Methods of disinfecting stethoscopes: Systematic review. <em>International Journal of Environmental Research and Public Health, 17</em>(6), Article 1856. ' + link(D + "10.3390/ijerph17061856"),
 'National Institute for Health and Care Excellence. (2023a). <em>Delirium: Prevention, diagnosis and management in hospital and long-term care</em> (Clinical guideline CG103, updated January 2023). ' + link("https://www.nice.org.uk/guidance/cg103"),
 'National Institute for Health and Care Excellence. (2023b). <em>Head injury: Assessment and early management</em> (NICE guideline NG232). ' + link("https://www.nice.org.uk/guidance/ng232"),
 'National Pressure Injury Advisory Panel, European Pressure Ulcer Advisory Panel, &amp; Pan Pacific Pressure Injury Alliance. (2026). <em>Prevention and treatment of pressure ulcers/injuries: Clinical practice guideline. The international guideline</em> (4th ed.; E. Haesler, Ed.). ' + link("https://internationalguideline.com"),
 'NSW Agency for Clinical Innovation. (2026). <em>Neurovascular assessment: Clinical practice guide</em>. ' + link("https://aci.health.nsw.gov.au/__data/assets/pdf_file/0004/458185/ACI-MSK-Neurovascular-assessment.pdf"),
 'Olinic, D.-M., Stanek, A., Tătaru, D.-A., Homorodean, C., &amp; Olinic, M. (2019). Acute limb ischemia: An update on diagnosis and management. <em>Journal of Clinical Medicine, 8</em>(8), Article 1215. ' + link(D + "10.3390/jcm8081215"),
 'Ouyang, M., Boaden, E., Arima, H., Lavados, P. M., Billot, L., Hackett, M. L., Olavarría, V. V., Muñoz-Venturelli, P., Song, L., Rogers, K., Middleton, S., Pontes-Neto, O. M., Lee, T.-H., Watkins, C., Robinson, T., &amp; Anderson, C. S. (2020). Dysphagia screening and risks of pneumonia and adverse outcomes after acute stroke: An international multicenter study. <em>International Journal of Stroke, 15</em>(2), 206–215. ' + link(D + "10.1177/1747493019858778"),
 'Papadopoulos, L. (2026). Wound assessment in individuals with darker skin tones: Introducing a new resource. <em>Wound Care Canada, 24</em>(1), 80–82. ' + link(D + "10.56885/132092nrrolz"),
 'Pasterkamp, H., Brand, P. L. P., Everard, M., Garcia-Marcos, L., Melbye, H., &amp; Priftis, K. N. (2016). Towards the standardisation of lung sound nomenclature. <em>European Respiratory Journal, 47</em>(3), 724–732. ' + link(D + "10.1183/13993003.01132-2015"),
 'Pennisi, L., &amp; Costa, A. (2026). Signe de Homans : utile ou obsolète ? [Homans\' sign: Useful or obsolete?]. <em>Revue Médicale Suisse, 22</em>(985), 1944–1946. ' + link(D + "10.53738/REVMED.2026.22.985.49574"),
 'Polfer, E. M., Zimmerman, R. M., Tefera, E., Katz, R. D., Higgins, J. P., &amp; Means, K. R., Jr. (2018). The effect of skin pigmentation on determination of limb ischemia. <em>The Journal of Hand Surgery, 43</em>(1), 24–32.e1. ' + link(D + "10.1016/j.jhsa.2017.09.002"),
 'Royal College of Physicians. (2017). <em>National Early Warning Score (NEWS) 2: Standardising the assessment of acute-illness severity in the NHS</em> (Updated report of a working party). ' + link("https://www.rcp.ac.uk/resources/national-early-warning-score-news-2/"),
 'Sartelli, M., Chichom-Mefire, A., Labricciosa, F. M., Hardcastle, T., Abu-Zidan, F. M., Adesunkanmi, A. K., Ansaloni, L., Bala, M., Balogh, Z. J., Beltrán, M. A., Ben-Ishay, O., Biffl, W. L., Birindelli, A., Cainzos, M. A., Catalini, G., Ceresoli, M., Che Jusoh, A., Chiara, O., Coccolini, F., . . . Catena, F. (2017). The management of intra-abdominal infections from a global perspective: 2017 WSES guidelines for management of intra-abdominal infections. <em>World Journal of Emergency Surgery, 12</em>, Article 29. ' + link(D + "10.1186/s13017-017-0141-6"),
 'Schriger, D. L., &amp; Baraff, L. (1988). Defining normal capillary refill: Variation with age, sex, and temperature. <em>Annals of Emergency Medicine, 17</em>(9), 932–935. ' + link(D + "10.1016/S0196-0644(88)80675-9"),
 'Sneed, N. V., &amp; Hollerbach, A. D. (1992). Accuracy of heart rate assessment in atrial fibrillation. <em>Heart &amp; Lung, 21</em>(5), 427–433.',
 'Sutham, K., Na-Nan, S., Paiboonsithiwong, S., Chaksuwat, P., &amp; Tongsong, T. (2020). Leg massage during pregnancy with unrecognized deep vein thrombosis could be life threatening: A case report. <em>BMC Pregnancy and Childbirth, 20</em>(1), Article 237. ' + link(D + "10.1186/s12884-020-02924-w"),
 'Taylor, R. M., Sullivan, M. P., &amp; Mehta, S. (2012). Acute compartment syndrome: Obtaining diagnosis, providing treatment, and minimizing medicolegal risk. <em>Current Reviews in Musculoskeletal Medicine, 5</em>(3), 206–213. ' + link(D + "10.1007/s12178-012-9126-y"),
 'Teasdale, G. (2015). <em>Glasgow Coma Scale: Do it this way</em> [Assessment aid]. Institute of Neurological Sciences, NHS Greater Glasgow and Clyde. ' + link("https://www.glasgowcomascale.org/downloads/GCS-Assessment-Aid-English.pdf"),
 'Teasdale, G., Allan, D., Brennan, P., McElhinney, E., &amp; Mackinnon, L. (2014). Forty years on: Updating the Glasgow Coma Scale. <em>Nursing Times, 110</em>(42), 12–16.',
 'Tieges, Z., MacLullich, A. M. J., Anand, A., Brookes, C., Cassarino, M., O\'Connor, M., Ryan, D., Saller, T., Arora, R. C., Chang, Y., Agarwal, K., Taffet, G., Quinn, T., Shenkin, S. D., &amp; Galvin, R. (2021). Diagnostic accuracy of the 4AT for delirium detection in older adults: Systematic review and meta-analysis. <em>Age and Ageing, 50</em>(3), 733–743. ' + link(D + "10.1093/ageing/afaa224"),
 'Ulmer, T. (2002). The clinical diagnosis of compartment syndrome of the lower leg: Are clinical findings predictive of the disorder? <em>Journal of Orthopaedic Trauma, 16</em>(8), 572–577. ' + link(D + "10.1097/00005131-200209000-00006"),
 'Wei, L. A., Fearing, M. A., Sternberg, E. J., &amp; Inouye, S. K. (2008). The Confusion Assessment Method: A systematic review of current usage. <em>Journal of the American Geriatrics Society, 56</em>(5), 823–830. ' + link(D + "10.1111/j.1532-5415.2008.01674.x"),
]

ABOUT = about(6, "Physical assessment techniques", 13)
