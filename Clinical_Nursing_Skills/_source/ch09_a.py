from lib import steps, box, table, doc, sbar
from common import outcomes

OUTCOMES = outcomes(9)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Passing urine is private. Most people have done it alone, behind a closed door, since early childhood. When illness takes that away, how you help matters as much as what you do. A call bell that is answered quickly, a warm bedpan and a closed curtain protect a person's dignity. They can also prevent falls, skin damage and infection.</p>
<p>The urinary catheter is one of the most common devices in health care, and one of the most overused. At one Toronto hospital, 18% of inpatients had a catheter, and 69% of those had no guideline-based reason for it (Choosing Wisely Canada, 2019). Every catheter is also a path for bacteria. Each day that a catheter stays in brings a 3% to 7% risk of bacteria in the urine, and the number of days is the most important risk factor for infection (Patel et al., 2023). So the best catheter skill is knowing when <em>not</em> to use one. The first three skills in this chapter, and the last, help you to avoid a catheter. The others show you how to insert, look after and remove one safely.</p>
''' + box("canada", "What the evidence has changed", '''<ul>
<li><strong>Catheters come out sooner.</strong> Nurse-led removal protocols are recommended. A medical directive at a Toronto hospital cut the number of catheters on medical units by half (Choosing Wisely Canada, 2019; Patel et al., 2023).</li>
<li><strong>Scan before you catheterize.</strong> A bladder scanner is preferred to a catheter for finding out whether urine is being retained (Chrouser et al., 2024).</li>
<li><strong>In and out is better than staying in.</strong> Intermittent catheterization is preferred to an indwelling catheter for most urinary retention (Campeau et al., 2020; Chrouser et al., 2024).</li>
<li><strong>A very full bladder can be drained without stopping.</strong> You may still see nurses clamp the catheter after a set volume. A review of the trials found no benefit (Wu et al., 2022).</li>
<li><strong>No clamping before removal.</strong> "Bladder training" by clamping an indwelling catheter makes little or no difference (Ellahi et al., 2021).</li>
<li><strong>Balloons are not tested first, and are emptied without suction.</strong> Both older habits can damage the balloon (Geng et al., 2024; Saskatchewan Health Authority [SHA], 2025).</li>
<li><strong>Cloudy or smelly urine is not a reason for a urine test.</strong> Test for infection when the client has symptoms (Choosing Wisely Canada, 2025; Public Health Ontario, 2019).</li>
</ul>''') + '''

<h2 id="need">Does this client need a catheter?</h2>
<p>An indwelling catheter needs a reason that stands up every day. Accepted reasons include (Choosing Wisely Canada, 2019; SHA, 2025):</p>
<ul>
<li>urinary retention or obstruction that other methods cannot manage</li>
<li>accurate hourly urine output in a client who is critically ill</li>
<li>certain operations, for as short a time as possible</li>
<li>an open wound over the sacrum or perineum in a client who is incontinent</li>
<li>a long period lying still because of injury, such as an unstable spine, or a broken pelvis once an injury to the urethra has been ruled out</li>
<li>comfort at the end of life, if the client wants it.</li>
</ul>
<p>These are <strong>not</strong> reasons: incontinence alone, immobility alone, taking a diuretic, confusion, a busy shift, or a urine specimen from a client who can void (SHA, 2025). Table 9.2 gives other choices.</p>
''' + table("Table 9.2 Before you reach for an indwelling catheter", ["Problem", "Try this first", "Where to look"], [
 ["Cannot get to the bathroom in time", "Prompt help, a toileting plan, a commode or urinal at the bedside", "Sections 9.1 and 9.2"],
 ["Has not voided, or may not be emptying the bladder", "Help to sit or stand, privacy, then a bladder scan", "Sections 9.2 and 9.3"],
 ["Urinary retention shown on a scan", "Intermittent catheterization", "Section 9.4"],
 ["Incontinence that cannot be managed by toileting", "Pads with prompt changes and skin care, or an external catheter", "Sections 4.2 and 9.9"],
 ["Urine output must be measured", "Urinal, collection container in the toilet, or weighed pads, unless hourly volumes are needed", "Chapter 8"],
]) + '''
<h2 id="dignity">Intimate procedures: consent, trauma and gender</h2>
<p>A catheter is put into a very private part of the body, often by a stranger, while the client lies in a position that makes them feel helpless. For a person who has lived through sexual violence, it can feel like the event happening again (Schachter et al., 2009). You will often not know who they are, so use this approach with everyone:</p>
<ul>
<li><strong>Explain, then ask.</strong> Say what you will do, why, what it will feel like, and what the other choices are. Consent must be informed, and the client can withdraw it at any time, even halfway through (CNO, {y:consent}). If the client cannot consent, ask the substitute decision-maker. An emergency is the exception (Section 1.3).</li>
<li><strong>Offer control.</strong> "Who would you like in the room? Would you like me to tell you each step, or to talk about something else? Put your hand up, and I will stop."</li>
<li><strong>Expose as little as possible,</strong> for as short a time as possible. Set up everything before you uncover the client.</li>
<li><strong>Avoid words that echo abuse.</strong> "Let your knees fall apart when you are ready" is better than "open your legs" or "just relax".</li>
<li><strong>Stop if you see distress:</strong> freezing, holding the breath, crying, going silent. Cover the client, and ask what would help.</li>
</ul>
<h3>Anatomy is not gender</h3>
<p>This chapter uses <strong>female</strong> and <strong>male</strong> only to describe the length and path of the urethra, because catheter technique depends on them. They do not tell you the client's gender. A transgender man may have a vulva, and a transgender woman may have a penis. Ask everyone the same respectful questions: "What name and pronouns do you use? What words do you use for this part of your body? Have you had any surgery on your genitals, bladder or prostate?"</p>
<p>Genital surgery can change the urethra. It is shorter after a <strong>vaginoplasty</strong> (surgery to create a vagina), and the prostate usually remains. After surgery that lengthens the urethra to create a penis, narrowing (stricture) and openings to the skin (fistulas) are common problems, and can appear years later (Jackson et al., 2024). If the client has had this surgery, do not go ahead on your own. Talk to the prescriber or urology first.</p>
''' + box("scope", "The legal picture in three lines", '''<ol>
<li><strong>Bedpans, toileting, catheter care and sheath catheters</strong> are not controlled acts. For an external device on a vulva, see Section 9.9.</li>
<li><strong>Catheterization is a controlled act:</strong> putting an instrument beyond the opening of the urethra. In a hospital it always needs an order or directive. Elsewhere, a competent RN or RPN may initiate it, for a purpose that the regulation names (Section 9.4).</li>
<li><strong>Bladder scanning uses ultrasound, which is also controlled.</strong> Since January 1, 2026, RNs and RPNs may use it without an order for routine nursing assessment (O. Reg. 107/96, s. 7.14). See Section 9.3.</li>
</ol>''')
