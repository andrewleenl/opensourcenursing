from common import ref, about, link

SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Ask first, and believe the answer.</strong> Self-report is the best information there is. Observation scales are for clients who cannot report.</li>
<li><strong>Pulse and blood pressure do not prove or rule out pain.</strong></li>
<li><strong>Score pain at rest and with movement,</strong> set a goal tied to activity, act, and check again with the same scale.</li>
<li><strong>Bias is a safety problem.</strong> Indigenous and Black clients, and people who use substances, are often undertreated. Use the same steps for everyone.</li>
<li><strong>Heat:</strong> screen, test sensation, cover it, look within 5 minutes, and take it off at 20. No microwave. Never lie on it.</li>
<li><strong>Cold:</strong> cloth under it, 20 minutes at most, and off for at least twice as long. No elastic wrap.</li>
<li><strong>Comfort measures go with medication, not in place of it.</strong></li>
<li><strong>Count breaths for one minute before you wake the client.</strong> Then check sedation.</li>
<li><strong>Sedation comes before slow breathing.</strong> If the client cannot stay awake to talk, give no more opioid, stay, and call.</li>
<li><strong>A good saturation on extra oxygen does not prove good breathing.</strong></li>
<li><strong>Only the client presses the PCA button.</strong></li>
<li><strong>Hard to wake, or fewer than 8 breaths a minute, is an emergency.</strong> Your agency's limits may be higher. Know them.</li>
</ol>
'''

CASE = '''
<p class="case-intro">This case follows one client through the first 2 days after surgery in an Ontario hospital. Work through the stages in order, and answer each stage's question using only what is known at that point.</p>
<h3 class="stage">Stage 1 · 1600, back from surgery</h3>
<p>Abena Owusu, 46, is a Black woman who had open bowel surgery this morning. She has a hydromorphone PCA. She lies very still and speaks quietly. She tells Tala Bautista, RN, that her pain is 8 out of 10 when she breathes in. Her pulse is 76 and her blood pressure is 124/76. She is wide awake, with 18 breaths a minute. Another nurse says at the desk, "With vitals like that? She can't be an 8."</p>
<div class="qslot" data-qids="q1"></div>
<h3 class="stage">Stage 2 · 1800, a better plan</h3>
<p>Ms. Owusu did not know that she could press the button before moving. Tala teaches her, and the prescriber adds regular acetaminophen. Her pain is now 3 at rest, but still 6 when she coughs. Her goal is 4, so that she can cough and sit in the chair.</p>
<div class="qslot" data-qids="q2"></div>
<h3 class="stage">Stage 3 · 2100, a visitor helps</h3>
<p>Ms. Owusu is asleep. Her breathing is regular, at 14 breaths a minute. Her sister is beside the bed, holding the PCA button. "She was frowning in her sleep," she says, "so I pressed it a few times for her."</p>
<div class="qslot" data-qids="q3"></div>
<h3 class="stage">Stage 4 · 0200, the night check</h3>
<p>At midnight she was started on 2 L/min of oxygen by nasal cannula. The night nurse, Dev Nair, RN, stands at the bedside and counts 9 shallow breaths in a minute, with snoring and pauses. Her saturation is 96%. When he says her name and touches her shoulder, she opens her eyes, starts a sentence, and falls asleep before she finishes it.</p>
<div class="qslot" data-qids="q4"></div>
<h3 class="stage">Stage 5 · Day 2, 1400, a sore back</h3>
<p>Ms. Owusu recovered without naloxone. The PCA has been stopped, and she takes pills for pain. She is alert, and her incision is clean, with staples. She has a dull ache across her lower back from lying in bed. She has no numbness. Her order set allows warm packs to the back. Nolan Pratt, RPN, plans the treatment.</p>
<div class="qslot" data-qids="q5"></div>
'''

Q = [
 dict(id="q1", n=1, tag="Core", level="Analyzing", skill=["7.1"], multi=False,
  stem="What is the best response to the other nurse's comment?",
  opts=["\"Let's repeat her vital signs in an hour, and act if they rise.\"",
        "\"Lying so still tells me that her pain is nearer to a 4.\"",
        "\"She rates it 8 and is fully awake. I will treat it now.\"",
        "\"Some people score high. I will chart it as a 5 for now.\""],
  ans=["c"],
  rat="<strong>C is correct.</strong> Her report is the best information there is (Raja et al., 2020). Pain scores show no useful link to heart rate or blood pressure (Lord &amp; Woollard, 2011). She is awake and breathing well, so it is safe to act. <strong>A</strong> is incorrect: it delays treatment while waiting for a sign that may never come. <strong>B</strong> is incorrect: lying very still can be a sign of severe abdominal pain, and a nurse does not replace the client's score. <strong>D</strong> is incorrect: it changes what the client said. Black patients are more likely to have pain undertreated (Lee, P., et al., 2019), so this comment needs an answer."),
 dict(id="q2", n=2, tag="Core", level="Applying", skill=["7.4", "7.5"], multi=True,
  stem="Which actions fit the plan to reach her goal of 4 with coughing? Select all that apply.",
  opts=["Remind her to press the button 5 to 10 minutes before she coughs or gets up",
        "Show her how to hold a pillow over the incision, so that coughing hurts less",
        "Ask her to use slow breathing and music in place of the PCA from now on",
        "Offer music that she chooses while she rests",
        "Score her pain only at rest, because that score is already below her goal",
        "Raise the head of the bed and bend her knees slightly, to ease the pull on the incision"],
  ans=["a", "b", "d", "f"],
  rat="<strong>A, B, D and F are correct.</strong> <strong>A:</strong> a dose before a painful activity has time to work (Hospital for Sick Children, 2025). <strong>B</strong> and <strong>F:</strong> supporting the incision and easing the pull on it make coughing hurt less. <strong>D:</strong> music lowers pain after surgery (Hole et al., 2015). <strong>C</strong> is incorrect: comfort measures are used with medication, not in place of it. <strong>E</strong> is incorrect: it is the pain with coughing that stops her from clearing her lungs."),
 dict(id="q3", n=3, tag="Core", level="Applying", skill=["7.5"], multi=False,
  stem="What should the nurse do first?",
  opts=["Ask the sister to press only when Ms. Owusu frowns or moans",
        "Take back the button, and check sedation and breathing",
        "Let her sleep, and look in again at the next hourly round",
        "Phone the prescriber for a longer lockout time"],
  ans=["b"],
  rat="<strong>B is correct.</strong> She has had doses that she did not ask for, so the first step is to find out how sedated she is. Taking the button back stops more doses. Then teach the sister, kindly, why only the client presses, and tell the prescriber. <strong>A</strong> is incorrect: people have died when family pressed for them (Institute for Safe Medication Practices, 2017). <strong>C</strong> is incorrect: sedation can deepen before the breathing rate falls (Vila et al., 2005). <strong>D</strong> is incorrect: it does not deal with the doses she has had, or with the cause."),
 dict(id="q4", n=4, tag="RN", level="Analyzing", skill=["7.5"], multi=False,
  stem="What should Dev do now?",
  opts=["Stop the PCA, stay to keep her awake, and call for help",
        "Raise the oxygen to 4 L/min, and recheck in 30 minutes",
        "Chart the saturation as normal, and let her sleep",
        "Wake her fully, and leave when the rate is above 12"],
  ans=["a"],
  rat="<strong>A is correct.</strong> She cannot stay awake to finish a sentence, and is breathing slowly, with pauses. The opioid must stop, and she must not be left alone (Fazio &amp; Firestone, 2020). If she becomes hard to wake, or falls below 8 breaths a minute, it is a full emergency. <strong>B</strong> is incorrect: more oxygen would hide the problem, and the opioid would go on. <strong>C</strong> is incorrect: on extra oxygen the saturation can stay normal while breathing is too shallow (Fu et al., 2004). <strong>D</strong> is incorrect: waking her speeds up her breathing for a moment, but she falls back when he leaves (ISMP Canada, 2006)."),
 dict(id="q5", n=5, tag="Core", level="Applying", skill=["7.2"], multi=False,
  stem="Which plan for the warm pack is safest?",
  opts=["Heat it in the microwave for 1 minute, and cover it",
        "Place it under her back, with her weight holding it in place",
        "Cover it, and leave it on until it cools to room temperature",
        "Cover it, lay it on top, and look at the skin by 5 minutes"],
  ans=["d"],
  rat="<strong>D is correct.</strong> A covered pack on top of the client, with an early skin check, removed at 20 minutes, is the safe way (WA Country Health Service, 2026; Houghton et al., 2010). <strong>A</strong> is incorrect: a microwave gives a temperature that you cannot know. <strong>B</strong> is incorrect: lying on the pack squeezes the blood vessels shut and traps heat. <strong>C</strong> is incorrect: covered packs can burn too, and 20 minutes is the limit. Staples in her abdomen do not rule out heat on her back."),
 dict(id="p1", n=1, tag="Core", level="Applying", skill=["7.1"], multi=False,
  stem="A client, 84, has advanced dementia and does not answer questions. He groans and stiffens when he is turned. Which assessment should the nurse use?",
  opts=["A number from 0 to 10, chosen by his daughter",
        "The PAINAD scale, at rest and while he is turned",
        "His pulse and blood pressure, before and after turning",
        "A faces scale, with the nurse matching his face to a picture"],
  ans=["b"],
  rat="<strong>B is correct.</strong> PAINAD was made for people with advanced dementia who cannot report (Warden et al., 2003). Watching during care shows pain that is hidden at rest. <strong>A</strong> is incorrect: his daughter can say what is usual for him, but cannot feel his pain. <strong>C</strong> is incorrect: vital signs are not a measure of pain (Arbour &amp; Gélinas, 2010). <strong>D</strong> is incorrect: a faces scale is a self-report scale. The client chooses the face."),
 dict(id="p2", n=2, tag="Core", level="Analyzing", skill=["7.2"], multi=False,
  stem="Four clients ask for a warm pack. All have intact skin. For which client is it safe to go ahead?",
  opts=["A client with an ankle that was sprained this morning, and is hot and swollen",
        "A client with diabetes and cold feet, who cannot tell sharp from dull there",
        "A client with a sore shoulder, who wears a fentanyl patch on that shoulder",
        "A client with back muscle ache, normal sensation and an old hip replacement"],
  ans=["d"],
  rat="<strong>D is correct.</strong> This client can feel and report heat. Intact skin over a deep implant, such as a hip replacement, is not a reason to avoid a warm pack (Houghton et al., 2010). <strong>A</strong> is incorrect: heat adds to swelling in a new injury. <strong>B</strong> is incorrect: numb feet, perhaps with poor blood flow, can burn without warning. <strong>C</strong> is incorrect: heat makes the patch release more drug, and can cause an overdose (ISMP Canada, 2012)."),
 dict(id="p3", n=3, tag="Core", level="Applying", skill=["7.3"], multi=False,
  stem="A client has had a covered cold pack on the knee for 10 minutes. The skin under it is now very pale and waxy, and the client feels nothing there. What should the nurse do?",
  opts=["Remove the pack, let the skin warm, report it",
        "Finish the 20 minutes, and chart the numbness",
        "Add a second cloth, and look again in 10 minutes",
        "Swap it for a warm pack until the colour is back"],
  ans=["a"],
  rat="<strong>A is correct.</strong> Marked paleness can be an early sign of frostbite (Houghton et al., 2010). <strong>B</strong> is incorrect: some numbness is expected, but it also hides injury, so the colour decides. <strong>C</strong> is incorrect: it leaves the cold on injured skin. <strong>D</strong> is incorrect: numb skin cannot warn of a burn."),
 dict(id="p4", n=4, tag="Core", level="Understanding", skill=["7.5"], multi=True,
  stem="A client is receiving an opioid after surgery. Which findings mean that the nurse should give no more opioid and call for help? Select all that apply.",
  opts=["Falls asleep in the middle of a sentence", "Sleeping, with 14 quiet, regular breaths, and wakes to their name",
        "Pauses in breathing, with loud new snoring", "Saturation of 97% on 3 L/min of oxygen, with 7 breaths a minute",
        "Pain of 6 out of 10 with walking, in a client who is alert"],
  ans=["a", "c", "d"],
  rat="<strong>A, C and D are correct.</strong> <strong>A</strong> is the sedation level that calls for action before breathing fails. <strong>C</strong> suggests a blocked airway. <strong>D</strong> is an emergency: 7 breaths a minute is far too few, and the normal saturation is misleading because of the oxygen (Alberta Health Services, 2020; Fu et al., 2004). <strong>B</strong> is incorrect: this is normal sleep. <strong>E</strong> is incorrect: an alert client with pain needs treatment."),
 dict(id="p5", n=5, tag="RN", level="Evaluating", skill=["7.1", "7.5"], multi=False,
  stem="A client who takes methadone every day for opioid use disorder is in hospital with a broken leg. He is alert and rates his pain 9. The evening nurse reports, \"He got his methadone, so he is covered. He is just drug-seeking.\" What should the RN do?",
  opts=["Hold the next methadone dose, and ask for a different opioid",
        "Wait for signs of withdrawal, and then call the prescriber about them",
        "Ask for pain relief as well as methadone, and query the label",
        "Offer ice and music tonight, and raise it at morning rounds"],
  ans=["c"],
  rat="<strong>C is correct.</strong> Methadone treats his opioid use disorder. He still needs treatment for a new, painful injury, with doses matched to his tolerance. Clients in his position are at particular risk of undertreated pain (Alford et al., 2006; Kleinman &amp; Thakrar, 2023). The label is a judgment, not a finding. <strong>A</strong> is incorrect: stopping methadone risks withdrawal and more pain. <strong>B</strong> is incorrect: pain of 9 is reason enough to call. <strong>D</strong> is incorrect: comfort measures help, but alone they leave severe pain untreated for a night."),
 dict(id="n1", type="calc", tag="Core", level="Applying", skill=["7.5"],
  data="<div class=\"tbl\"><table><thead><tr><th scope=\"col\">Hydromorphone PCA, 1200 to 1600</th><th scope=\"col\">Reading</th></tr></thead><tbody><tr><th scope=\"row\">Dose for each successful press</th><td>0.2 mg</td></tr><tr><th scope=\"row\">Lockout</th><td>10 minutes</td></tr><tr><th scope=\"row\">Background infusion</th><td>None</td></tr><tr><th scope=\"row\">Presses (demands)</th><td>31</td></tr><tr><th scope=\"row\">Doses given</th><td>14</td></tr><tr><th scope=\"row\">Four-hour limit</th><td>6 mg</td></tr></tbody></table></div>",
  stem="How many milligrams of hydromorphone did the client receive in these 4 hours?",
  ans=["2.8"], unit="mg", tol=0,
  rat="<strong>2.8 mg.</strong> 14 doses × 0.2 mg = 2.8 mg. This is under the 4-hour limit of 6 mg. Count the doses given, not the presses: 31 × 0.2 = 6.2 mg is the common slip. Now think about the other 17 presses. They gave nothing, because of the lockout. So many extra presses mean that the pain may not be controlled, or that the client does not understand the button. Assess the pain and sedation, teach, and tell the prescriber (Hospital for Sick Children, 2025)."),
 dict(id="n2", type="matrix", tag="RN", level="Analyzing", skill=["7.5"],
  stem="An RN reviews five adults who are receiving opioids. Using the limits in this chapter, choose the right response to each finding.",
  rows=["Asleep, with 12 quiet, regular breaths a minute. Wakes to their name and stays awake",
        "Awake, but nods off in the middle of a sentence. 11 breaths a minute",
        "Opens the eyes only to a firm squeeze of the shoulder. 7 breaths a minute",
        "Alert, with 16 breaths a minute. Itchy, with mild nausea",
        "9 breaths a minute, with snoring and pauses. Wakes to voice, then drifts off. Saturation 97% on 2 L/min of oxygen"],
  cols=["Can continue, keep checking", "Stop the opioid, stay and call", "Emergency team now"], ans=[0, 1, 2, 0, 1],
  rat="<strong>1, can continue:</strong> this is normal sleep. <strong>2, stop, stay and call:</strong> the breathing rate is still above 10, but the client cannot stay awake, and sedation comes first (Vila et al., 2005; Jungquist et al., 2020). <strong>3, emergency team:</strong> hard to wake, with fewer than 8 breaths a minute. <strong>4, can continue:</strong> itching and nausea need treatment, and they are not signs of slow breathing. <strong>5, stop, stay and call:</strong> a rate below 10 with pauses. The good saturation does not help, because extra oxygen hides shallow breathing (Fu et al., 2004). If this client gets worse, or you cannot get help at once, call the emergency team."),
 dict(id="n3", type="order", tag="Core", level="Applying", skill=["7.5"],
  stem="A client on a PCA is asleep when the nurse comes in for the hourly check. Put these steps in the best order, from first to last.",
  opts=["Ask for a pain score, at rest and with a cough",
        "Say the client's name, and score the sedation",
        "Decide if the opioid can safely continue",
        "Count the breaths for a full minute, with no touch",
        "Chart breathing, sedation, oxygen, pain and PCA totals"],
  ans=["d", "b", "a", "c", "e"],
  rat="<strong>D, B, A, C, E.</strong> Count first, because waking the client speeds up the breathing and can hide the problem (ISMP Canada, 2006; Tarasova et al., 2024). Then wake the client and score sedation. A client has to be awake to give a pain score. Only with breathing, sedation and pain together can you decide if the opioid should go on. Chart them side by side, so that the trend shows. If the count or the sedation is not safe, stop there: give no more opioid, stay and call."),
 dict(id="n4", tag="Core", level="Analyzing", skill=["7.4", "7.2"], multi=True,
  stem="A client is waiting for a scan to look for a blood clot in the left calf. Her upper back is tense and sore. She had her pain medication 20 minutes ago. Which comfort measures are safe now? Select all that apply.",
  opts=["Music that she chooses", "Slow massage of both lower legs", "A warm pack on the left calf", "A pillow behind her back as she lies on her side", "Stroking the left foot with lotion"],
  ans=["a", "d"],
  rat="<strong>A and D are correct.</strong> Music (Hole et al., 2015) and support for the back do not touch the leg. They work beside her medication. <strong>B</strong> and <strong>E</strong> are incorrect: massage of a leg or foot with a clot can move the clot to the lungs (Behera et al., 2018; Sutham et al., 2020). <strong>C</strong> is incorrect: heat is not used over a known or suspected clot (Houghton et al., 2010). Wait for the result of the scan."),
 dict(id="n5", type="cloze", tag="Core", level="Applying", skill=["7.3"],
  data="<p>A client with a sprained ankle has normal feeling and good blood flow. A covered gel pack goes on at 1400.</p>",
  stem="Choose the best time for each blank.",
  text="The nurse looks at the skin by [[1]]. The pack comes off by [[2]] at the latest. If it comes off then, the next session starts no earlier than [[3]], and a start at about 1620 is better.",
  drops=[["1405", "1415", "1420"], ["1420", "1430", "1500"], ["1430", "1440", "1500"]],
  ans=[0, 0, 2],
  rat="<strong>1405, 1420 and 1500.</strong> The first look is within 5 minutes (WA Country Health Service, 2026). A session is 20 minutes at most. The time off must be at least twice the time on, so 40 minutes after 1420 is 1500. Two hours off is preferred, which gives 1620 (Houghton et al., 2010). Longer or closer sessions raise the risk of frostbite and nerve injury."),
 dict(id="n6", type="bowtie", tag="RN", level="Analyzing", skill=["7.1", "7.4"],
  data="<p><strong>Day 4 after bowel surgery, 1430.</strong> Pain was 3 this morning. It is now 8, and has spread over the whole abdomen. The abdomen is hard, and any movement hurts. Heart rate 118 (82 at 0800). Respirations 24. Blood pressure 104/62 mmHg (128/74 at 0800). Temperature 38.7 °C. He is alert. He took his regular acetaminophen at noon, and asks for a warm pack and his hydromorphone tablet.</p>",
  stem="Complete the diagram: the most likely problem, the two actions to take first, and the two things to follow most closely.",
  groups=[dict(label="Actions to take first", opts=["Apply the warm pack, and recheck in 1 hour", "Call the surgeon or the rapid response team", "Help him to walk in the hall", "Stay with him, and give nothing by mouth until he is seen", "Teach slow breathing, and dim the lights"], ans=["b", "d"]),
          dict(label="Most likely problem", opts=["Gas pain", "Opioid tolerance", "Leak where the bowel was joined", "Pulled muscle"], ans=["c"]),
          dict(label="What to follow most closely", opts=["Appetite at supper", "Blood pressure, pulse and breathing", "Skin under the tape", "Alertness and urine output", "Hours of sleep"], ans=["b", "d"])],
  rat="<strong>A leak where the bowel was joined.</strong> Pain that had been settling and then became sudden, severe and widespread is a warning of a complication after surgery, such as a leak or bleeding (NYSORA, 2026). The hard abdomen, fever, fast pulse and falling blood pressure fit with infection spreading in the abdomen. <strong>First actions:</strong> call for help now and stay. Give nothing by mouth, because he may need surgery. Ask for pain relief by another route: calling for help does not mean leaving the pain untreated. A warm pack, a walk or breathing exercises would delay the call. <strong>Follow</strong> the vital signs, alertness and urine output, because they show early shock. Gas, tolerance and a pulled muscle would not cause fever with a falling blood pressure."),
]
PRACTICE_QIDS = ["p1", "n6", "p2", "n5", "p3", "n4", "n3", "p4", "n1", "n2", "p5"]

TERMS = list({
 "Capnography": "A monitor that measures the carbon dioxide a person breathes out. It can show shallow breathing before the oxygen saturation falls.",
 "Chronic pain": "Pain that lasts or keeps coming back for more than 3 months.",
 "Comfort-function goal": "The level of pain that lets a client do what matters to them, such as coughing or walking.",
 "Demand dose": "The small dose that a PCA pump gives when the client presses the button.",
 "Erythema ab igne": "A net-like red or brown skin pattern caused by weeks or months of mild heat.",
 "FLACC": "A pain scale based on watching a child's face, legs, activity, cry and consolability.",
 "Lockout interval": "The time after a PCA dose when pressing the button gives no more medication.",
 "Naloxone": "A drug that reverses the effects of opioids. It can wear off before the opioid does.",
 "Numeric rating scale": "A pain scale on which the client picks a number from 0 (no pain) to 10 (worst pain you can imagine).",
 "Opioid-induced respiratory depression": "Breathing that is too slow or too shallow because of an opioid. Sedation usually comes first.",
 "Opioid-tolerant": "Needing higher doses for the same effect, because the body is used to regular opioids.",
 "PAINAD": "Pain Assessment in Advanced Dementia: a pain scale based on watching breathing, sounds, face, body language and consolability.",
 "Patient-controlled analgesia (PCA)": "A pump that lets the client give themselves small, limited doses of pain medication by pressing a button.",
 "PCA by proxy": "Pressing of the PCA button by someone who is not authorized, such as a visitor. It is dangerous.",
 "Referred pain": "Pain that is felt in a place away from its cause, such as arm pain from the heart.",
 "Self-report": "What the client says about their own pain. It is the first choice for assessment.",
 "Superficial heat": "Warmth applied to the skin, which heats only the skin and the tissue just under it.",
}.items())

def doi(d): return link("https://doi.org/" + d)
REFS = [
 'Aggarwal, A., Adie, S., Harris, I. A., &amp; Naylor, J. (2025). Cryotherapy following total knee replacement. <em>Cochrane Database of Systematic Reviews, 2025</em>(10), Article CD007911. ' + doi("10.1002/14651858.CD007911.pub4"),
 'Alberta Health Services. (2020). <em>PCA adult standard order set</em> (Form 21524). ' + link("https://www.albertahealthservices.ca/frm-21524Bond.pdf"),
 'Alford, D. P., Compton, P., &amp; Samet, J. H. (2006). Acute pain management for patients receiving maintenance methadone or buprenorphine therapy. <em>Annals of Internal Medicine, 144</em>(2), 127–134. ' + doi("10.7326/0003-4819-144-2-200601170-00010"),
 'Arbour, C., &amp; Gélinas, C. (2010). Are vital signs valid indicators for the assessment of pain in postoperative cardiac surgery ICU adults? <em>Intensive and Critical Care Nursing, 26</em>(2), 83–90. ' + doi("10.1016/j.iccn.2009.11.003"),
 'Behera, C., Devassy, S., Mridha, A. R., Chauhan, M., &amp; Gupta, S. K. (2018). Leg massage by mother resulting in fatal pulmonary thromboembolism. <em>Medico-Legal Journal, 86</em>(3), 146–150. ' + doi("10.1177/0025817217706645"),
 'Birnie, K. A., Noel, M., Chambers, C. T., Uman, L. S., &amp; Parker, J. A. (2018). Psychological interventions for needle-related procedural pain and distress in children and adolescents. <em>Cochrane Database of Systematic Reviews, 2018</em>(10), Article CD005179. ' + doi("10.1002/14651858.CD005179.pub4"),
 'Braun, C., Bailey, L., Flores, D., Buchanan, C., &amp; Nizum, N. (2025). Registered Nurses\' Association of Ontario\'s (RNAO) best practice guideline on pain. <em>Pain Management Nursing, 26</em>(6), 640–646. ' + doi("10.1016/j.pmn.2025.07.017"),
 'British Orthopaedic Association. (2025). <em>Diagnosis and management of compartment syndrome of the extremities</em> [BOA standard, updated July 2025]. ' + link("https://www.boa.ac.uk/resource/boast-10-pdf.html"),
 'Canadian Pain Task Force. (2021). <em>An action plan for pain in Canada</em>. Health Canada. ' + link("https://www.canada.ca/en/health-canada/corporate/about-health-canada/public-engagement/external-advisory-bodies/canadian-pain-task-force/report-2021.html"),
 'Cleland, H., &amp; Wasiak, J. (2007). <em>Too hot for comfort</em>. PSNet, Agency for Healthcare Research and Quality. ' + link("https://psnet.ahrq.gov/web-mm/too-hot-comfort"),
 ref("rn"), ref("scope"), ref("rpn"),
 ref("medication"), ref("documentation"),
 'Czarnecki, M., Cooney, M. F., &amp; Wuhrman, E. (2024). ASPMN position statement: Authorized agent controlled analgesia. <em>Pain Management Nursing, 25</em>(3), 209–210. ' + doi("10.1016/j.pmn.2024.03.016"),
 'Ernstmeyer, K., &amp; Christman, E. (Eds.). (2024). Pain assessment methods. In <em>Nursing fundamentals</em> (2nd ed.). WisTech Open. ' + link("https://wtcs.pressbooks.pub/nursingfundamentals/chapter/11-3-pain-assessment-methods/"),
 'Farrar, J. T., Young, J. P., LaMoreaux, L., Werth, J. L., &amp; Poole, M. R. (2001). Clinical importance of changes in chronic pain intensity measured on an 11-point numerical pain rating scale. <em>Pain, 94</em>(2), 149–158. ' + doi("10.1016/S0304-3959(01)00349-9"),
 'Fazio, S., &amp; Firestone, R. (2020). <em>Fatal patient-controlled analgesia (PCA) opioid-induced respiratory depression</em>. PSNet, Agency for Healthcare Research and Quality. ' + link("https://psnet.ahrq.gov/web-mm/fatal-patient-controlled-analgesia-pca-opioid-induced-respiratory-depression"),
 'French, S. D., Cameron, M., Walker, B. F., Reggars, J. W., &amp; Esterman, A. J. (2006). Superficial heat or cold for low back pain. <em>Cochrane Database of Systematic Reviews, 2006</em>(1), Article CD004750. ' + doi("10.1002/14651858.CD004750.pub2"),
 'Fu, E. S., Downs, J. B., Schweiger, J. W., Miguel, R. V., &amp; Smith, R. A. (2004). Supplemental oxygen impairs detection of hypoventilation by pulse oximetry. <em>Chest, 126</em>(5), 1552–1558. ' + doi("10.1378/chest.126.5.1552"),
 'Harview, C. L., &amp; Krenitsky, A. (2023). Erythema ab igne: A clinical review. <em>Cutis, 111</em>(4), E33–E38. ' + doi("10.12788/cutis.0771"),
 'Health Canada. (2019). <em>Opioid medicines: Part B: Opioid patient information handout</em>. ' + link("https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/applications-submissions/policies/warning-sticker-opioid-patient-information-handout/information-handout.html"),
 'Health Canada. (2022). <em>Pulse oximeters: For health care providers</em>. ' + link("https://www.canada.ca/en/health-canada/services/drugs-medical-devices/pulse-oximeters/health-care-providers.html"),
 'Heart and Stroke Foundation of Canada. (n.d.). <em>Emergency signs</em>. Retrieved December 20, 2026, from ' + link("https://www.heartandstroke.ca/heart-disease/emergency-signs"),
 'Herr, K., Anderson, A. R., Arbour, C., Coyne, P. J., Ely, E., Gélinas, C., &amp; Manworren, R. C. B. (2024). Pain assessment in the patient unable to self-report: Clinical practice recommendations in support of the ASPMN 2024 position statement. <em>Pain Management Nursing, 25</em>(6), 551–568. ' + doi("10.1016/j.pmn.2024.09.010"),
 'Hicks, C. L., von Baeyer, C. L., Spafford, P. A., van Korlaar, I., &amp; Goodenough, B. (2001). The Faces Pain Scale-Revised: Toward a common metric in pediatric pain measurement. <em>Pain, 93</em>(2), 173–183. ' + doi("10.1016/S0304-3959(01)00314-1"),
 'Hjermstad, M. J., Fayers, P. M., Haugen, D. F., Caraceni, A., Hanks, G. W., Loge, J. H., Fainsinger, R., Aass, N., &amp; Kaasa, S. (2011). Studies comparing numerical rating scales, verbal rating scales, and visual analogue scales for assessment of pain intensity in adults: A systematic literature review. <em>Journal of Pain and Symptom Management, 41</em>(6), 1073–1093. ' + doi("10.1016/j.jpainsymman.2010.08.016"),
 'Hoffman, K. M., Trawalter, S., Axt, J. R., &amp; Oliver, M. N. (2016). Racial bias in pain assessment and treatment recommendations, and false beliefs about biological differences between blacks and whites. <em>Proceedings of the National Academy of Sciences, 113</em>(16), 4296–4301. ' + doi("10.1073/pnas.1516047113"),
 'Hole, J., Hirsch, M., Ball, E., &amp; Meads, C. (2015). Music as an aid for postoperative recovery in adults: A systematic review and meta-analysis. <em>The Lancet, 386</em>(10004), 1659–1671. ' + doi("10.1016/S0140-6736(15)60169-6"),
 'Hospital for Sick Children. (2022). <em>Monitoring requirements for patients receiving opioids</em> (Version 2). Posted by ChildKind International. ' + link("https://childkindinternational.org/wp-content/uploads/SickKids-Monitoring-requirements-for-patients-receiving-opioids.pdf"),
 'Hospital for Sick Children. (2025). <em>Care of patients receiving patient controlled analgesia PCA and nurse controlled analgesia NCA</em> (Version 4). ' + link("https://webfiles.sickkids.ca/files/cpg/CLINH145/Main%20Document.pdf"),
 'Houghton, P. E., Nussbaum, E. L., &amp; Hoens, A. M. (2010). Electrophysical agents: Contraindications and precautions: An evidence-based approach to clinical decision making in physical therapy. <em>Physiotherapy Canada, 62</em>(5), 1–80. ' + doi("10.3138/ptc.62.5"),
 'Institute for Safe Medication Practices. (2017). <em>Pain relief pumps: Don\'t push the button for patients</em>. ConsumerMedSafety.org. ' + link("https://consumermedsafety.org/safety-articles/pain-relief-pumps-dont-push-the-button-for-patients"),
 'Institute for Safe Medication Practices Canada. (2006). Shared learning: Hydromorphone. <em>ISMP Canada Safety Bulletin, 6</em>(9). ' + link("https://ismpcanada.ca/wp-content/uploads/ISMPCSB2006-09Hydromorphone.pdf"),
 'Institute for Safe Medication Practices Canada. (2012). <em>Take care with medicine patches!</em> SafeMedicationUse.ca. ' + link("https://www.safemedicationuse.ca/alerts/alerts_patches.html"),
 'Institute for Safe Medication Practices Canada. (2014). <em>Naloxone saves lives</em> (Ontario Critical Incident Learning, Issue 10). ' + link("https://www.ismp-canada.org/download/ocil/ISMPCONCIL2014-10_NaloxoneSavesLives.pdf"),
 'Institute for Safe Medication Practices Canada. (2024). <em>Canadian high-alert medication list</em>. ' + link("https://ismpcanada.ca/wp-content/uploads/ISMP-Canada-High-Alert-Med-List-2024-8x11-2pgs.pdf"),
 'Ju, W., Ren, L., Chen, J., &amp; Du, Y. (2019). Efficacy of relaxation therapy as an effective nursing intervention for post-operative pain relief in patients undergoing abdominal surgery: A systematic review and meta-analysis. <em>Experimental and Therapeutic Medicine, 18</em>(4), 2909–2916. ' + doi("10.3892/etm.2019.7915"),
 'Jungquist, C. R., Quinlan-Colwell, A., Vallerand, A., Carlisle, H. L., Cooney, M., Dempsey, S. J., Dunwoody, D., Maly, A., Meloche, K., Meyers, A., Sawyer, J., Singh, N., Sullivan, D., Watson, C., &amp; Polomano, R. C. (2020). American Society for Pain Management Nursing guidelines on monitoring for opioid-induced advancing sedation and respiratory depression: Revisions. <em>Pain Management Nursing, 21</em>(1), 7–25. ' + doi("10.1016/j.pmn.2019.06.007"),
 'Khanna, A. K., Bergese, S. D., Jungquist, C. R., Morimatsu, H., Uezono, S., Lee, S., Ti, L. K., Urman, R. D., McIntyre, R., Tornero, C., Dahan, A., Saager, L., Weingarten, T. N., Wittmann, M., Auckley, D., Brazzi, L., Le Guen, M., Soto, R., Schramm, F., . . . Overdyk, F. J. (2020). Prediction of opioid-induced respiratory depression on inpatient wards using continuous capnography and oximetry: An international prospective, observational trial. <em>Anesthesia &amp; Analgesia, 131</em>(4), 1012–1024. ' + doi("10.1213/ANE.0000000000004788"),
 'Kleinman, R. A., &amp; Thakrar, A. P. (2023). Using short-acting opioids to relieve opioid withdrawal in hospital. <em>Canadian Medical Association Journal, 195</em>(49), E1718–E1720. ' + doi("10.1503/cmaj.230968"),
 'Kukimoto, Y., Ooe, N., &amp; Ideguchi, N. (2017). The effects of massage therapy on pain and anxiety after surgery: A systematic review and meta-analysis. <em>Pain Management Nursing, 18</em>(6), 378–390. ' + doi("10.1016/j.pmn.2017.09.001"),
 'Latimer, M., Sylliboy, J. R., MacLeod, E., Rudderham, S., Francis, J., Hutt-MacLeod, D., Harman, K., &amp; Finley, G. A. (2018). Creating a safe space for First Nations youth to share their pain. <em>PAIN Reports, 3</em>(7), Article e682. ' + doi("10.1097/PR9.0000000000000682"),
 'Lee, L. A., Caplan, R. A., Stephens, L. S., Posner, K. L., Terman, G. W., Voepel-Lewis, T., &amp; Domino, K. B. (2015). Postoperative opioid-induced respiratory depression: A closed claims analysis. <em>Anesthesiology, 122</em>(3), 659–665. ' + doi("10.1097/ALN.0000000000000564"),
 'Lee, P., Le Saux, M., Siegel, R., Goyal, M., Chen, C., Ma, Y., &amp; Meltzer, A. C. (2019). Racial and ethnic disparities in the management of acute pain in US emergency departments: Meta-analysis and systematic review. <em>The American Journal of Emergency Medicine, 37</em>(9), 1770–1777. ' + doi("10.1016/j.ajem.2019.06.014"),
 'Lord, B., &amp; Woollard, M. (2011). The reliability of vital signs in estimating pain severity among adult patients treated by paramedics. <em>Emergency Medicine Journal, 28</em>(2), 147–150. ' + doi("10.1136/emj.2009.079384"),
 'Malviya, S., Voepel-Lewis, T., Burke, C., Merkel, S., &amp; Tait, A. R. (2006). The revised FLACC observational pain tool: Improved reliability and validity for pain assessment in children with cognitive impairment. <em>Pediatric Anesthesia, 16</em>(3), 258–265. ' + doi("10.1111/j.1460-9592.2005.01773.x"),
 'Martin, N. A., &amp; Falder, S. (2017). A review of the evidence for threshold of burn injury. <em>Burns, 43</em>(8), 1624–1639. ' + doi("10.1016/j.burns.2017.04.003"),
 'Merkel, S. I., Voepel-Lewis, T., Shayevitz, J. R., &amp; Malviya, S. (1997). The FLACC: A behavioral scale for scoring postoperative pain in young children. <em>Pediatric Nursing, 23</em>(3), 293–297. ' + link("https://pubmed.ncbi.nlm.nih.gov/9220806/"),
 'National Pressure Injury Advisory Panel, European Pressure Ulcer Advisory Panel, &amp; Pan Pacific Pressure Injury Alliance. (2026). <em>Prevention and treatment of pressure ulcers/injuries: Clinical practice guideline. The international guideline</em> (4th ed.; E. Haesler, Ed.). ' + link("https://internationalguideline.com"),
 'NHS Highland. (2025). <em>Patient controlled analgesia (PCA) (Guidelines)</em>. Right Decisions. ' + link("https://www.rightdecisions.scot.nhs.uk/tam-treatments-and-medicines-nhs-highland/adult-therapeutic-guidelines/acute-pain/patient-controlled-analgesia-pca-guidelines/"),
 'Nisbet, A. T., &amp; Mooney-Cotter, F. (2009). Comparison of selected sedation scales for reporting opioid-induced sedation assessment. <em>Pain Management Nursing, 10</em>(3), 154–164. ' + doi("10.1016/j.pmn.2009.03.001"),
 'NYSORA. (2026). <em>Postoperative pain management</em>. Retrieved December 20, 2026, from ' + link("https://www.nysora.com/anesthesia/postoperative-pain-management"),
 'Oxfordshire County Council. (2025). <em>Important safety notice: Risks associated with hot water bottles</em>. ' + link("https://letstalk.oxfordshire.gov.uk/provider-engagement/news_feed/important-safety-notice-risks-associated-with-hot-water-bottles"),
 'Raja, S. N., Carr, D. B., Cohen, M., Finnerup, N. B., Flor, H., Gibson, S., Keefe, F. J., Mogil, J. S., Ringkamp, M., Sluka, K. A., Song, X.-J., Stevens, B., Sullivan, M. D., Tutelman, P. R., Ushida, T., &amp; Vader, K. (2020). The revised International Association for the Study of Pain definition of pain: Concepts, challenges, and compromises. <em>Pain, 161</em>(9), 1976–1982. ' + doi("10.1097/j.pain.0000000000001939"),
 'Registered Nurses\' Association of Ontario. (2025, February 18). <em>New evidence-based recommendations for pain prevention, assessment and management</em> [News release]. ' + link("https://www.newswire.ca/news-releases/new-evidence-based-recommendations-for-pain-prevention-assessment-and-management-896326958.html"),
 'Sutham, K., Na-Nan, S., Paiboonsithiwong, S., Chaksuwat, P., &amp; Tongsong, T. (2020). Leg massage during pregnancy with unrecognized deep vein thrombosis could be life threatening: A case report. <em>BMC Pregnancy and Childbirth, 20</em>, Article 237. ' + doi("10.1186/s12884-020-02924-w"),
 'Tarasova, N., Asirvatham, U., Goetz, R. D., Rivera, M., Sprung, J., &amp; Weingarten, T. N. (2024). Evaluation of nursing approach to assessment of post-operative respiratory depression using a simulation model. <em>Journal of Perioperative Nursing, 37</em>(1), e23–e28. ' + doi("10.26550/2209-1092.1289"),
 'Trottier, E. D., Doré-Bergeron, M.-J., Chauvin-Kimoff, L., Baerg, K., &amp; Ali, S. (2019). Managing pain and distress in children undergoing brief diagnostic and therapeutic procedures. <em>Paediatrics &amp; Child Health, 24</em>(8), 509–521. Updated March 2025. ' + link("https://cps.ca/en/documents/position/managing-pain-and-distress"),
 'Turpel-Lafond, M. E. (2020). <em>In plain sight: Addressing Indigenous-specific racism and discrimination in B.C. health care: Summary report</em>. ' + link("https://www.islandhealth.ca/sites/default/files/news/documents/in-plain-sight-summary-report.pdf"),
 'Vila, H., Smith, R. A., Augustyniak, M. J., Nagi, P. A., Soto, R. G., Ross, T. W., Cantor, A. B., Strickland, J. M., &amp; Miguel, R. V. (2005). The efficacy and safety of pain management before and after implementation of hospital-wide pain management standards: Is patient safety compromised by treatment based solely on numerical pain ratings? <em>Anesthesia &amp; Analgesia, 101</em>(2), 474–480. ' + doi("10.1213/01.ANE.0000155970.45321.A8"),
 'WA Country Health Service. (2026). <em>Hot and cold gel pack application procedure</em> (Version 3.00). WACHS Great Southern, Albany Health Campus. ' + link("https://wacountry.health.wa.gov.au/~/media/WACHS/Documents/About-us/Policies/Hot-and-Cold-Gel-Pack-Application-Procedure---Albany-Hospital.PDF"),
 'Warden, V., Hurley, A. C., &amp; Volicer, L. (2003). Development and psychometric evaluation of the Pain Assessment in Advanced Dementia (PAINAD) scale. <em>Journal of the American Medical Directors Association, 4</em>(1), 9–15. ' + doi("10.1097/01.JAM.0000043422.31640.F7"),
]

ABOUT = about(7, "Pain assessment and comfort measures", 7)
