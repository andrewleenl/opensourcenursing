from lib import steps, box, table, doc, sbar
from common import outcomes

OUTCOMES = outcomes(10)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Almost everyone finds it hard to talk about stool. A client who has not had a bowel movement for 5 days may say nothing until you ask. A client with a new stoma may watch your face the first time you look at it. Good bowel care takes skill with your hands. It also takes a calm voice, a closed door and no sign of disgust.</p>
<p>Know the route first (<a href="#fig-colon">{{ref:colon}}</a>). The colon takes up water as stool moves along. Stool that stays too long becomes hard and dry. Stool that leaves early, through an opening in the small bowel, is liquid and irritates the skin.</p>
{{fig:colon}}
''' + box("canada", "What the evidence has changed", '''<ul>
<li><strong>Phosphate enemas are not harmless.</strong> One hospital reported 11 older adults who became gravely ill after them. Eight had received 250 mL. That was a standard dose there, but it is about twice the 118 mL on the label in Section 10.3. Five of the 11 died (Ori et al., 2012). Never give a second one within 24 hours.</li>
<li><strong>Docusate does not work.</strong> In trials, this stool softener was no better than a placebo (Choosing Wisely Canada, 2024).</li>
<li><strong>Soapsuds and tap water enemas are not routine.</strong> Soap irritates the bowel lining, and repeated tap water enemas can upset fluid and electrolyte balance (Alberta Health Services, 2022).</li>
<li><strong>The rule about which end of a suppository goes first</strong> rests on one small study (Bradshaw &amp; Price, 2007). Where the suppository ends up matters more.</li>
<li><strong>For some clients with a spinal cord injury, removing stool by hand is everyday care,</strong> not a last resort. Leaving it out can cause an emergency (Royal College of Nursing, 2026).</li>
<li><strong>A high-output ileostomy is not treated with more water.</strong> Plain water can make it worse (Nightingale, 2022).</li>
</ul>''') + '''
<h2 id="who-may">Who may do what</h2>
''' + table("Table 10.2 Bowel skills and the law in Ontario", ["Skill", "Controlled act?", "What you need"], [
  ("Bowel routine, toileting, skin care", "No", "Competence and a care plan"),
  ("Emptying or changing a pouch", "No. Nothing goes into the stoma.", "Competence and a care plan"),
  ("Suppository, enema, rectal check, removing stool", "Yes: putting an instrument, hand or finger beyond the anal verge, the outer edge of the anus", "An order or directive, or authority to initiate. A prescription drug always needs an order."),
  ("Putting a finger, cone or catheter into a stoma", "Yes: putting an instrument, hand or finger into an artificial opening into the body", "An order or directive, or authority to initiate, plus added training"),
 ], "Sources: CNO ({y:scope}); O. Reg. 275/94, ss. 15 and 15.1. Employer policy can limit any of these.") + '''
<p>In some settings outside hospitals, a competent RN or RPN may <strong>initiate</strong> the acts in the last two rows. The regulation names the purpose: assessing the client, or helping them with health management activities, when this means putting an instrument or finger beyond the anal verge or into an artificial opening (O. Reg. 275/94, ss. 15, 15.1). You must also judge that the client's condition calls for it, and that the benefits outweigh the risks.</p>
<h2 id="rectal-screen">The rectal safety screen</h2>
<p>Do this before anything goes into the rectum: a suppository, an enema or a finger. If any answer is yes, <strong>stop, and talk with the prescriber before you insert anything</strong>.</p>
<ul>
<li><strong>Low white cells (neutropenia) or low platelets?</strong> Cancer treatment is the usual cause. BC Cancer (2018) says to avoid suppositories, enemas, rectal exams and stool removal, because of the risk of infection and bleeding.</li>
<li><strong>A blood thinner, or a bleeding disorder?</strong> A small tear can bleed for longer. Tell the prescriber before you insert anything, above all before you remove stool by hand.</li>
<li><strong>Signs of a bowel obstruction,</strong> such as vomiting, a swollen abdomen, severe cramps, and no stool or gas?</li>
<li><strong>Abdominal pain with no known cause? Before a laxative suppository or an enema, also nausea, vomiting or fever?</strong> These can be signs of appendicitis or an inflamed bowel. Health Canada's labelling standard says not to use a laxative when they are present, and this includes suppositories and enemas (Health Canada, 2009). A suppository that is ordered to treat a fever or vomiting is different (Section 12.10).</li>
<li><strong>Rectal bleeding, or surgery or injury to the bowel, rectum, anus or prostate</strong> in recent weeks?</li>
<li><strong>Active inflammation of the bowel, pelvic radiation, or a painful fissure, abscess or swollen hemorrhoids?</strong></li>
<li><strong>Active heart disease, such as a recent heart attack or an unstable heart rhythm?</strong> Stretching the rectum can slow the heart through the vagus nerve.</li>
<li><strong>An allergy</strong> to latex, peanut, soy, soap or a part of the product?</li>
</ul>
<p><strong>Also ask about a spinal cord injury at T6 or above.</strong> On its own, it does not stop the client's usual bowel care, which is often essential. But be ready for autonomic dysreflexia (Section 10.4).</p>
<p><strong>After hip surgery,</strong> check which side the client may lie on, and how far the hip may bend, before you position them.</p>
<p><strong>Is the spine unstable, or is the client on spinal precautions?</strong> Do not turn them alone, and do not bend the hips. Ask the prescriber first. Then use a team logroll that keeps the spine in line (Section 3.4; Royal College of Nursing, 2026).</p>
<p class="small">Sources: BC Cancer (2018); Ernstmeyer &amp; Christman (2023); Health Canada (2009); Niv et al. (2013); Royal College of Nursing (2026). Some of these are reasons for caution, and not a complete ban. The question about blood thinners is based on clinical judgment: no adult guideline that names them for these procedures was found in December 2026. The decision belongs to the prescriber and the team.</p>
''' + box("teach", "Consent, control and intimate care", '''<p>You will not always know who has lived through sexual violence, or who has been treated badly because of their body or gender. So give every client the same choices.</p>
<ul>
<li>Explain in plain words what you will touch, what they will feel and why. Ask, "Is it okay if I start?" Ask again before you go further.</li>
<li>Agree on a word or a raised hand that means stop. Then stop the moment they use it. Consent can be withdrawn at any time (CNO, {y:consent}).</li>
<li>Offer a support person or second staff member, and ask about the gender of the caregiver when you can.</li>
<li>Offer choices: position, timing, doing part of it themselves. Some clients prefer to insert their own suppository.</li>
<li>Ask which name, pronouns and words for body parts they use. Do not guess from the chart.</li>
<li>Cover everything that you do not need to see. Never say, "Just relax." Say, "Breathe out slowly. Tell me if you want me to stop."</li></ul>
<p>The chaperone, the right to stop and extra care after sexual abuse are all in current professional guidance on rectal procedures (Royal College of Nursing, 2026).</p>''')
