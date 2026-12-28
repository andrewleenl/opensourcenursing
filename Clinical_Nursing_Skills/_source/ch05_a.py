from lib import steps, box, table, doc, sbar
from common import outcomes

OUTCOMES = outcomes(5)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Vital signs are temperature, pulse, respirations, blood pressure and oxygen saturation. They are the skill you will repeat most often in your career, and one of the most powerful. Many clients who become critically ill show changes in their vital signs first. Someone has to measure them accurately, notice the change and act on it. That person is usually a nurse. Many units assess pain at the same time (Section 7.1).</p>
<p>The numbers are only as good as the technique. An arm that hangs at the client's side can add 6.5 mmHg to a systolic blood pressure (Liu et al., 2024). A breathing rate that is guessed rather than counted can hide a client who is getting worse. This chapter teaches how to get each number right, and what to do with it.</p>
''' + table("Table 5.2 Usual resting values for a healthy adult", ["Vital sign", "Usual range", "Keep in mind"], [
 ["Temperature, oral", "35.7 to 37.4 °C (Geneva et al., 2019)", "Each route has its own range (Table 5.4). In this book, 38.0 °C or higher is a fever. Temperature is lowest in the early morning."],
 ["Pulse", "60 to 100 beats per minute (Ernstmeyer &amp; Christman, 2023)", "Often lower in people who are very fit or who take medications such as beta blockers"],
 ["Respirations", "12 to 20 breaths per minute (Royal College of Physicians [RCP], 2017)", "Some texts use 10 to 20. A rate that is climbing is a warning, even below 20."],
 ["Blood pressure", "About 95/60 to 129/79 mmHg (Goupil et al., 2025; Lapum et al., 2021)", "In Canada, 130/80 mmHg or higher, confirmed, is now called hypertension. Some healthy people are usually below 95/60. A systolic of 90 or lower, or a fall of 20 or more from the client's usual level, needs a check now (Section 5.6)."],
 ["Oxygen saturation (SpO₂)", "94% to 100% on room air (Ernstmeyer &amp; Christman, 2023)", "Some clients with long-term lung disease have a target of 88% to 92%, set by the prescriber"]],
 "These ranges are a starting point. The most useful comparison is the client's own baseline. Children's values are in Chapter 20.") + box("canada", "What has changed, and what you may still see", '''<ul>
<li><strong>Hypertension now starts at 130/80 mmHg.</strong> Hypertension Canada changed the definition in 2025, from 140/90 mmHg in most office measurements (Goupil et al., 2025).</li>
<li><strong>Keep the first blood pressure reading.</strong> Older Canadian guidance told us to discard it. The 2025 guideline averages and records all three (Goupil et al., 2025).</li>
<li><strong>An automated, validated device is the first choice</strong> for most adults. You still need the manual skill for irregular pulses, children and pregnancy, and to check a reading that does not fit (Goupil et al., 2025).</li>
<li><strong>A pulse oximeter can read too high in clients with dark skin.</strong> Health Canada has warned health care providers about this hidden low oxygen (Health Canada, 2022).</li>
<li><strong>Early warning scores are used in Canadian hospitals, but there is no single national score.</strong> NEWS2, used as the example here, comes from the United Kingdom. Use the tool your agency has chosen.</li>
</ul>''') + '''
<h2 id="when">When to measure vital signs</h2>
<p>Measure a full set on admission or first contact, and then as often as the order or care plan says. Measure before and after a procedure or a medication that can change them. Measure again when the client's condition changes, and whenever a client says that they feel different. You do not need an order to check more often. If you are worried, check now.</p>
<h2 id="order">Plan the order, and use clean equipment</h2>
<ul>
<li>Choose the order to suit the client. With an adult, many nurses put the oximeter on first, then take the pulse, respirations, blood pressure and temperature (Lapum et al., 2021). Leave anything that hurts or upsets the client until last.</li>
<li>Let the client rest first, unless the situation is urgent. Walking, pain, fear, caffeine and a full bladder all change the numbers.</li>
<li>Clean and disinfect shared equipment (stethoscope, cuff, oximeter probe, thermometer, scale) between clients (Provincial Infectious Diseases Advisory Committee [PIDAC], 2026). Chapter 2 covers isolation equipment.</li>
</ul>
''' + box("judge", "A number is not an assessment", '''<p>Before you write a number down, ask three questions. <strong>Is it right?</strong> Check the technique, and repeat a reading that does not fit. <strong>Is it usual for this client?</strong> Compare it with the last few sets, not only with the textbook range. <strong>Does it match what I see?</strong> If the numbers look fine and the client does not, trust the client and look further.</p>
<p>Someone else may measure the vital signs, such as an unregulated care provider or a student. The nurse who is responsible for the client is still the one who reads them, interprets them and acts.</p>''')
