from common import ref, about, link


def doi(d):
    return link("https://doi.org/" + d)


def coch(y, issue, title, art):
    return f'{title} <em>Cochrane Database of Systematic Reviews, {y}</em>({issue}), Article {art}. ' + doi("10.1002/14651858." + art)


def cps(authors, year, title, kind, slug):
    return f'{authors} ({year}). <em>{title}</em> [{kind}]. Canadian Paediatric Society. ' + link("https://cps.ca/en/documents/position/" + slug)


SUMMARY = '''<h2 id="takeaways">Key takeaways</h2>
<ol class="takeaways">
<li><strong>Look first.</strong> Colour, breathing and behaviour tell you more about a child than any number. If you are worried, call, and then count.</li>
<li><strong>Newborn at rest:</strong> 30 to 60 breaths and about 100 to 160 heartbeats a minute, 36.5 to 37.5 °C in the armpit. Count both for a full 60 seconds.</li>
<li><strong>Skin-to-skin contact</strong> is the best warmer, as long as the face is in view and the parent is awake.</li>
<li><strong>Jaundice in the first 24 hours, green vomit, grunting, or a limp baby:</strong> call now. Never judge the level of jaundice by eye.</li>
<li><strong>Measure children with care:</strong> no clothes or diaper, lying length under 2 years, the widest head circle. One odd number means measure again. A pattern means act.</li>
<li><strong>Fundus:</strong> one hand above the pubic bone, every time. Empty the bladder. Rub only if it is soft.</li>
<li><strong>A pad that fills in 1 hour is an emergency.</strong> Weigh the blood: 1 g is about 1 mL. A rising pulse comes before a falling pressure.</li>
<li><strong>Latch:</strong> chest to chest, nose to nipple, mouth wide, chin first. Pain that goes on means try again. Diapers show the intake.</li>
<li><strong>Children's vital signs:</strong> quiet things first. Low blood pressure is a late sign. The arm decides the cuff.</li>
<li><strong>Children's doses:</strong> weight in kg, mg for each kg, daily limit, mL, then ask if it makes sense. Oral syringe, upright, into the cheek. Never call medicine candy.</li>
<li><strong>Bladder irrigation:</strong> saline by gravity, colour sets the rate. True urine = total emptied − saline in. <strong>No outflow: close the irrigation first.</strong></li>
<li><strong>In the last days of life,</strong> treat the discomfort, not the number. Turn for noisy breathing, keep the mouth moist, and keep talking to the client. If a client asks about MAID, listen, give facts, never persuade, and tell the prescriber the same day.</li>
<li><strong>After a death:</strong> pronounced? coroner? Trillium Gift of Life within 1 hour? Only then give care, with the family's wishes in the lead. If you are not sure, leave everything in place.</li></ol>'''

CASE = '''<p class="case-intro">Sagal Duale has just given birth to her third child, a boy named Ayaan. He was born at 39 weeks and weighed 3500 g. The birth was vaginal, and the measured blood loss was 350 mL. Sagal plans to breastfeed. Her daughter Hibo is 4. Her mother-in-law and her husband, Liban, are with her. Teresa Nowak, RN, is her nurse, and Owen Wabano, BScN student, is working with her.</p>

<h3 class="stage">Stage 1 · 1 hour after the birth</h3>
<p>Owen does the 1-hour check. Sagal is awake and says that she feels “a bit light”. Her pulse is 104, up from 84. Her blood pressure is 118/70. The fundus is soft, 3 fingers above the navel, and pushed to the right. Her pad was changed 25 minutes ago, and it is full.</p>
<div class="qslot" data-qids="q1"></div>

<h3 class="stage">Stage 2 · 2 hours after the birth</h3>
<p>The uterus is now firm and in the middle, and the total loss is 720 mL. Sagal is tired but stable, and Teresa stays close. Ayaan has been on Liban's bare chest while the team worked. He is pink and quiet. Owen counts 52 breaths in a full minute, uneven, with two pauses of about 5 seconds. There is no grunting. His heart rate is 134. His temperature in the armpit is 36.2 °C. His hat is damp, and the blanket has slipped to his waist.</p>
<div class="qslot" data-qids="q2"></div>

<h3 class="stage">Stage 3 · Day 2</h3>
<p>Ayaan's temperature came up to 36.9 °C in 30 minutes. Today, Sagal says that her nipples hurt through the whole feed. She is leaning over Ayaan, who is wrapped in a blanket on his back, with his head turned to the breast. His cheeks dimple when he sucks, and Owen hears clicking. The nipple comes out flat like a new lipstick.</p>
<div class="qslot" data-qids="q3"></div>

<h3 class="stage">Stage 4 · Day 4, a home visit</h3>
<p>The family went home yesterday. Ayaan weighs 3150 g today. He has had 2 wet diapers and 1 small green-brown stool in 24 hours. He falls asleep after a few sucks, and he must be woken for every feed. His skin is dark brown, and the visiting nurse is not sure about his colour. She presses on his gums, and they look yellow.</p>
<div class="qslot" data-qids="q4"></div>

<h3 class="stage">Stage 5 · Two weeks later, the clinic</h3>
<p>Ayaan's bilirubin was high but under the treatment line for his age in hours, and extra expressed milk got him past his birth weight by day 12. Now it is Hibo who is ill. She has a sore ear and a temperature of 38.7 °C, and she is drinking well. She weighs 16 kg. The order is acetaminophen 240 mg by mouth now. The clinic has children's liquid, 160 mg in 5 mL. Liban holds up a bottle from home: infant drops, 80 mg in 1 mL. “We gave her this one last night,” he says. “The same 7.5 mL as it says on your paper.”</p>
<div class="qslot" data-qids="q5"></div>
<p><strong>What happened next.</strong> The nurse told the provider, who called the poison centre at once. Hibo had been given 600 mg, or 37.5 mg/kg, as one dose, 12 hours before. The poison centre's advice was followed, and no harm was found. Liban went home with one syringe, marked in mL, one bottle of children's liquid, and a dose list for the fridge. At six weeks, Sagal told Teresa what she remembered best from the day of the birth: “You told me what you were doing the whole time.”</p>'''

Q = [
 dict(id="q1", tag="Core", level="Applying", multi=False, skill=["20.3"],
  stem="What should Owen do first?",
  opts=["Take the blood pressure again in 15 minutes",
        "Rub the fundus, support it from below, and call for help",
        "Walk her to the bathroom to pass urine, and then check again",
        "Change and weigh the pad, and report the total within the hour"],
  ans=["b"],
  rat="<strong>B is correct.</strong> A soft uterus and a pad that fills in 25 minutes are signs of a hemorrhage. Rubbing helps the uterus to squeeze, the lower hand supports it, and help is needed at once (Association of Ontario Midwives, 2024; Manitoba Health, 2019b). <strong>A</strong> is incorrect: a healthy client can lose 500 to 1000 mL before the pressure falls (London Health Sciences Centre, 2018). The rising pulse is the warning. <strong>C</strong> is incorrect as a first step: a full bladder is very likely, because the fundus is high and to one side, but a dizzy client who is bleeding can faint. Empty the bladder in bed while help arrives. <strong>D</strong> is incorrect: the pad must be weighed, but this report cannot wait an hour."),
 dict(id="q2", tag="Core", level="Analyzing", multi=False, skill=["20.1"],
  stem="Which action fits these findings best?",
  opts=["Take him to the nursery for oxygen and close watching",
        "Give him a warm bath, and dress him in two layers",
        "Dry him, put on a dry hat, cover both, and recheck in 30 minutes",
        "Take a rectal temperature to confirm the number"],
  ans=["c"],
  rat="<strong>C is correct.</strong> He is a little cold, and everything else is as expected. Skin-to-skin contact with a dry hat and blanket warms a baby well (Altit et al., 2024). A temperature that stays under 36.5 °C must be reported (Alberta Health Services, 2023). <strong>A</strong> is incorrect: 52 uneven breaths with pauses of a few seconds and no hard work is normal (Manitoba Health, 2019a). <strong>B</strong> is incorrect: a bath makes a baby colder, and waiting about 24 hours is advised (PHAC, 2024; Priyadarshi et al., 2022). <strong>D</strong> is incorrect: the armpit is the usual site for routine checks in newborns, and the rectal route needs an order."),
 dict(id="q3", tag="Core", level="Applying", multi=True, skill=["20.4"],
  stem="Which actions should Owen suggest? Select all that apply.",
  opts=["Slide a clean finger into the corner of Ayaan's mouth, and take him off",
        "Unwrap him, and turn his whole body to face hers",
        "Hold the back of his head, and press it firmly to the breast",
        "Wait for a wide mouth, and bring him in chin first",
        "Rest the nipples for 24 hours, with no feeding or expressing",
        "Once he is on, watch and listen for swallowing"],
  ans=["a", "b", "d", "f"],
  rat="<strong>A, B, D and F are correct.</strong> Pain through the whole feed, dimpled cheeks, clicking and a flat nipple all point to a shallow latch. Break the seal and begin again, with the baby unwrapped and chest to chest, a wide mouth, and the chin first. Then check that milk is moving (PHAC, 2019). <strong>C</strong> is incorrect: pressure on the head makes a baby arch and pull away. <strong>E</strong> is incorrect: fixing the latch treats the cause. A day without feeding or expressing lowers the supply and can lead to engorgement."),
 dict(id="q4", tag="Core", level="Analyzing", multi=False, skill=["20.2", "20.4", "20.1"],
  stem="What should the visiting nurse do?",
  opts=["Arrange a visit today, with a bilirubin test and feeding help",
        "Advise sunlight by the window, and visit again in 2 days",
        "Explain that a 10% loss is common, and weigh him in 3 days",
        "Advise a change from breast milk to formula from today"],
  ans=["a"],
  rat="<strong>A is correct.</strong> He has lost (3500 − 3150) ÷ 3500 = 10%. He has too few diapers for day 4, he is sleepy, and his gums look yellow. Each one matters, and together they need care the same day (Lemyre et al., 2018; Ng et al., 2025). <strong>B</strong> is incorrect: sunlight is not a safe treatment, and looking cannot show the level, above all in darker skin. <strong>C</strong> is incorrect: some healthy babies lose this much, but a baby who is sleepy with few diapers is not doing well, and 3 days is too long. <strong>D</strong> is incorrect: he may need extra milk, and expressed milk comes first. The choice to stop belongs to Sagal."),
 dict(id="q5", tag="Core", level="Analyzing", multi=False, skill=["20.6"],
  stem="Work out the dose that Liban gave last night. What did Hibo get?",
  opts=["120 mg, about half of the right dose for her weight",
        "240 mg, the same amount as in today's order",
        "600 mg, two and a half times the right dose",
        "1200 mg, about five times the right dose"],
  ans=["c"],
  rat="<strong>C is correct.</strong> 7.5 mL × 80 mg/mL = 600 mg. The right dose is 15 mg/kg × 16 kg = 240 mg (Trottier et al., 2022). Infant drops are stronger than children's liquid, so the same volume holds more medicine (ISMP Canada, 2022b). The nurse must ask when, how often, and what else was given, hold today's dose, and tell the provider right away. <strong>A</strong> is incorrect: it reads the label as 80 mg in 5 mL. <strong>B</strong> is incorrect: 7.5 mL holds 240 mg only in the children's liquid. <strong>D</strong> is incorrect: it reads the label as 160 mg in 1 mL."),
 dict(id="q6", type="order", tag="Core", level="Applying", skill=["20.5"],
  stem="A 15-month-old is asleep on her mother's chest. The nurse needs a full set of vital signs. Put these steps in the best order, from first to last.",
  opts=["Take the temperature in the armpit",
        "Count breaths for 60 seconds, without touching her",
        "Put on the cuff, and take the blood pressure",
        "Look at colour and effort of breathing from the door",
        "Listen to the apical heart rate for 60 seconds",
        "Wrap the oximeter sensor around a toe"],
  ans=["d", "b", "e", "f", "c", "a"],
  rat="<strong>D, B, E, F, C, A.</strong> Look first, and count breaths before you touch her. Then listen to the heart. Leave the things that upset a child for the end (Lapum et al., 2021). Crying raises the breathing rate, the heart rate and the blood pressure, and the numbers then no longer show how she is at rest. If the first look worries you, stop and call for help."),
 dict(id="q7", type="calc", tag="Core", level="Applying", skill=["20.7"],
  stem="From 0800 to 1200, 3600 mL of saline ran into a client's bladder. The nurse emptied 2000 mL and then 1950 mL from the drainage bag. What was the true urine output for these 4 hours?",
  ans=["350"], unit="mL", tol=0,
  rat="<strong>350 mL.</strong> Total emptied is 2000 + 1950 = 3950 mL. 3950 − 3600 = 350 mL in 4 hours (Agency for Clinical Innovation, 2026c). Common slips: 3950 mL still has the saline in it, and 1650 mL leaves out the first bag. If the answer is zero or less, fluid is staying in the bladder: stop the irrigation, and look for a block."),
 dict(id="q8", tag="RN", level="Analyzing", multi=False, skill=["20.7"],
  stem="Six hours after prostate surgery, a client with bladder irrigation says, “I'm bursting.” Nothing has drained for 10 minutes, and his lower belly is hard. What should the nurse do first?",
  opts=["Speed up the irrigation to push the clot out",
        "Close the clamp on the irrigation fluid",
        "Call the surgeon, and leave the fluid running",
        "Take out the catheter, and insert a new one"],
  ans=["b"],
  rat="<strong>B is correct.</strong> Fluid is going in, and none is coming out. Stopping the flow comes first. Then check for kinks, and call, because the surgery was in the last 72 hours (Agency for Clinical Innovation, 2026b, 2026c). <strong>A</strong> is incorrect: more fluid in a blocked bladder causes pain and can tear it. <strong>C</strong> is incorrect: the call comes next, but the fluid that runs in while you wait stretches the bladder more. <strong>D</strong> is incorrect: after prostate surgery, only the surgical team decides on a new catheter, because it can go through the healing tissue."),
 dict(id="q9", tag="Core", level="Applying", multi=True, skill=["20.8"],
  stem="A 71-year-old client with advanced cancer dies in a designated hospital, as expected. He fell and broke his hip on the unit 5 days ago. Which actions are correct before the coroner's office has answered? Select all that apply.",
  opts=["Wash him, and put on a clean gown for the family",
        "Take out the intravenous line and the urinary catheter",
        "Leave all tubes in place, and cover him with a clean sheet",
        "Explain to the family why the care has to wait",
        "Call Trillium Gift of Life Network within 1 hour"],
  ans=["c", "d", "e"],
  rat="<strong>C, D and E are correct.</strong> A death that may be linked to an accident must be reported, and nobody may change the body until the coroner says so (<em>Coroners Act</em>, ss. 10–11). Families cope better when they know why they are waiting. A designated hospital calls Trillium Gift of Life Network within 1 hour of every death at age 79 or younger, also when a coroner may be involved (Trillium Gift of Life Network, 2026b). <strong>A</strong> and <strong>B</strong> are incorrect: both alter the body."),
 dict(id="q10", tag="Core", level="Applying", multi=False, skill=["20.2"],
  stem="At a 9-month visit, a baby's length is 2 cm less than at 6 months. His weight and head size are on their usual lines. What should the nurse do first?",
  opts=["Tell the parents that his growth has stopped",
        "Phone the growth clinic for a visit this week",
        "Plot the 6-month length again at 9 months",
        "Measure his length again, with two people"],
  ans=["d"],
  rat="<strong>D is correct.</strong> A baby does not get shorter, so this is almost surely a measuring error, now or at the last visit. Length is the hardest measurement, and needs a board, two people and both legs straight (Dietitians of Canada &amp; CPS, 2014). <strong>A</strong> is incorrect: it would frighten the parents with a number that is wrong. <strong>B</strong> is incorrect: check the number before you act on it. <strong>C</strong> is incorrect: charting an old number as a new one is false documentation."),
 dict(id="n1", type="calc", tag="Core", level="Applying", skill=["20.6"],
  stem="A 3-year-old weighs 14 kg today. The order is ibuprofen 140 mg by mouth every 6 hours if needed for pain. The label reads 100 mg in 5 mL. The reference allows 10 mg/kg for one dose, and 40 mg/kg in a day. Check the order. If it is safe, how many millilitres does the nurse draw up for one dose?",
  ans=["7"], unit="mL", tol=0,
  rat="<strong>7 mL.</strong> Dose: 10 mg/kg × 14 kg = 140 mg, so the order matches. Day: 4 doses × 140 mg = 560 mg, and the limit is 40 × 14 = 560 mg, so it is at the limit and not over it. A fifth dose would be too much. Volume: 140 ÷ 100 × 5 = 7 mL (Trottier et al., 2022). Draw it up in a 10 mL oral syringe. Sense check: 140 mg is a little less than one and a half times 100 mg, and 7 mL is a little less than one and a half times 5 mL."),
 dict(id="n2", type="matrix", tag="RN", level="Analyzing", skill=["20.1"],
  stem="An RN reviews six newborns at the start of a shift. All were born at term. For each finding, choose the best response.",
  rows=["10 hours old: 54 breaths in a full minute, uneven, with one pause of 6 seconds. No grunting",
        "20 hours old: the gums look yellow when pressed. Feeding well",
        "30 hours old: heart rate 92 in deep sleep, and 134 when touched",
        "2 hours old, parent has diabetes: glucose 1.6 mmol/L. Pink, awake and sucking",
        "8 hours old: blue hands and feet. Lips, tongue and gums are pink",
        "16 hours old: one green vomit. The belly is soft"],
  cols=["Expected, keep checking", "Call the provider now"], ans=[0, 1, 0, 1, 0, 1],
  rat="<strong>Call now for babies 2, 4 and 6.</strong> Any yellow colour in the first 24 hours needs a level right away, even in a baby who feeds well (Ng et al., 2025). A glucose under 1.8 mmol/L needs IV sugar quickly, also when the baby looks well (Narvey &amp; Marks, 2019). Green vomit can mean a blocked bowel, and a soft belly does not rule it out (Alberta Health Services, 2023). <strong>Babies 1, 3 and 5 are as expected.</strong> Short pauses are normal. A rate of 80 to 100 in deep sleep is fine if it rises with touch. Blue hands and feet are common on the first day when the mouth is pink (Manitoba Health, 2019a)."),
 dict(id="n3", tag="RN", level="Analyzing", multi=False, skill=["20.3"],
  stem="A client with gestational hypertension is bleeding after a vaginal birth. The measured loss is 1100 mL. Her uterus is still soft after oxytocin. Blood pressure is 148/94, and her pulse is 116. The physician calls out, “Ergometrine IM now, please.” What should the RN do?",
  opts=["State her blood pressure history, and ask for another drug",
        "Give the injection, and check the blood pressure in 5 minutes",
        "Give half of the dose now, and ask about the rest afterwards",
        "Hold all further drugs, and rub the uterus until it is firm"],
  ans=["a"],
  rat="<strong>A is correct.</strong> Ergometrine should not be used in a client with high blood pressure, also when it began in pregnancy (Robinson et al., 2022). In an emergency, the RN says the history out loud, and the team picks another second drug. Ask about asthma too, before carboprost. <strong>B</strong> is incorrect: the drug can raise the pressure to a dangerous level, and checking afterwards does not prevent that. <strong>C</strong> is incorrect: a nurse does not change a dose, and half is not safe either. <strong>D</strong> is incorrect: she has lost over 1000 mL with a pulse over 110. Rubbing alone has not worked, and she needs a second drug now."),
 dict(id="n4", tag="Core", level="Applying", multi=True, skill=["20.8"],
  stem="A First Nations client has died in hospital, as expected. The coroner is not involved. The family asks for a smudge at the bedside, and for a relative to stay with the body. Which nursing actions fit? Select all that apply.",
  opts=["Ask the family who should be present, and what they need",
        "Explain that smoke is not possible anywhere in a hospital",
        "Start the unit's steps for an indoor smudge, with the fire alarm plan",
        "Wash and dress the body before the ceremony begins",
        "Put the medicine bundle in the valuables envelope for safety"],
  ans=["a", "c"],
  rat="<strong>A and C are correct.</strong> The family leads, and the nurse makes the ceremony possible. In Ontario, the duty to accommodate creed covers ceremony, and a smudge at the time of a death is an example of something that cannot wait (Ontario Human Rights Commission, 2015). <strong>B</strong> is incorrect: hospitals can plan for indoor smudging. <strong>D</strong> is incorrect: in some families, chosen relatives wash the body (Alberta Health Services, 2015). Ask first. <strong>E</strong> is incorrect: sacred items are not handled without permission."),
 dict(id="n5", type="cloze", tag="RN", level="Analyzing", skill=["20.5"],
  data="<div class=\"tbl\"><table><thead><tr><th scope=\"col\">4-year-old, vomiting and diarrhea for 2 days</th><th scope=\"col\">1000</th><th scope=\"col\">1200</th><th scope=\"col\">1300</th></tr></thead><tbody><tr><th scope=\"row\">Heart rate</th><td>138</td><td>172</td><td>68</td></tr><tr><th scope=\"row\">Breaths a minute</th><td>28</td><td>40</td><td>14</td></tr><tr><th scope=\"row\">Blood pressure (mmHg)</th><td>98/60</td><td>96/62</td><td>66/38</td></tr><tr><th scope=\"row\">Refill</th><td>2 seconds</td><td>4 seconds</td><td>6 seconds</td></tr><tr><th scope=\"row\">Behaviour</th><td>Upset, wants father</td><td>Restless, crying</td><td>Quiet, hard to wake</td></tr></tbody></table></div>",
  stem="Choose the best words for each blank.",
  text="At 1200, the child was in shock, and the body was [[1]]. The heart rate at 1300 means that [[2]]. The RN should now [[3]].",
  drops=[["still compensating", "recovering with rest", "decompensating"],
         ["the fluids have worked", "the child is resting", "the heart may soon stop"],
         ["recheck in 15 minutes", "call the emergency team", "offer sips of fluid"]],
  ans=[0, 2, 1],
  rat="<strong>Still compensating, the heart may soon stop, call the emergency team.</strong> At 1200, the fast heart rate and slow refill show shock, while the blood pressure is still normal: compensated shock. At 1300, the heart rate and breathing have dropped into what looks like a normal or low range, but the blood pressure is low and the child is hard to wake. This is decompensated shock, with a risk of cardiac arrest (Resuscitation Council UK, 2025). Stay with the child while help comes. Waiting 15 minutes is dangerous, and a child who is hard to wake cannot drink safely."),
 dict(id="n6", tag="Core", level="Applying", multi=False, skill=["20.4"],
  stem="A parent is breastfeeding a 12-day-old baby. Since this morning, one breast has a red, hot, sore area, and the parent's temperature is 38.4 °C. Which advice is best?",
  opts=["Stop feeding from that breast until all the redness has gone",
        "Pump after each feed until the breast feels empty",
        "Massage the lump firmly toward the nipple, with heat",
        "Feed from both sides as usual, use cold, and be seen today"],
  ans=["d"],
  rat="<strong>D is correct.</strong> This looks like mastitis. Feeding as usual is safe for the baby. Cold and rest ease the swelling (Mitchell et al., 2022). A temperature of 38 °C or higher after a birth needs care the same day (PCMCH, 2026). <strong>A</strong> is incorrect: a sudden stop makes the breast fuller and more painful. <strong>B</strong> is incorrect: extra pumping makes more milk and more swelling. <strong>C</strong> is incorrect: deep massage can injure swollen tissue."),
 dict(id="w1", tag="Core", level="Applying", multi=False, skill=["20.1"],
  stem="A nurse watches a sleeping 10-hour-old baby for 15 seconds and counts 6 breaths, with one pause of about 4 seconds. The baby is pink and warm, with no grunting, flaring or pulling in of the skin. What should the nurse do next?",
  opts=["Rub the baby's back until the breathing is regular",
        "Call the provider to report a breathing rate of 24",
        "Watch the belly, and count again for a full 60 seconds",
        "Give oxygen, and attach a saturation monitor"],
  ans=["c"],
  rat="<strong>C is correct.</strong> Newborns breathe in bursts, with pauses of a few seconds, so a short count can be far too high or too low (Lapum et al., 2021; Simoes et al., 1991). This baby shows no hard work of breathing and has good colour. A full minute gives a number that you can trust. <strong>A</strong> is incorrect: short pauses in a pink baby are normal, and rubbing spoils the count. <strong>B</strong> is incorrect: 24 is a guess from 15 seconds. Call if the full count is outside 30 to 60, or if the baby looks unwell. <strong>D</strong> is incorrect: nothing here shows a need for oxygen."),
 dict(id="w2", tag="Core", level="Applying", multi=True, skill=["20.8"],
  stem="A client is expected to die within a day or two, and the goal of care is comfort. The breathing is wet and noisy, with pauses. The client does not respond, and the face is relaxed. The family is upset by the sound. What should the nurse do? Select all that apply.",
  opts=["Turn the client onto one side",
        "Pass a suction catheter deep into the throat until the noise stops",
        "Tell the family that the sound is common, and is unlikely to upset the client",
        "Offer sips of water to clear the throat",
        "Show the family how to moisten the lips, and tell them that they can keep talking to the client"],
  ans=["a","c","e"],
  rat="<strong>A, C and E are correct.</strong> Turning lets the fluid move, and the noise is much like snoring (AHS, 2019). Many unresponsive clients may still hear (Blundon et al., 2020), and mouth care gives the family something to do. <strong>B</strong> is incorrect: deep suction is distressing, and the fluid comes back. <strong>D</strong> is incorrect: a client who does not respond cannot swallow safely, and the water can go into the lungs."),
 dict(id="w3", tag="Core", level="Applying", multi=False, skill=["20.8"],
  stem="At 0300, a client with advanced cancer says to the RPN, “I've had enough. I want to ask about MAID.” What is the best first response?",
  opts=["“I don't take part in that, so I'll find another nurse for you.”",
        "“Your doctor will be here in the morning. Try to get some sleep until then.”",
        "“You would meet the conditions, so I can start the request for you now.”",
        "“Thank you for telling me. What has been hardest for you tonight?”"],
  ans=["d"],
  rat="<strong>D is correct.</strong> It keeps the client talking, and finds out about pain, fear or other needs that can be helped now. Next, the nurse gives facts if the client wants them, tells the prescriber the same day, and charts the client's words. <strong>A</strong> is incorrect: a nurse may object, but does not tell the client so (CNO, {y:maid}). <strong>B</strong> is incorrect: it closes the talk, and leaves the client alone with it. <strong>C</strong> is incorrect: only a physician or nurse practitioner decides who is eligible (CNO, {y:maid})."),
]
PRACTICE_QIDS = ["q6", "n5", "n2", "n3", "n6", "n1", "q10", "q7", "q8", "q9", "n4", "w1", "w2", "w3"]

TERMS = [
 ("Apgar score", "a score from 0 to 10 for a newborn's heart rate, breathing, tone, response and colour, at 1 and 5 minutes"),
 ("Apical pulse", "the heartbeat heard with a stethoscope over the lower left chest"),
 ("Autonomic dysreflexia", "a sudden, dangerous rise in blood pressure in a person with a high spinal cord injury, often from a full bladder"),
 ("Certification of death", "signing the legal form that states the cause of death"),
 ("Clot retention", "a bladder that cannot empty because blood clots block the way out"),
 ("Colostrum", "the thick, yellow first milk"),
 ("Continuous bladder irrigation (CBI)", "a steady flow of sterile saline through the bladder that washes out blood before it clots"),
 ("Coroner", "a physician appointed by law who looks into certain deaths"),
 ("Corrected age", "a premature baby's age counted from the due date, not from the birth date"),
 ("Cue-based feeding", "feeding when a baby shows signs of hunger, instead of by the clock"),
 ("Engorgement", "breasts that are hard, swollen and sore, often on days 3 to 5"),
 ("Fontanelle", "a soft spot between the bones of a baby's skull"),
 ("Fundus", "the top of the uterus"),
 ("Indrawing", "skin that pulls in around the ribs with each breath, a sign of hard work"),
 ("Jaundice", "a yellow colour of the skin, gums and eyes from too much bilirubin"),
 ("Lochia", "the normal bleeding and discharge after birth: rubra (red), serosa (pink-brown), alba (cream)"),
 ("Mastitis", "a swollen, painful area of the breast, with or without infection"),
 ("Oral syringe", "a syringe made for measuring liquids for the mouth, which does not fit a needle or an IV line"),
 ("Pediatric early warning score (PEWS)", "a score of behaviour, breathing and circulation that shows when a child is getting worse"),
 ("Percentile", "the place of one child's measurement among 100 healthy children of the same age and sex"),
 ("Phototherapy", "treatment of jaundice with blue light"),
 ("Postpartum hemorrhage", "too much bleeding after birth"),
 ("Preeclampsia", "high blood pressure with signs of harm to other organs, in pregnancy or after birth"),
 ("Pronouncement of death", "stating, after an assessment, that life has ended"),
 ("Rh immune globulin", "a blood product that stops an RhD-negative person from making antibodies against RhD-positive blood"),
 ("True urine output", "total fluid emptied from the drainage bag, minus the irrigation fluid that ran in"),
 ("TUR syndrome", "low sodium and fluid overload when irrigation fluid passes into the blood during or after surgery"),
]

ONT = "https://www.ontario.ca/laws/"
ACI = "https://aci.health.nsw.gov.au/networks/urology/resources/bladder-irrigation/"
CFK = "https://caringforkids.cps.ca/handouts/"
PHC = "https://www.canada.ca/en/public-health/services/publications/healthy-living/maternity-newborn-care-guidelines-chapter-"
MB = "https://www.gov.mb.ca/health/publichealth/phnursingstandards/docs/"
GOT = "Retrieved December 19, 2026, from "

REFS = [
 ref("rn"), ref("scope"), ref("rpn"), ref("medication"), ref("hcca"),
 'AboutKidsHealth. (2019). <em>Acetaminophen</em>. The Hospital for Sick Children. ' + link("https://www.aboutkidshealth.ca/acetaminophen"),
 'Agency for Clinical Innovation. (2026a). <em>Bladder irrigation toolkit: Continuous irrigation</em>. NSW Government. ' + link(ACI + "continuous"),
 'Agency for Clinical Innovation. (2026b). <em>Bladder irrigation toolkit: Manual irrigation</em>. NSW Government. ' + link(ACI + "manual"),
 'Agency for Clinical Innovation. (2026c). <em>Bladder irrigation toolkit: Overview</em>. NSW Government. ' + link(ACI + "overview"),
 'Alberta Health Services. (2015). <em>Health care and religious beliefs</em> (2nd ed.). ' + link("https://www.albertahealthservices.ca/assets/programs/ps-1026227-health-care-religious-beliefs.pdf"),
 'Alberta Health Services. (2019). <em>Care of the imminently dying pathway: Nursing symptom and care assessment and documentation</em> (Form 21201). ' + link("https://www.albertahealthservices.ca/frm-21201.pdf"),
 'Alberta Health Services. (2023). <em>Well newborn guidance</em>. Maternal Newborn Child &amp; Youth Strategic Clinical Network. ' + link("https://www.albertahealthservices.ca/assets/about/scn/ahs-scn-mncy-well-newborn-guidance.pdf"),
 cps("Altit, G., Hamilton, D., &amp; O'Brien, K.", "2024", "Skin-to-skin care (SSC) for term and preterm infants", "Position statement", "skin-to-skin-care"),
 'American College of Obstetricians and Gynecologists. (2015). Committee Opinion No. 644: The Apgar score. <em>Obstetrics &amp; Gynecology, 126</em>(4), e52–e55. ' + doi("10.1097/AOG.0000000000001108"),
 'Association of Ontario Midwives. (2024). <em>Prevention and management of postpartum hemorrhage</em> (Clinical Practice Guideline No. 17). ' + link("https://ontariomidwives.ca/sites/default/files/2024-06/CPG-Postpartum%20Hemorrhage-2024-PUB.pdf"),
 'Bereavement Authority of Ontario. (2020). <em>Family-led death care</em>. ' + GOT + link("https://thebao.ca/for-consumers/family-led-death-care/"),
 'Blundon, E. G., Gallagher, R. E., &amp; Ward, L. M. (2020). Electrophysiological evidence of preserved hearing at the end of life. <em>Scientific Reports, 10</em>(1), Article 10336. ' + link("https://doi.org/10.1038/s41598-020-67234-9"),
 'Bonafide, C. P., Brady, P. W., Keren, R., Conway, P. H., Marsolo, K., &amp; Daymont, C. (2013). Development of heart and respiratory rate percentile curves for hospitalized children. <em>Pediatrics, 131</em>(4), e1150–e1157. ' + doi("10.1542/peds.2012-2443"),
 cps("Burstein, B., Lirette, M.-P., Beck, C., Chauvin-Kimoff, L., &amp; Chan, K.", "2023", "Management of well-appearing febrile young infants aged ≤90 days", "Position statement, updated May 2026", "management-of-well-appearing-febrile-young-infants-aged-90-days"),
 'Butalia, S., Audibert, F., Côté, A.-M., Firoz, T., Logan, A. G., Magee, L. A., Mundle, W., Rey, E., Rabi, D. M., Daskalopoulou, S. S., &amp; Nerenberg, K. A. (2018). Hypertension Canada\'s 2018 guidelines for the management of hypertension in pregnancy. <em>Canadian Journal of Cardiology, 34</em>(5), 526–531. ' + doi("10.1016/j.cjca.2018.02.021"),
 'Canadian Paediatric Society. (2020). <em>Feeding your baby in the first year</em>. Caring for Kids. ' + link(CFK + "pregnancy-and-babies/feeding_your_baby_in_the_first_year"),
 'Canadian Paediatric Society. (2021). <em>Safe sleep for babies</em>. Caring for Kids. ' + link(CFK + "pregnancy-and-babies/safe_sleep_for_babies"),
 'Canadian Paediatric Society. (2022). <em>Fever and temperature taking</em>. Caring for Kids. ' + link(CFK + "health-conditions-and-treatments/fever_and_temperature_taking"),
 'Canadian Partnership Against Cancer. (2022). <em>Beginning the journey into the spirit world: First Nations, Inuit and Métis approaches to palliative and end-of-life care in Canada</em>. ' + link("https://www.partnershipagainstcancer.ca/wp-content/uploads/2022/09/Beginning-the-journey-into-the-spirit-world-FINAL-SM.pdf"),
 cps("Casey, L., &amp; Fenton, T. R.", "2023", "Recognizing and addressing atypical growth", "Practice point", "recognizing-and-addressing-atypical-growth"),
 'Child Health BC. (2025). <em>BC PEWS pediatric vital signs</em>. ' + link("https://childhealthbc.ca/bc_pews/vital_signs_poster"),
 '<em>Child, Youth and Family Services Act, 2017</em>, S.O. 2017, c. 14, Sched. 1. ' + link(ONT + "statute/17c14"),
 'Clarke, G., &amp; Hannon, J. (2018, July 20). Hemolytic disease of the fetus and newborn and perinatal immune thrombocytopenia. In <em>Clinical guide to transfusion</em>. Canadian Blood Services. ' + link("https://professionaleducation.blood.ca/en/transfusion/clinical-guide/hemolytic-disease-fetus-and-newborn-and-perinatal-immune"),
 'College of Nurses of Ontario. ({y:deathcert}). <em>Decision tree for registered nurses (General Class): Should I complete a medical certificate of death?</em> ' + link("https://cno.org/Assets/CNO/Documents/Standard-and-Learning/Practice-Standards/mcod-decision-tree-en.pdf"),
 'College of Nurses of Ontario. (n.d.). <em>Certifying death</em>. ' + GOT + link("https://cno.org/standards-learning/educational-tools/certifying-death"),
 'College of Nurses of Ontario. ({y:maid}). <em>Guidance on nurses’ roles in medical assistance in dying</em>. ' + link("https://www.cno.org/Assets/CNO/Documents/Standard-and-Learning/Practice-Standards/41056-guidance-on-nurses-roles-in-maid.pdf"),
 '<em>Coroners Act</em>, R.S.O. 1990, c. C.37. ' + link(ONT + "statute/90c37"),
 cps("Coughlin, K. W.", "2018", "Medical decision-making in paediatrics: Infancy to adolescence", "Position statement", "medical-decision-making-in-paediatrics-infancy-to-adolescence"),
 'Dennis, C.-L., Jackson, K., &amp; Watson, J. (2014). ' + coch("2014", 12, "Interventions for treating painful nipples among breastfeeding women.", "CD007366.pub2"),
 'Department of Justice Canada. (2026, October 27). <em>Canada’s medical assistance in dying (MAID) law</em>. ' + link("https://www.justice.gc.ca/eng/cj-jp/ad-am/bk-di.html"),
 'Dietitians of Canada, &amp; Canadian Paediatric Society. (2014). <em>A health professional\'s guide for using the WHO growth charts for Canada</em>. ' + link("https://www.dietitians.ca/DietitiansOfCanada/media/Documents/WHO%20Growth%20Charts/2014-A-Health-Professionals-Guide-to-Using-the-Charts.pdf"),
 'Dionne, J. M., Harris, K. C., Benoit, G., Feber, J., Poirier, L., Cloutier, L., Nakhla, M., Rabi, D. M., Daskalopoulou, S. S., &amp; Fournier, A. (2017). Hypertension Canada’s 2017 guidelines for the diagnosis, assessment, prevention, and treatment of pediatric hypertension. <em>Canadian Journal of Cardiology, 33</em>(5), 577–585. ' + doi("10.1016/j.cjca.2017.03.007"),
 'Douglas, P. (2023). Does the Academy of Breastfeeding Medicine\'s Clinical Protocol #36 “The mastitis spectrum” promote overtreatment and risk worsened outcomes for breastfeeding families? Commentary. <em>International Breastfeeding Journal, 18</em>, Article 51. ' + doi("10.1186/s13006-023-00588-8"),
 'Flaherman, V. J., Schaefer, E. W., Kuzniewicz, M. W., Li, S. X., Walsh, E. M., &amp; Paul, I. M. (2015). Early weight loss nomograms for exclusively breastfed newborns. <em>Pediatrics, 135</em>(1), e16–e23. ' + doi("10.1542/peds.2014-1532"),
 'Fleming, S., Gill, P., Jones, C., Taylor, J. A., Van den Bruel, A., Heneghan, C., Roberts, N., &amp; Thompson, M. (2015a). The diagnostic value of capillary refill time for detecting serious illness in children: A systematic review and meta-analysis. <em>PLOS ONE, 10</em>(9), Article e0138155. ' + doi("10.1371/journal.pone.0138155"),
 'Fleming, S., Gill, P., Jones, C., Taylor, J. A., Van den Bruel, A., Heneghan, C., &amp; Thompson, M. (2015b). Validity and reliability of measurement of capillary refill time in children: A systematic review. <em>Archives of Disease in Childhood, 100</em>(3), 239–249. ' + doi("10.1136/archdischild-2014-307079"),
 'Fleming, S., Thompson, M., Stevens, R., Heneghan, C., Plüddemann, A., Maconochie, I., Tarassenko, L., &amp; Mant, D. (2011). Normal ranges of heart rate and respiratory rate in children from birth to 18 years of age: A systematic review of observational studies. <em>The Lancet, 377</em>(9770), 1011–1018. ' + doi("10.1016/S0140-6736(10)62226-X"),
 'Gallos, I., Devall, A., Martin, J., Middleton, L., Beeson, L., Galadanci, H., Alwy Al-beity, F., Qureshi, Z., Hofmeyr, G. J., Moran, N., Fawcus, S., Sheikh, L., Gwako, G., Osoti, A., Aswat, A., Mammoliti, K.-M., Sindhu, K. N., Podesek, M., Horne, I., . . . Coomarasamy, A. (2023). Randomized trial of early detection and treatment of postpartum hemorrhage. <em>New England Journal of Medicine, 389</em>(1), 11–21. ' + doi("10.1056/NEJMoa2303966"),
 'Garnemark, C. A., Lernfelt, G., Dahlander, M., Diep, L., Eriksson, A. L., &amp; Kindblom, J. M. (2025). If a child vomits after an oral medication: Should we re-dose or not? <em>Acta Paediatrica, 114</em>(10), 2506–2510. ' + doi("10.1111/apa.70121"),
 '<em>Gift of Life Act</em>, R.S.O. 1990, c. H.20. ' + link(ONT + "statute/90h20"),
 'Government of Ontario. (n.d.). <em>Medical assistance in dying and end-of-life decisions</em>. Retrieved December 22, 2026, from ' + link("https://www.ontario.ca/page/medical-assistance-dying-and-end-life-decisions"),
 'Guha, S., Niswander, W., Herman, A., Antonino, M. J., Venkataraman Rao, P., White, K., Haugen, S., &amp; Vesnovsky, O. (2022). Assessing dosing errors in legacy and low dose tip ENFit syringes. <em>Journal of Clinical Pharmacy and Therapeutics, 47</em>(2), 218–227. ' + doi("10.1111/jcpt.13559"),
 'Hahn, R. G. (1991). The transurethral resection syndrome. <em>Acta Anaesthesiologica Scandinavica, 35</em>(7), 557–567. ' + doi("10.1111/j.1399-6576.1991.tb03348.x"),
 cps("Hendson, L., &amp; Davies, D.", "2018", "Supporting and communicating with families experiencing a perinatal loss", "Practice point", "perinatal-loss"),
 'Hofmeyr, G. J., Abdel-Aleem, H., &amp; Abdel-Aleem, M. A. (2013). ' + coch("2013", 7, "Uterine massage for preventing postpartum haemorrhage.", "CD006431.pub3"),
 'Hospice UK. (2025). <em>Care after death</em> (Ed. 5.2). ' + link("https://www.hospiceuk.org/publications-and-resources/care-after-death"),
 cps("Huth, K., Vandecruys, P., Orkin, J., &amp; Patel, H.", "2020", "Medication safety for children with medical complexity", "Practice point", "medication-safety-for-children-with-medical-complexity"),
 'Ian Anderson Program in End-of-Life Care. (2000). <em>Module 7: The last hours</em>. University of Toronto. ' + link("https://www.cpd.utoronto.ca/endoflife/Modules/LAST%20HOURS.pdf"),
 'Institute for Safe Medication Practices Canada. (2011a, July 27). <em>Preventing errors with children\'s medicines, Part 2: At home and away from home</em>. SafeMedicationUse.ca. ' + link("https://safemedicationuse.ca/newsletter/newsletter_children_part2.html"),
 'Institute for Safe Medication Practices Canada. (2011b, August 31). <em>Preventing errors with children\'s medicines, Part 3: Over-the-counter medicines</em>. SafeMedicationUse.ca. ' + link("https://safemedicationuse.ca/newsletter/newsletter_children_part3.html"),
 'Institute for Safe Medication Practices Canada. (2016, December 7). Weight-based medication dose errors. <em>ISMP Canada Safety Bulletin, 16</em>(9). ' + link("https://ismpcanada.ca/wp-content/uploads/ISMPCSB2016-09-WeightBasedDoseErrors.pdf"),
 'Institute for Safe Medication Practices Canada. (2017, May 10). Know and share your weight in kilograms. <em>SafeMedicationUse.ca Newsletter, 8</em>(4). ' + link("https://www.safemedicationuse.ca/newsletter/downloads/201705NewsletterV8N4-WeightKg.pdf"),
 'Institute for Safe Medication Practices Canada. (2021, November 11). Lack of pediatric formulations: A call to action. <em>ISMP Canada Safety Bulletin, 21</em>(10). ' + link("https://ismpcanada.ca/wp-content/uploads/2022/01/ISMPCSB2021-i10-Pediatric-Formulations-1.pdf"),
 'Institute for Safe Medication Practices Canada. (2022a, April 20). Pediatric medication errors in the community: A multi-incident analysis. <em>ISMP Canada Safety Bulletin, 22</em>(5). ' + link("https://ismpcanada.ca/wp-content/uploads/ISMPCSB2022-i5-Pediatric-MIA.pdf"),
 'Institute for Safe Medication Practices Canada. (2022b, November 25). <em>Imported acetaminophen for children: Getting the right dose</em>. SafeMedicationUse.ca. ' + link("https://mederror.ca/newsletters/imported-acetaminophen-for-children-getting-the-right-dose/"),
 'Kendrick, J. G., Ma, K., DeZorzi, P., &amp; Hamilton, D. (2012). Vomiting of oral medications by pediatric patients: Survey of medication redosing practices. <em>Canadian Journal of Hospital Pharmacy, 65</em>(3), 196–201. ' + doi("10.4212/cjhp.v65i3.1142"),
 'Khan, S., Tsang, K. K., Brophy, J., Kakkar, F., Kennedy, V. L., Boucoiran, I., Yudin, M. H., Money, D., Read, S., &amp; Bitnun, A. (2023). Canadian Pediatric &amp; Perinatal HIV/AIDS Research Group consensus recommendations for infant feeding in the HIV context. <em>Journal of the Association of Medical Microbiology and Infectious Disease Canada, 8</em>(1), 7–17. ' + doi("10.3138/jammi-2022-11-03"),
 'Lapum, J. L., Verkuyl, M., Garcia, W., St-Amant, O., &amp; Tan, A. (2021). <em>Vital sign measurement across the lifespan</em> (2nd Canadian ed.). Toronto Metropolitan University Pressbooks. ' + link("https://pressbooks.library.torontomu.ca/vitalsign2nd/"),
 cps("Lemyre, B., Jefferies, A. L., &amp; O'Flaherty, P.", "2018", "Facilitating discharge from hospital of the healthy term infant", "Position statement", "facilitating-discharge-from-hospital-of-the-healthy-term-infant"),
 cps("Lirette, M.-P., Wright, N., Trottier, E. D., &amp; Beck, C. E.", "2023", "Management of febrile neutropenia in immunocompetent children and youth", "Practice point", "management-of-febrile-neutropenia-in-immunocompetent-children-and-youth"),
 'London Health Sciences Centre. (2018). <em>Q shift postpartum assessment</em>. ' + link("https://lhsc.on.ca/media/2058/download"),
 'Ma, Z.-Z., Han, Y.-X., Wang, W.-Z., Kan, Y.-N., &amp; Niu, M.-E. (2020). The use of a homemade rate adjustment card in patients with continuous bladder irrigation after transurethral resection of the prostate. <em>Translational Andrology and Urology, 9</em>(5), 2227–2234. ' + doi("10.21037/tau-20-1288"),
 'Manitoba Health. (2019a). <em>Public health nursing: Newborn nursing care pathway</em>. ' + link(MB + "Newborn_Nursing_Care_Pathway.pdf"),
 'Manitoba Health. (2019b). <em>Public health nursing: Postpartum nursing care pathway</em>. ' + link(MB + "Postpartum_Nursing_Care_Pathway.pdf"),
 'Mitchell, K. B., Johnson, H. M., Rodríguez, J. M., Eglash, A., Scherzinger, C., Widmer, K., Berens, P., Miller, B., &amp; Academy of Breastfeeding Medicine. (2022). Academy of Breastfeeding Medicine Clinical Protocol #36: The mastitis spectrum, revised 2022. <em>Breastfeeding Medicine, 17</em>(5), 360–376. ' + doi("10.1089/bfm.2022.29207.kbm"),
 'Moore, E. R., Brimdyr, K., Blair, A., Jonas, W., Lilliesköld, S., Svensson, K., Ahmed, A. H., Bastarache, L. R., Crenshaw, J. T., Giugliani, E. R. J., Grady, J. E., Zakarija-Grkovic, I., Haider, R., Hill, R. R., Kagawa, M. N., Mbalinda, S. N., Stevens, J., Takahashi, Y., &amp; Cadwell, K. (2025). ' + coch("2025", 10, "Immediate or early skin-to-skin contact for mothers and their healthy newborn infants.", "CD003519.pub5"),
 cps("Narvey, M., Wong, K., &amp; Fournier, A.", "2017", "Pulse oximetry screening in newborns to enhance detection of critical congenital heart disease", "Position statement, reaffirmed January 2026", "pulse-oximetry-screening"),
 cps("Narvey, M. R., &amp; Marks, S. D.", "2019", "The screening and management of newborns at risk for low blood glucose", "Position statement, updated March 2025", "newborns-at-risk-for-low-blood-glucose"),
 'National Cancer Institute. (2025, February 12). <em>Last days of life (PDQ): Health professional version</em>. ' + link("https://www.cancer.gov/about-cancer/advanced-cancer/caregivers/planning/last-days-hp-pdq"),
 'National Institute for Health and Care Excellence. (2021). <em>Fever in under 5s: Assessment and initial management</em> (NG143). ' + link("https://www.nice.org.uk/guidance/ng143"),
 'Newborn Screening Ontario. (n.d.). <em>Dried blood spot screening</em>. ' + GOT + link("https://www.newbornscreening.on.ca/en/screening/types-of-screening/dried-blood-spot/"),
 cps("Ng, E., Altit, G., Joynt, C., Radziminski, N., &amp; Narvey, M.", "2025", "Guidelines for detection and management of hyperbilirubinemia in term and late preterm newborns (≥35 weeks gestational age)", "Position statement", "hyperbilirubinemia-newborns"),
 cps("Ng, E., &amp; Loewy, A. D.", "2018", "Guidelines for vitamin K prophylaxis in newborns", "Position statement", "vitamin-k-prophylaxis-in-newborns"),
 'Ontario Health atHome. (2025). <em>Expected Death in the Home Protocol: EDITH protocol guidelines</em>. ' + link("https://ontariohealthathome.ca/wp-content/uploads/2025/04/CW-EDITH-Protocol-EN.pdf"),
 'Ontario Human Rights Commission. (2015). Indigenous spiritual practices. In <em>Policy on preventing discrimination based on creed</em>. ' + link("https://www.ohrc.on.ca/en/policy-preventing-discrimination-based-creed/11-indigenous-spiritual-practices"),
 'Ontario Ministry of Health. (2026, September 28). <em>Infant and high-risk children respiratory syncytial virus (RSV) prevention program factsheet for health care providers</em> (Version 3.0). ' + link("https://www.ontario.ca/files/2026-09/moh-infant-high-risk-children-rsv-factsheet-hcp-en-2026-09-25.pdf"),
 'Pacagnella, R. C., &amp; Borovac-Pinheiro, A. (2019). Assessing and managing hypovolemic shock in puerperal women. <em>Best Practice &amp; Research Clinical Obstetrics &amp; Gynaecology, 61</em>, 89–105. ' + doi("10.1016/j.bpobgyn.2019.05.012"),
 'Parshuram, C. S., Dryden-Palmer, K., Farrell, C., Gottesman, R., Gray, M., Hutchison, J. S., Helfaer, M., Hunt, E. A., Joffe, A. R., Lacroix, J., Moga, M. A., Nadkarni, V., Ninis, N., Parkin, P. C., Wensley, D., Willan, A. R., &amp; Tomlinson, G. A. (2018). Effect of a pediatric early warning system on all-cause mortality in hospitalized pediatric patients: The EPOCH randomized clinical trial. <em>JAMA, 319</em>(10), 1002–1012. ' + doi("10.1001/jama.2018.0948"),
 'Priyadarshi, M., Balachander, B., Gupta, S., &amp; Sankar, M. J. (2022). Timing of first bath in term healthy newborns: A systematic review. <em>Journal of Global Health, 12</em>, Article 12004. ' + doi("10.7189/jogh.12.12004"),
 'Provincial Council for Maternal and Child Health. (2026). <em>Your health after pregnancy: Signs to watch for</em>. ' + link("https://pcmch.on.ca/wp-content/uploads/Postpartum-Warning-Signs-Info-Sheet-for-Patients-English.pdf"),
 'Public Health Agency of Canada. (2019). Chapter 6: Breastfeeding. In <em>Family-centred maternity and newborn care: National guidelines</em>. Government of Canada. ' + link(PHC + "6.html"),
 'Public Health Agency of Canada. (2024). Chapter 5: Postpartum care. In <em>Family-centred maternity and newborn care: National guidelines</em>. Government of Canada. ' + link(PHC + "5.html"),
 'Rabi, D. M., McBrien, K. A., Sapir-Pichhadze, R., Nakhla, M., Ahmed, S. B., Dumanski, S. M., Butalia, S., Leung, A. A., Harris, K. C., Cloutier, L., Zarnke, K. B., Ruzicka, M., Hiremath, S., Feldman, R. D., Tobe, S. W., Campbell, T. S., Bacon, S. L., Nerenberg, K. A., Dresser, G. K., . . . Daskalopoulou, S. S. (2020). Hypertension Canada\'s 2020 comprehensive guidelines for the prevention, diagnosis, risk assessment, and treatment of hypertension in adults and children. <em>Canadian Journal of Cardiology, 36</em>(5), 596–624. ' + doi("10.1016/j.cjca.2020.02.086"),
 'Resuscitation Council UK. (2025). <em>Paediatric life support guidelines</em>. ' + link("https://www.resus.org.uk/professional-library/2025-resuscitation-guidelines/paediatric-basic-life-support-guidelines"),
 cps("Rieder, M. J., &amp; 't Jong, G.", "2021", "The use of oral opioids to control children's pain in the post-codeine era", "Position statement", "the-use-of-oral-opioids-to-control-childrens-pain-in-the-post-codeine-era"),
 'Robinson, D., Basso, M., Chan, C., Duckitt, K., &amp; Lett, R. (2022). Guideline No. 431: Postpartum hemorrhage and hemorrhagic shock. <em>Journal of Obstetrics and Gynaecology Canada, 44</em>(12), 1293–1310.e1. ' + doi("10.1016/j.jogc.2022.10.002"),
 'Simoes, E. A., Roark, R., Berman, S., Esler, L. L., &amp; Murphy, J. (1991). Respiratory rate: Measurement of variability over time and accuracy at different counting periods. <em>Archives of Disease in Childhood, 66</em>(10), 1199–1203. ' + doi("10.1136/adc.66.10.1199"),
 'Trillium Gift of Life Network. (2026b, September). <em>Routine notification worksheet</em>. Ontario Health. ' + link("https://www.giftoflife.on.ca/resources/pdf/Routine_Notification_Worksheet_English.pdf"),
 cps("Trottier, E. D., Ali, S., Doré-Bergeron, M.-J., &amp; Chauvin-Kimoff, L.", "2022", "Best practices in pain assessment and management for children", "Position statement", "pain-assessment-and-management"),
 cps("Trottier, E. D., Doré-Bergeron, M.-J., Chauvin-Kimoff, L., Baerg, K., &amp; Ali, S.", "2019", "Managing pain and distress in children undergoing brief diagnostic and therapeutic procedures", "Position statement, updated March 2025", "managing-pain-and-distress"),
 'WA Country Health Service. (2026). <em>Bladder management: Catheter clinical practice standard</em> (Version 3.01). Government of Western Australia. ' + link("https://www.wacountry.health.wa.gov.au/-/media/WACHS/Documents/About-us/Policies/Bladder-Management---Catheter-Clinical-Practice-Standard.pdf"),
 'World Health Organization. (2025, October 5). <em>Global health agencies issue new recommendations to help end deaths from postpartum haemorrhage</em> [News release]. ' + link("https://www.who.int/news/item/05-10-2025-global-health-agencies-issue-new-recommendations-to-help-end-deaths-from-postpartum-haemorrhage"),
 'Yin, H. S., Parker, R. M., Sanders, L. M., Dreyer, B. P., Mendelsohn, A. L., Bailey, S., Patel, D. A., Jimenez, J. J., Kim, K.-Y. A., Jacobson, K., Hedlund, L., Smith, M. C. J., Maness Harris, L., McFadden, T., &amp; Wolf, M. S. (2016). Liquid medication errors and dosing tools: A randomized controlled experiment. <em>Pediatrics, 138</em>(4), Article e20160357. ' + doi("10.1542/peds.2016-0357"),
 'Zakarija-Grkovic, I., &amp; Stewart, F. (2020). ' + coch("2020", 9, "Treatments for breast engorgement during lactation.", "CD006946.pub4"),
 'Zheng, R., Lee, S. F., &amp; Bloomer, M. J. (2018). How nurses cope with patient death: A systematic review and qualitative meta-synthesis. <em>Journal of Clinical Nursing, 27</em>(1–2), e39–e49. ' + doi("10.1111/jocn.13975"),
 'CorHealth Ontario. (2017). <em>Implantable cardioverter defibrillator (ICD) deactivation: A guide for health care professionals</em>. ' + link("https://web.archive.org/web/20240111210818/https://www.corhealthontario.ca/Implantable-Cardioverter-Defibrillator-Deactivation-A-Guide-for-Health-Care-Professionals.pdf"),
 'Public Health Agency of Canada. (2013). <em>Routine practices and additional precautions for preventing the transmission of infection in healthcare settings</em>. ' + link("https://www.canada.ca/en/public-health/services/publications/diseases-conditions/routine-practices-precautions-healthcare-associated-infections/part-b.html"),
 'Trillium Gift of Life Network. (2026a, May 27). <em>Donor identification process instructions</em> (CPI-9-509). Ontario Health. ' + link("https://orc.giftoflife.on.ca/SOP/PDF_CPI/CPI-9-509.pdf"),
 'Government of Nunavut. (n.d.). <em>Care of the deceased</em> (Section 20) [Infection prevention and control manual]. ' + GOT.replace("19", "20") + link("https://www.gov.nu.ca/sites/default/files/documents/2023-12/20._care_of_the_deceased.pdf"),
]

ABOUT = about(20, "Lifespan and specialty skills", 22)
