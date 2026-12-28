from lib import steps, box, table, doc, sbar
from common import outcomes, INITIATE

OUTCOMES = outcomes(14)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>An intravenous (IV) line goes straight into the blood. That is why it helps so quickly, and why mistakes cannot be taken back. A tablet that was given in error can sometimes be stopped in the stomach. A drug that was pushed into a vein cannot.</p>
<p>An IV is also easy to overuse. In published studies, between 35% and 50% of peripheral catheters failed before treatment was finished (Zingg et al., 2023). Each one is a hole in the skin that germs can use. So begin every shift with two questions: <strong>does this client still need an IV,</strong> and <strong>is it working?</strong> If the client can drink and swallow pills, ask the prescriber about changing to the oral route.</p>
''' + box("canada", "What the evidence has changed", '''<ul>
<li><strong>Catheters are no longer changed only because of the date.</strong> Many agencies now change a peripheral IV when there is a reason to. The evidence is not settled, so read the box in Section 14.10 (Charles et al., 2026).</li>
<li><strong>Forearm before hand or elbow.</strong> The bend of the elbow and the wrist are poor places for a catheter that stays in (Gorski, 2024; Pittiruti et al., 2023).</li>
<li><strong>Tubing can stay longer.</strong> A set that runs without a break, with no blood or lipids in it, can be used for up to 7 days (Buetti et al., 2022).</li>
<li><strong>Saline is enough.</strong> A peripheral IV is locked with 0.9% sodium chloride, not heparin (Gorski, 2024).</li>
<li><strong>Never dilute a drug in a flush syringe.</strong> The label on that syringe still says "saline" (Institute for Safe Medication Practices [ISMP], 2015).</li>
<li><strong>The arm on the side of breast surgery is not banned forever.</strong> A fistula arm is (Section 14.1).</li>
</ul>
<p>Ontario has its own guideline. The Registered Nurses' Association of Ontario makes nine recommendations on vascular access. They cover teaching clients, hands-on education for staff, blood samples, a daily review of each peripheral device, tools that show the veins, and pain management (Buchanan et al., 2024). Canada also has a national guideline, the <em>Canadian Vascular Access and Infusion Therapy Guidelines</em> (Canadian Vascular Access Association, 2024). It is sold and not free, so this chapter does not quote it. Ask if your library or unit has a copy. This chapter also uses two guidelines from the World Health Organization [WHO] (2024, 2026).</p>''') + '''
<h2 id="law">Who may do what</h2>
<p>Putting a needle or catheter into a vein is a procedure below the dermis. Giving a fluid or drug through it is giving a substance by injection. Both are controlled acts, so both need authority (CNO, {y:scope}; O. Reg. 275/94, s. 14). Table 14.2 shows where that authority comes from. ''' + INITIATE + '''</p>
''' + table("Table 14.2 Authority for IV skills in Ontario", ["Skill", "Hospital", "Outside a hospital"], [
 ("Start a peripheral IV", "Order or directive, always.", "Order or directive, <strong>or</strong> a competent RN or RPN may initiate it, only with 0.9% sodium chloride, only to get access and keep it open, and only when the person needs medical attention and waiting is likely to harm them (ss. 15 and 15.1)."),
 ("Take a blood sample from a vein", "Order or directive, always.", "Order or directive, always. Blood sampling is not on the initiation list."),
 ("Fluids, IV medications, flushes", "Order or directive.", "Order or directive."),
 ("Blood transfusion", "Order, and informed consent.", "Order, and informed consent."),
 ("Look at an IV, stop a problem infusion, remove a peripheral IV", "Not a controlled act. Know why the IV is there before you take it out.", "Same."),
], "Sources: CNO ({y:scope}); O. Reg. 275/94, ss. 14 to 15.1. An employer can allow less than the law allows, and never more.") + '''
<p><strong>Starting, and choosing the fluid, are two acts.</strong> The initiation list covers the venipuncture. The saline itself is also a drug that someone must prescribe. A change to the Controlled Acts regulation in 2025 fills that gap for RNs. An RN in the General Class may prescribe 0.9% sodium chloride for this one use: to start a peripheral IV and keep it open (O. Reg. 107/96, s. 7.15). That section names RNs only. An RPN who wants to initiate an IV needs to know how the employer covers the saline, such as with a directive. Neither rule lets a nurse add a drug, run a fluid bolus, or skip an order in a hospital.</p>
<p><strong>RN or RPN?</strong> The same law applies to both. What differs is the client and the employer. An RPN can care for IV therapy on their own when the client's condition is less complex and more predictable, and works with an RN when it is not (CNO, {y:rpn}). Many employers limit IV push, central lines and starting blood to nurses with extra certification. Read your policy before your first shift. As a student, you also need your school's permission and the supervision it requires.</p>

<h2 id="habits">Six habits for every line</h2>
<ol>
<li><strong>Clean hands, then scrub the hub.</strong> Rub the needleless cap hard with an alcohol or chlorhexidine-alcohol wipe, and let it dry, every time. Sources do not agree on the time. A North American infection control guideline says at least 5 seconds (Buetti et al., 2022). Island Health (2021) says 15 seconds, and Ireland's national guidance says at least 15 seconds (Health Service Executive [HSE], 2026). This book uses <strong>15 seconds</strong>, because it meets all of them.</li>
<li><strong>Trace the line.</strong> Follow the tubing with your hand from the client to the bag before you connect, start or change anything.</li>
<li><strong>Look and feel before you use it.</strong> Check the site, ask about pain, and flush.</li>
<li><strong>Label.</strong> Label the bag, each line and every syringe that leaves your hand.</li>
<li><strong>Check that fluids and drugs can mix.</strong> If you cannot find out, treat them as incompatible (Island Health, 2021).</li>
<li><strong>Never force it.</strong> If a line will not flush, find out why.</li>
</ol>
''' + box("safety", "Potassium chloride is never an IV push", '''<p>Concentrated potassium chloride that is injected undiluted can stop the heart. A client in an Ontario hospital died this way in 2002 (U &amp; Hyland, 2002). It must always be diluted, and an order for "KCl IV now" or "KCl bolus" is incomplete: the dose, the fluid, the volume and the rate must all be there (Institute for Safe Medication Practices Canada [ISMP Canada], 2005). The Canadian label says that potassium salts should never be given by IV push (Baxter Corporation, 2018b). Use the premixed bags from pharmacy, run them on a pump, and give potassium by mouth when the client can take it. If you find a vial of concentrate on a ward, do not use it. Call pharmacy.</p>''') + '''
<p>Other chapters that you will need with this one: medication checks (Sections 12.1 and 12.2), drawing up (Sections 13.1 to 13.3), intake and output (Section 8.3), and sharps (Section 2.8). For practice with the mathematics, use <em>Survival Math</em> on this site: <a href="../Survival_Math/SM10_IV_Pump_Rates_and_Infusion_Time.html">pump rates</a> and <a href="../Survival_Math/SM11_Gravity_Drip_Rates.html">gravity drip rates</a>.</p>
'''
