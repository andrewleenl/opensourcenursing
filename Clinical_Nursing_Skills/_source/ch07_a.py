from lib import steps, box, table, doc, sbar
from common import outcomes

OUTCOMES = outcomes(7)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Pain is one of the main reasons that people ask for care, and it is easy to get wrong. The International Association for the Study of Pain (IASP) defines it as an unpleasant experience of the senses and the emotions, linked with real or possible tissue damage, or like the experience that such damage causes (Raja et al., 2020). The notes to that definition matter at the bedside. Pain is always personal. A person's report of pain should be respected. And a person who cannot speak can still be in pain (Raja et al., 2020).</p>
<p>Many clients already live with pain before you meet them. About 7.6 million people in Canada, or one in five, have chronic pain (Canadian Pain Task Force, 2021). This chapter covers how to assess pain, four ways to bring comfort without a drug, and how to keep a client safe when the plan includes an opioid.</p>
''' + box("canada", "What the evidence has changed", '''<ul>
<li><strong>Vital signs do not show pain.</strong> You may still hear, "Her pulse is normal, so it can't be a 9." In studies of adults, pain scores had no useful link to heart rate, blood pressure or breathing rate (Lord &amp; Woollard, 2011).</li>
<li><strong>The number is not the whole assessment.</strong> When one hospital began to treat by the pain score alone, serious oversedation from opioids more than doubled (Vila et al., 2005).</li>
<li><strong>Sedation comes first.</strong> Most clients become hard to keep awake before their breathing fails. Check sedation as carefully as you count breaths (Lee et al., 2015; Vila et al., 2005).</li>
<li><strong>A normal oxygen saturation can mislead.</strong> If a client is on extra oxygen, the saturation can stay normal while breathing becomes dangerously shallow (Fu et al., 2004).</li>
<li><strong>Cold is given in short sessions,</strong> with time between them for the skin to warm. It is not left on all afternoon (Houghton et al., 2010).</li>
<li><strong>Packs are not heated in a microwave on the unit.</strong> The temperature cannot be known or repeated (WA Country Health Service, 2026).</li>
</ul>''') + '''

<h2 id="bias">Bias in pain care</h2>
<p>Pain cannot be seen, so the person who assesses it must decide whether to believe it. This is where bias gets in.</p>
<ul>
<li><strong>Indigenous clients.</strong> The independent review of racism in British Columbia health care found that Indigenous patients were often assumed to be "drug-seeking". Their pain was played down or ignored, sometimes with the false idea that they feel pain differently (Turpel-Lafond, 2020). A national task force on chronic pain also heard from people of colour, Indigenous people and women whose pain was dismissed outright (Canadian Pain Task Force, 2021).</li>
<li><strong>Black clients.</strong> In United States emergency departments, Black patients were less likely than white patients to receive medication for acute pain (Lee, P., et al., 2019). In another study, half of a sample of white medical students and residents believed at least one false idea about the biology of Black people, such as thicker skin. Those who did rated a Black patient's pain lower and made less accurate treatment choices (Hoffman et al., 2016).</li>
<li><strong>People with sickle cell disease.</strong> In interviews in Canada, most of the people with this disease were Black. They described stigma in emergency departments, and some felt that they had to explain their pain before anyone took it seriously (Durgam et al., 2023). A sickle cell pain crisis needs fast treatment. For children, the Canadian Paediatric Society says to start pain medication within 30 to 60 minutes of arrival (Beck et al., 2022).</li>
<li><strong>Clients who use substances.</strong> People with opioid use disorder often have pain and withdrawal that are not well treated in hospital. They meet stigma, and may leave before their care is finished (Kleinman &amp; Thakrar, 2023). Substance use does not cancel pain. Section 18.5 has the signs of opioid withdrawal and what to do.</li>
</ul>
<p>Use the same steps, the same scale and the same follow-up for everyone. Then check yourself: "Would I have believed this, or acted faster, for someone else?" Watch your words as well. "Drug-seeking", "frequent flyer" and "claims to have pain" tell the next nurse not to believe the client. Chart what the client said, what you saw and what you did.</p>
''' + box("judge", "When a colleague does not believe the client", '''<p>You do not have to prove that pain is real before you act on it. Say what you know and what you need: "They rate it 8 and cannot take a deep breath. The last dose was 5 hours ago. I would like us to review the plan." If the pain is still not addressed, go to the charge nurse or the most responsible prescriber. Standing up for fair treatment is an entry-to-practice competency for both RNs and RPNs (CNO, {y:rn}, {y:rpn}).</p>''')
