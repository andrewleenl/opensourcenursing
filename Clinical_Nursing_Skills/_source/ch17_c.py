from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
POL = "Agency policy"
N89 = "NICE (2018)"
AN = "Moore et al. (2013)"
COV = "Covidien (2013)"
SSN = "Scottish Stroke Nurses Forum (2014)"
TC = "Thrombosis Canada (2026c)"
NN = "Norfolk and Norwich University Hospitals (n.d.)"

STOCK = skill_open('''<p>A blood clot in a deep vein, usually in the leg, is a <strong>deep vein thrombosis (DVT)</strong>. If a piece breaks off and travels to the lungs, it is a <strong>pulmonary embolism (PE)</strong>. Together they are called <strong>venous thromboembolism (VTE)</strong>. Surgery and lying still both raise the risk.</p>
<p><strong>Anti-embolism stockings</strong> squeeze the leg gently, most at the ankle and less toward the top. Blood then moves faster in the veins. They are made for people who are in bed or who walk little. They are not the same as the stronger compression stockings that people buy for swollen legs or varicose veins.</p>''',
 "stockings need an order", '''<p>Putting on a stocking is not a controlled act, but <strong>it needs an order</strong> that gives the length (<a href="#fig-kneethigh">{{ref:kneethigh}}</a>) and which legs. The order follows a VTE risk assessment by the prescriber.</p>
<p>RNs, RPNs and trained care staff apply them. <strong>The nurse does the circulation check, the measuring and the skin checks.</strong> If you find a reason not to use them, do not apply them, and call the prescriber. The client then needs another kind of protection.</p>''',
 ["The order: knee or thigh length, which legs", "Tape measure, single-use or cleaned", "The maker's size chart", "Two stockings of the right size, and a second pair for wash day", "Soap, water and towel", "Non-slip socks or shoes"]) + '''
<h2 id="{ID}-evidence">What the evidence says</h2>
<p>This is a skill where practice is changing. Know both parts of the story.</p>
<ul>
<li><strong>Stockings alone do work.</strong> In 20 trials, mostly of surgery, DVT was found in 9% of legs or clients with stockings and 21% without (Sachdeva et al., 2018). Many trials were old. They found clots with a scan, and most of those clots gave no signs.</li>
<li><strong>Added to a blood thinner, they do little.</strong> In a British trial of 1,905 clients having planned surgery, VTE occurred in 1.7% with a blood thinner alone and 1.4% with a blood thinner and stockings. The blood thinner alone was not worse (Shalhoub et al., 2020).</li>
<li><strong>After a stroke, they do harm.</strong> Thigh-length stockings did not prevent DVT, and 5% of clients had skin breaks, blisters or dead skin, instead of 1% (CLOTS Trials Collaboration, 2009). Canadian and British guidelines both say not to use them after a stroke (Heart and Stroke Foundation of Canada, 2022; NICE, 2018).</li>
<li><strong>In Canada</strong>, a blood thinner is preferred for most clients at risk after general surgery. For clients who bleed easily, compression devices are the first choice. Knee-length stockings are for when there is no device (Thrombosis Canada, 2026c).</li></ul>
<p>So if a client has both a blood thinner and stockings, it is fair to ask, "Do we still need these?" Walking and the blood thinner matter more.</p>
{{fig:kneethigh}}
''' + box("safety", "Check these before the stockings go on", '''<p>Do not apply stockings, and call the prescriber, if the client has (Lim &amp; Davies, 2014; NICE, 2018; Thrombosis Canada, 2026c):</p>
<ul>
<li><strong>Poor arterial blood flow in the legs</strong>, known or suspected, or a bypass graft in the leg. Signs: no foot pulses, cold pale feet, pain in the calf when walking, or sores on the toes</li>
<li><strong>Loss of feeling</strong> in the feet or legs (neuropathy), for example from diabetes. The client will not feel a stocking that is too tight</li>
<li><strong>Fragile or damaged skin:</strong> dermatitis, a recent skin graft, gangrene. Open sores need a decision by an expert</li>
<li><strong>Severe swelling</strong>, or swelling or fluid in the lungs from heart failure</li>
<li><strong>A leg of unusual size or shape</strong> that no stocking fits, or an allergy to the material</li>
<li><strong>A new stroke</strong>, or a DVT that is suspected now</li></ul>
<p>If you are not sure about the blood flow, a trained person can measure the <strong>ankle-brachial index</strong>, which compares the pressure in the ankle and the arm (Section 6.8). A result under about 0.8 is a common warning line, but guidelines do not agree on one number (Team et al., 2019). Let the prescriber or a vascular expert decide.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 17.14 Measuring and applying anti-embolism stockings (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order. Say why, and ask for consent. The client lies down with bare legs. Morning, before getting up, is the best time.", "Legs swell during the day, and a swollen leg gives the wrong size.", "NHS Learning Hub (n.d.); " + STD),
 (True, "<strong>Check both legs first:</strong> foot pulses, colour, warmth, feeling, movement, swelling and skin, and look at the heels. Ask about leg pain when walking, diabetes and bypass surgery. Any reason in the box above: <strong>stop, and call the prescriber</strong>.", "Pressure on a leg with poor blood flow can kill skin and tissue.", N89 + "; Lim &amp; Davies (2014)"),
 (False, "<strong>Measure both legs.</strong> Widest part of the calf, and heel to just below the knee. For thigh length, add the widest part of the thigh, and the length to the fold of the buttock. Read the maker's chart. Write down both sizes.", "The wrong size does not work, or cuts in. The legs may need two different sizes.", N89 + "; NHS Learning Hub (n.d.)"),
 (False, "Wash and dry the legs. Skin cream needs time to soak in first. Never put a stocking on damp skin.", "Damp or greasy skin makes the fabric drag.", STD),
 (False, "Put your hand inside as far as the heel. Hold the heel, and turn the leg part inside out over it (<a href=\"#fig-applyaes\">{{ref:applyaes}}</a>).", "The foot goes in easily, and you do not have to drag the fabric up the leg.", NN),
 (False, "Ease the foot in. <strong>The heel sits in the heel pocket (<a href=\"#fig-heel\">{{ref:heel}}</a>).</strong> The toe opening lies under the toes.", "A turned heel puts the tightest part in the wrong place.", NN),
 (False, "Draw the stocking up, a little at a time, over the ankle and calf. Do not pull hard at the top.", "Pulling stretches the top, and it then slips and bunches.", NN),
 (True, "Smooth out every wrinkle (<a href=\"#fig-folds\">{{ref:folds}}</a>). <strong>Never roll or fold the top down.</strong>", "A roll acts like a tight band around the leg. It can stop the blood flow and cause sores.", "Lim &amp; Davies (2014), for the harm from a poor fit; NHS Learning Hub (n.d.); Nova Scotia Health (2025), for not folding the top; Norfolk and Norwich University Hospitals (n.d.)"),
 (False, "Knee length ends below the knee. Thigh length ends at the fold of the buttock. Too long means the wrong size.", "The wrong size presses or slips.", "Lim &amp; Davies (2014), for the harm from a poor fit; NHS Learning Hub (n.d.)"),
 (True, "<strong>Check the toes after a few minutes, and again each shift:</strong> colour, warmth, feeling and movement. Pain, numbness, cold toes or a change in colour: take it off now, and report.", "A stocking that felt fine can become too tight as the leg swells. On brown and black skin, look at the nail beds and soles, and compare both feet.", N89 + "; " + POL),
 (False, "Put non-slip socks or shoes over them. Teach: day and night, no rolling, call if it hurts, do not cross the legs.", "The fabric is slippery on a smooth floor.", NN + "; NHS Learning Hub (n.d.)"),
 (True, "<strong>Take them off every day</strong> to wash and look at the skin, for 30 minutes at most. Look 2 or 3 times a day, mainly at the heels and over bones, if the client moves little, has poor skin or has lost feeling.", "Pressure injuries hide under stockings. Nobody sees them until the stocking comes off.", N89 + "; " + NN),
 (False, "Measure again if a leg swells. Put on a clean pair when they are dirty. Ask each day if the client still needs them. Complete your after-care routine (Section 1.1), and document.", "The size changes with the leg.", N89),
]) + '''
<p class="small">Source note: For smoothing the stocking and not rolling it (step 9), we found no Ontario or Canadian nursing guideline in December 2026, only a patient guide from Nova Scotia about the top edge. Guidance from the United Kingdom is cited beside it.</p>
{{fig:applyaes}}
{{fig:heel}}
{{fig:folds}}
{{fig:frame}}
<h2 id="{ID}-stop">When stockings must come off</h2>
<p>Stop, and report, if you see marks that stay, blisters or a change in skin colour, mainly over the heels and bones, or if the client has pain (NICE, 2018). On dark skin, a pressure mark may look purple, blue or darker than the skin beside it. Feel for a warm, cool, hard or soft patch (Section 4.10). Ask for another method if the skin is hurt.</p>
''' + box("judge", "Many clients take them off", '''<p>In studies, 30% to 65% of people did not wear their stockings as planned (Lim &amp; Davies, 2014). They are hot, tight and hard to put on. Do not scold. Ask what bothers the client, check the size, and fix what you can. If they say no, that is their right. Tell the prescriber, so that they can choose another method, and chart the refusal as it is. A charted stocking that lies in the drawer protects nobody.</p>''') + box("life", "stockings at every age", '''<ul>
<li><strong>Children:</strong> clots are less common before the teen years, and adult sizes do not fit. Use them only if a pediatric team orders them.</li>
<li><strong>Pregnancy and after birth:</strong> the risk of clots is higher. Legs swell, so measure again often.</li>
<li><strong>Older adults:</strong> thin skin, poor arteries and weak hands are all more common. Look at the heels twice a day or more. Someone has to be able to put the stockings on at home (<a href="#fig-frame">{{ref:frame}}</a> shows one aid), or they will not be worn.</li>
<li><strong>Long-term care:</strong> old orders stay on the chart for years. Ask what the stockings are for.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> toes that stay cold, numb or a different colour after you take the stocking off; a new swollen, warm or painful calf; sudden shortness of breath or chest pain.</li>
<li><strong>Before you apply them:</strong> missing foot pulses, loss of feeling, broken skin, severe swelling.</li>
<li><strong>The same shift:</strong> marks or blisters; no size that fits; a client who will not wear them.</li></ul>
''' + sbar("\"Hello, Dr. Lindqvist. This is Farrah, RPN on the surgical unit, about Mr. Tremblay-Roy. I have not put on his stockings.\"",
 "\"He had a bowel repair this morning. Knee-length stockings are ordered. He is 74, smokes, and has had diabetes for 20 years.\"",
 "\"I cannot feel a pulse in his left foot. The foot is cool, and he cannot feel my touch on his toes. He says that his calf hurts when he walks one block.\"",
 "\"I think that stockings are not safe for him. Could you review his clot prevention, and look at the circulation in his left leg?\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("0730 Knee-length anti-embolism stockings ordered, both legs. Consent given. Pedal pulses present and equal, feet warm, feeling intact, skin whole, no edema. Calf R 38 cm, L 37 cm; heel to knee 43 cm both; size M per chart, both legs. Applied, heels in place, no wrinkles. 0745 Toes warm, pink, moves and feels all; no pain. Taught: wear day and night, do not roll, call for pain or numbness; client repeated back. Non-slip socks on. ——— F. Siddiq, RPN")

SCD = skill_open('''<p>A <strong>sequential compression device (SCD)</strong> is a pump joined to sleeves around the legs (<a href="#fig-scd">{{ref:scd}}</a>). The sleeves fill with air in order, from the ankle upward, and then empty. Each squeeze pushes blood toward the heart, a little like walking does. You may also hear the name <strong>intermittent pneumatic compression (IPC)</strong>.</p>
<p>An SCD helps only while it is on the legs and running. Most of the skill is keeping it there.</p>''',
 "compression devices need an order", '''<p>Applying an SCD is not a controlled act, but <strong>it needs an order</strong>. The order says which legs, knee or thigh length, and when to stop. Some agencies have a directive that lets nurses start it after a risk assessment.</p>
<p>RNs and RPNs apply it. Other trained staff may put the sleeves back on. <strong>The nurse checks the circulation and skin before the first use and during every shift.</strong></p>''',
 ["The order", "Pump, with a charged battery and a tested cord", "Sleeves of the right size, for one client only", "Tape measure and the maker's size chart", "Thin stocking or liner, if your agency uses one", "Non-slip footwear, and a walker if needed"]) + '''
<h2 id="{ID}-evidence">What the evidence says</h2>
<ul>
<li><strong>With a blood thinner or without.</strong> Both together prevent more clots in the legs than a blood thinner alone, and here the evidence is strong. Adding a blood thinner to a device also seems to help, but it causes more bleeding (Kakkos et al., 2022).</li>
<li><strong>High risk of bleeding.</strong> A device is the first choice when a blood thinner is not safe yet (Thrombosis Canada, 2026c). American hematologists also prefer a device to stockings, with very low certainty (Anderson et al., 2019).</li>
<li><strong>After a stroke.</strong> For clients at high risk, the Canadian guideline starts thigh-length sleeves or a blood thinner on the day of admission. The sleeves stop when the client walks alone, goes home, is harmed by them, or after 30 days (Heart and Stroke Foundation of Canada, 2022).</li>
<li><strong>Time on the legs.</strong> Aim for at least 18 hours a day (Gould et al., 2012). In one hospital study, the mean was 12.9 hours (Davis et al., 2024).</li>
<li><strong>Falls.</strong> In a review of reported falls, 0.45% had to do with an SCD, so they are rare. But 69% of those happened when the client was trying to get to the toilet (Boelig et al., 2011).</li></ul>
{{fig:scd}}
''' + box("safety", "Do not start the pump, and call the prescriber, if", '''<ul>
<li><strong>the client has, or may have, a clot in the leg now:</strong> new swelling, pain or warmth in one calf. Squeezing could push the clot toward the lungs</li>
<li>arterial blood flow is poor: no foot pulses, cold feet, sores on the toes</li>
<li>feeling in the legs is lost, and the prescriber does not know. Numbness is expected after a spinal or epidural, and after some strokes. Then apply the device as ordered, and look at the skin more often</li>
<li>there is severe swelling, or fluid in the lungs from heart failure</li>
<li>the skin under the sleeve is broken, infected or newly grafted, or the leg has a swollen, tight muscle compartment</li></ul>
<p>Sources: Covidien (2013), the manual of one common pump; Moore et al. (2013); Thrombosis Canada (2026c). The manual lists loss of feeling and infection as reasons for caution, and not as a complete bar. Let the prescriber decide. Read the manual of your own pump.</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 17.15 Applying a sequential compression device (★ critical step)", [
 (False, "Complete your before-care routine (Section 1.1), with two identifiers.", "Sets up safe care.", "Section 1.1"),
 (False, "Check the order. Explain the squeezing and the noise. Ask for consent.", "People who know what to expect keep the device on.", AN),
 (True, "<strong>Check both legs first:</strong> pulses, colour, warmth, feeling, movement, swelling and skin. <strong>Any reason in the box above</strong>, such as a swollen or sore calf, no foot pulse or broken skin: stop, and call the prescriber.", "Squeezing can move a clot, or harm a leg with poor blood flow. You also need a baseline.", COV + "; " + AN + "; " + TC),
 (False, "Measure as the maker says, and choose the sleeve. Knee length is usual.", "One size does not fit all. Knee length works as well as thigh length after surgery. After a stroke, use thigh length.", AN + "; Heart and Stroke Foundation of Canada (2022)"),
 (False, "Hang the pump on the footboard. Plug it in. Run the cord and tubing where nobody walks.", "The pump must not fall, and nobody may trip.", COV),
 (False, "Lay the open sleeve under the bare leg or thin stocking. Follow the marks for the ankle and the back of the knee. Leave the kneecap free.", "The air chambers squeeze in the right order only if the sleeve is in the right place.", "The maker's instructions"),
 (False, "Close it so that <strong>two fingers fit between the sleeve and the leg</strong>, at the top and at the bottom.", "Too tight harms skin and nerves. Too loose does not move blood.", AN),
 (False, "Join the tubing until it clicks. No kinks, and no tubing under the leg.", "Tubing under a leg causes a pressure injury.", STD),
 (False, "Turn it on. <strong>Stay for one full cycle.</strong> Both sleeves fill and empty, and the client has no pain. Leave the <strong>alarms on</strong>.", "A light on the pump does not prove that both legs are being squeezed.", STD + "; the maker's instructions"),
 (True, "Say it clearly: <strong>\"Do not walk with these on. Call me, every time.\"</strong>", "The tubing ties the legs to the bed. Clients fall on the way to the toilet.", AN + "; Boelig et al. (2011)"),
 (True, "Call bell in reach.", "The client cannot call you without it.", AN + "; Boelig et al. (2011)"),
 (False, "Ask the client to repeat it.", "If the client can say it back, they have heard it.", AN + "; Boelig et al. (2011)"),
 (False, "To walk or wash: pump off, <strong>both sleeves off</strong>. When the client is back in bed or in the chair, sleeves on and pump on at once. Aim for at least 18 hours a day.", "The effect ends soon after the pump stops.", "Gould et al. (2012); " + AN),
 (True, "<strong>Take the sleeves off at least every 8 hours</strong>, and look at the skin, heels, pulses, feeling and movement. Look more often if the client has diabetes or poor circulation.", "Sweat and pressure damage the skin under the sleeve.", SSN + "; " + COV + "; " + AN),
 (False, "If it alarms, look at the client first, then the tubing, the fit and the plug. Ask each day if it is still needed. Complete your after-care routine (Section 1.1), and document the hours.", "An alarm that is silenced and not fixed means no protection.", STD),
]) + '''
{{tab:fit}}
{{tab:walkscd}}
<p>The squeezing should feel firm and should not hurt. Some clients cannot sleep because of it. Try a new position, a thin liner for sweat, and a check of the size. If the device stays off for more than about 2 hours, call the prescriber before you restart it, if your policy says so (Moore et al., 2013). A clot may have formed in the meantime.</p>
''' + box("judge", "Walking does not replace the device yet", '''<p>"She walked to the bathroom, so she does not need it." A short walk is good, but it is a few minutes in a day of 24 hours. Use the device whenever the client is in bed or in the chair, until the order ends. The prescriber decides when the client walks enough.</p>''') + box("life", "compression devices at every age", '''<ul>
<li><strong>Children:</strong> small sleeves exist, mainly for teenagers and long operations. Follow the pediatric order.</li>
<li><strong>Pregnancy and Caesarean birth:</strong> many hospitals start the device before surgery, and stop it when the client walks well. Take the sleeves off before the client gets up to hold the baby.</li>
<li><strong>Older adults:</strong> confusion and night trips to the toilet make falls more likely. Offer the toilet often. If a client keeps pulling the sleeves off or gets up alone, report it. The device may now do more harm than good.</li>
<li><strong>Larger legs:</strong> extra-large sleeves exist. Do not close a small one with tape.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul><li><strong>Right away:</strong> sudden shortness of breath, chest pain or low oxygen (call the rapid response team); a new swollen, warm or painful calf (pump off, sleeves off that leg); a foot that is cold, numb or a different colour; growing pain in the calf.</li>
<li><strong>The same shift:</strong> broken skin, no sleeve that fits, a device that was off for hours, or a client who refuses.</li></ul>
''' + sbar("\"This is Renaud, RN on 3 South. Ms. Iwasaki has a new swollen left calf. I have turned off her compression device.\"",
 "\"She had spine surgery 2 days ago. She has no blood thinner because of the bleeding risk. The device has been on both legs.\"",
 "\"The left calf is 3 cm bigger than the right, warm and sore. She is breathing well: rate 16, oxygen 97% on room air.\"",
 "\"Please see her now, and order an ultrasound if you agree. She is staying in bed with the sleeves off until I hear from you.\"") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("1600 Knee-length SCD applied both legs as ordered. Before: pedal pulses 2+ and equal, feet warm, feeling and movement intact, skin whole, calves equal and soft. Two fingers fit at top and bottom of each sleeve. One full cycle watched, both sleeves fill, no pain. Alarms on. Taught to call before getting up; client repeated back. 1830 Off 20 min to walk to bathroom with 1 assist, back on, cycle seen. 2400 Skin check: no marks. On 7 h 40 min of 8 h. ——— R. Gauthier, RN")
