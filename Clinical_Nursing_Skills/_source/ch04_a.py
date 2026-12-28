from lib import steps, box, table, doc, sbar
from common import outcomes

OUTCOMES = outcomes(4)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Washing, brushing teeth, combing hair and making a bed can look like the simplest work in nursing. They are also some of the most important. Good mouth care can help prevent pneumonia in hospital. Good skin care helps to prevent pressure injuries. And few other parts of the day give you so much time with a client. While you wash a person's back, you can look at their skin and hear them breathe. You can see how they move, and listen to what is worrying them.</p>
<p>Some of what is taught about hygiene is habit, not evidence. This chapter follows the evidence, and tells you where it has changed. The box below lists the main changes.</p>
''' + box("canada", "What the evidence has changed", '''<ul>
<li><strong>Mouthwash is not a replacement for a toothbrush.</strong> Chlorhexidine mouth rinse was once routine for clients on a ventilator. It is now generally not recommended for preventing pneumonia. Daily toothbrushing is (Klompas et al., 2022).</li>
<li><strong>Not everyone needs a head-to-toe wash every day.</strong> Frequent washing can dry the skin. How often to wash is decided for each person (National Pressure Injury Advisory Panel [NPIAP] et al., 2026).</li>
<li><strong>No vigorous rubbing over bony areas, and no donut cushions.</strong> Neither prevents pressure injuries, and both can do harm (NPIAP et al., 2026; Norton et al., 2025).</li>
<li><strong>Redness is not a reliable sign in dark skin.</strong> Feel for changes in temperature and firmness, ask about pain, and compare with nearby skin (NPIAP et al., 2026).</li>
<li><strong>Turning is planned for the person.</strong> The "every 2 hours for everyone" rule has been replaced in international guidance by a plan based on the client's risk, surface and skin (NPIAP et al., 2026). Ontario law still sets 2 hours for long-term care residents who depend on staff to turn (O. Reg. 246/22, s. 55).</li>
</ul>''') + '''

<h2 id="dignity">Intimate care, dignity and trauma</h2>
<p>Being washed by a stranger is hard for many people. Some clients have lived through sexual violence or abuse, and you will often not know. Canadian research with survivors shows that being touched, undressing, and feeling powerless can bring back the fear of the original event (Schachter et al., 2009). Use the same careful approach with <em>everyone</em>, so that no one has to explain why they need it. This is called <strong>trauma-informed care</strong>:</p>
<ul>
<li><strong>Ask, do not assume.</strong> "How do you like to wash? Which parts would you like to do yourself?" Ask whether the client would prefer a caregiver of a certain gender, and whether they would like someone with them.</li>
<li><strong>Get consent for each part.</strong> Agreeing to have the back washed is not agreeing to perineal care. Say what comes next, and wait for a yes.</li>
<li><strong>Share control.</strong> Agree on a word or a hand signal that means stop. Stop at once when you see it.</li>
<li><strong>Uncover only what you are washing,</strong> and cover it again before you move on.</li>
<li><strong>Notice distress:</strong> a client who goes silent, stiffens, pulls away or seems far off. Stop, cover them, say who and where you are, and ask what would help.</li>
<li><strong>Use correct names for body parts,</strong> or the words the client uses. Use the client's own name and pronouns. Transgender and non-binary clients have often had poor experiences of intimate care. Ask, "What words do you use?"</li>
</ul>
''' + box("judge", "Hygiene is also an assessment", '''<p>A bath given by an unregulated care provider is still an assessment that someone needs to make. If you assign hygiene to a personal support worker, tell them what to look for (new redness or darkening, open skin, swelling, pain, confusion, shortness of breath) and when to call you. Then look at the skin yourself. The nurse remains accountable for the assessment and the plan.</p>''')
