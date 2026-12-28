from lib import steps, box, table, doc, sbar, skill_open

STD = "Standard nursing practice"
DM = "Doyle &amp; McCutcheon (2015)"
FIT = "Berard et al. (2020)"
PHO = "PHO (2020)"
PIDAC = "PIDAC (2026)"
CIG = "PHAC (2026b)"
MED = "CNO ({y:medication})"
CEF = "Fresenius Kabi Canada (2022)"
LILLY = "Eli Lilly Canada (2021)"
NOVO = "Novo Nordisk Canada (2024)"
NSH = "Nova Scotia Health Pharmacy &amp; IWK Drug Information Service (2024)"
HLBC = "HealthLink BC (2023)"
KOC = "Koczmara et al. (2004)"

VIAL = skill_open(
 '<p>A <strong>vial</strong> is a glass or plastic container with a rubber stopper (<a href="#fig-vial_insulin">{{ref:vial_insulin}}</a>). It may hold one dose or many. A vial is sealed. If you only take fluid out, a vacuum forms and pulls back on the plunger. So you first add air, equal to the dose. Then the fluid comes out easily.</p>{{fig:vial_insulin}}',
 "drawing up from a vial", '''<p>RNs and RPNs both draw up from vials. You need the order, and you need to know the drug. Some doses must be made by pharmacy, such as chemotherapy. Ask pharmacy when the vial in your hand does not match the order.</p>''',
 ["Order and medication administration record (MAR)", "Vial of medication", "Syringe of the right size", "Needle: a blunt fill needle, or the safety needle that you will inject with, as agency policy says", "70% alcohol swabs", "Sharps container", "Medication label for the syringe"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 13.3 Drawing up medication from a vial (★ critical step)", [
 (False, "In a clean, quiet place, do steps 1 to 4 of Table 12.6: check the record, the order and the MAR, and clean your hands. Prepare for <strong>one client at a time</strong>. Plan the route, the site and the needle (Table 13.2).", "The client should not wait, uncovered, while you prepare. The before-care routine comes at the bedside.", "Section 12.1"),
 (True, "<strong>Compare the vial with the order and the MAR:</strong> medication, concentration, route and expiry date.", "Vials look alike. Once the drug is in a syringe, no one can tell what it is.", CIG + "; " + PHO),
 (True, "Look at the fluid. For a multi-dose vial, check the name and the date opened.", "A change in the look, or a vial opened too long ago, means that you do not use it.", CIG + "; " + PHO),
 (True, "Work out the volume: dose ordered ÷ concentration on the label. Get a second check for a high-alert medication.", "A second nurse who does the sum alone can catch your error.", "ISMP Canada (2005)"),
 (False, "Clean your hands. Take the cap off a new vial. <strong>Scrub the stopper</strong> with an alcohol swab, and let it dry.", "The cap keeps dust off, but the stopper under it is not sterile.", PHO + "; " + CIG),
 (False, "Attach the needle. Pull back the plunger to draw in air equal to the dose.", "Equal air keeps the pressure in the vial even.", FIT + "; " + LILLY),
 (False, "Stand the vial upright. Push the needle through the centre of the stopper. Push the air into the space above the fluid.", "Air pushed into the fluid makes bubbles.", NOVO + "; " + DM + ", for the bubbles"),
 (False, "Turn the vial upside down. <strong>Keep the needle tip under the fluid.</strong> Pull back slowly to a little more than the dose (<a href='#fig-withdraw_dose'>{{ref:withdraw_dose}}</a>).", "A tip above the fluid draws in air.", "Immunize Canada (2022); " + LILLY),
 (True, "Hold the syringe at eye level. Tap out the bubbles, and push the plunger to the <strong>exact dose</strong>. Read it at the edge of the rubber seal nearest the needle.", "Bubbles take the place of medication. This is the last time the dose can be measured against a full vial.", FIT + "; " + LILLY + "; " + KOC),
 (False, "Take the needle out of the vial. Change it if it touched anything, or if you used a fill needle. Keep a new needle capped until you inject. For a vaccine, keep the same needle unless it is damaged or contaminated.", "Studies do not agree on whether a new needle hurts less.", "Ayinde et al. (2021); " + CIG),
 (True, "<strong>Never go back into a vial with a used needle or syringe.</strong> Never leave a needle in the stopper.", "A trace of one client's blood can infect the next. A needle left in place is an open door for germs.", PHO + "; " + PIDAC),
 (False, "<strong>Label the syringe:</strong> client, medication, dose, volume and time. Write the client's name and the date on a new multi-dose vial. Discard a single-dose vial.", "No one can tell what is in a syringe by looking at it. Without a date, no one knows when the vial must be thrown out.", "Section 12.1, for the label; " + PHO + ", for the vial"),
 (False, "Take the labelled syringe to the client right away, and give the dose (Table 13.11 or 13.13).", "A syringe that waits can go to the wrong client, or grow germs.", CIG)]) + '''
<p class="small">Source note: vaccines can differ from step 6. For a multi-dose vaccine vial, Immunize Canada (2022) says not to push air in first, because a little vaccine can spray out and be lost each time. Follow the label of the vaccine and your agency's policy.</p>
{{fig:withdraw_dose}}
''' + box("life", "small doses for small clients", '''<ul>
<li><strong>Infants and children:</strong> a dose is often a fraction of a millilitre. Use a 1 mL syringe, so that you can read the scale. Get a second check of the sum and of the measured dose.</li>
<li><strong>Older adults:</strong> doses are often lower for weak kidneys or a small body. If the volume looks large for the client, stop and check the order.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li><strong>To pharmacy:</strong> a vial that is cracked, cloudy when it should be clear, or not the concentration on the MAR. Keep the vial.</li>
<li><strong>To the prescriber:</strong> an order that is not clear or complete, or a dose that does not fit the client. Do not give it until the order is fixed (CNO, {y:medication}).</li>
<li><strong>To the nurse in charge:</strong> any error or near miss, even if you caught it in time (CNO, {y:medication}). A vial with no date is worth reporting too.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
<p>Drawing up is charted as part of the injection. If part of the dose is discarded or a problem stops you, chart that too.</p>
''' + doc("2026-10-06 1420 Ketorolac 15 mg IM due. Drawn up from single-dose vial 30 mg/mL: 0.5 mL. Remaining 0.5 mL discarded. Given IM, right ventrogluteal. Pain 6/10 before dose. 1500 Pain 3/10. Site clean, no swelling. ——— Amara Osei, BScN student") + '''
<p>Practise the arithmetic in the injections topic of <a href="../Survival_Math/SM06_Injections.html"><em>Survival Math</em></a>.</p>
'''

AMPULE = skill_open(
 '<p>An <strong>ampule</strong> is a sealed glass container with a narrow neck. You snap it open (<a href="#fig-ampule">{{ref:ampule}}</a>). Bits of glass can fall into the medication. A <strong>filter needle</strong> has a 5 micron filter in its hub, which traps them as you draw up (<a href="#fig-filter_needle">{{ref:filter_needle}}</a>). An open ampule has no seal, so you do not add air. Discard any medication that is left.</p>{{fig:ampule}}',
 "drawing up from an ampule", '''<p>RNs and RPNs both use ampules. Many emergency and controlled medications come this way. If you draw up part of a controlled drug, a second nurse must watch you discard the rest (Section 12.2).</p>''',
 ["Order and MAR", "Ampule of medication", "Syringe of the right size", "Filter needle (or filter straw)", "Safety needle for the injection", "Alcohol swab", "Gauze square or an ampule opener", "Medication label for the syringe", "Sharps container"]) + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 13.4 Drawing up medication from an ampule (★ critical step)", [
 (False, "In a clean, quiet place, do steps 1 to 4 of Table 12.6: check the record, the order and the MAR, and clean your hands. Prepare for <strong>one client at a time</strong>. Plan the route, the site and the needle (Table 13.2).", "The client should not wait, uncovered, while you prepare. The before-care routine comes at the bedside.", "Section 12.1"),
 (True, "<strong>Compare the ampule with the order and the MAR:</strong> medication, concentration, route and expiry date. Work out the volume.", "The print is small and curves around the glass. The same drug can come in two strengths.", CIG + "; " + MED),
 (False, "Tap the top, or swirl the ampule, until all the fluid is below the neck.", "Fluid left in the top is lost when you snap it.", "Novartis Pharmaceuticals Canada (2026)"),
 (False, "Wipe the neck with an alcohol swab. Let it dry.", "Germs sit where the glass will break.", STD),
 (False, "Wrap the neck in gauze, or use an opener. Snap the top <strong>away from you</strong> and from others.", "This protects your fingers and everyone's eyes.", STD),
 (True, "<strong>Draw up with a filter needle.</strong>", "Without a filter, glass was found in 22% to 56% of ampules in one study. With a filter, there was none.", "Preston &amp; Hegadoren (2004)"),
 (False, "Tilt the ampule. Keep the needle off the rim. Do not add air.", "Keeps the needle clean and the fluid in the ampule.", "Preston &amp; Hegadoren (2004)"),
 (True, "<strong>Take off the filter needle. Attach the needle that you will inject with.</strong>", "The glass is now in the filter. If you inject through it, you push the glass into the client.", "Preston &amp; Hegadoren (2004); " + DM),
 (False, "Push out the bubbles. Check the dose at eye level.", "Some fluid stayed in the filter needle, so the volume has changed.", "Novartis Pharmaceuticals Canada (2026); " + DM + ", for the change in volume"),
 (False, "Put the ampule, the glass top and what is left of the drug in the sharps container, as agency policy says.", "Broken glass is a sharp. An ampule is used once.", PIDAC),
 (False, "<strong>Label the syringe</strong>, and keep the new needle capped until you inject. Take it to the client right away, and give the dose (Table 13.11 or 13.13).", "An open ampule and a waiting syringe are not sterile for long.", "National Association of Pharmacy Regulatory Authorities (2016); Institute for Safe Medication Practices Canada (ISMP Canada, 2023)")]) + '''
<p class="small">Source note: no Ontario or Canadian nursing guideline that asks for a filter needle for every ampule (steps 6 to 8) was found in December 2026. These steps rest on a laboratory study of glass in ampules (Preston &amp; Hegadoren, 2004). Follow your agency's policy.</p>
{{fig:filter_needle}}
''' + box("safety", "one needle in, a different needle out", '''<p>Learn the order: <strong>filter needle to draw up, then change to the injection needle.</strong> Two mistakes undo it. One is to draw up with a plain needle and inject through the filter needle. The other is to use one filter needle for both. In each case the glass can reach the client.</p>''') + box("deeper", "how good is the evidence for filter needles?", '''<p>It is mixed. Two studies found glass or other bits in many ampules, and fewer or none with a filter (Erkoc Hut &amp; Yazici, 2021; Preston &amp; Hegadoren, 2004). A 2025 study compared filter needles and plain needles. It found no clear difference, and both met the drug quality standard (van den Berg et al., 2025). It is not clear how much a few bits of glass matter in a muscle (Preston &amp; Hegadoren, 2004). The filter is cheap and does no harm, so this book keeps it.</p>
<p>There is one exception. <strong>Do not use a filter needle for a vaccine</strong>, because it can take out part of the vaccine (PHAC, 2026b). Some other drugs are also caught by filters. Read the monograph.</p>''') + box("life", "children and older adults", '''<ul>
<li><strong>Infants and children:</strong> the dose is often a small part of the ampule. Draw it up in a 1 mL syringe, and check the sum with a second nurse. Discard the rest. Never save it for the next dose.</li>
<li><strong>Older adults:</strong> a thin client may need a shorter injection needle than the one you usually pick. Choose it now, when you change the needle (Table 13.12).</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li><strong>An ampule that shatters, or a cut from the glass.</strong> Discard the dose. Wash the cut, and report it as an injury at work (Section 2.8).</li>
<li><strong>Bits that you can see</strong> in the syringe or the ampule. Do not give it. Call pharmacy.</li>
<li><strong>Glass that may have been injected</strong>, because the filter needle was not changed or not used. Tell the prescriber and the nurse in charge, and file an incident report.</li></ul>
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-11-03 0910 Haloperidol 2.5 mg IM ordered for agitation. Ampule 5 mg/mL: 0.5 mL drawn up with filter needle, needle changed before injection. Remaining 0.5 mL discarded. Given IM, left ventrogluteal, 0912. 0945 Calm, resting in bed. Site clean, no swelling. ——— Daniel Cruz, PN student")

RECON = skill_open(
 '<p>Some drugs come as a powder, because they do not last in water. <strong>Reconstitution</strong> means adding a liquid, the <strong>diluent</strong>, to dissolve the powder (<a href="#fig-powder_vial">{{ref:powder_vial}}</a>). The label or the product monograph tells you which diluent to use, how much to add, and the concentration that you will have.</p><p>The powder takes up space too. So the final volume is often more than the diluent that you added. <strong>Always use the concentration on the label.</strong> Do not work it out yourself from the amount of diluent.</p>{{fig:powder_vial}}',
 "mixing a powder", '''<p>RNs and RPNs both reconstitute medications. Outside pharmacy, only mix what your agency lets nurses mix. Never mix chemotherapy or another hazardous drug on a unit. If the label and the monograph do not agree, or if you cannot find the right volume for the route, call pharmacy.</p>''',
 ["Order and MAR", "Vial of powdered medication", "The diluent that the label names", "Syringe and needle for the diluent: a 5 mL or 10 mL syringe for more than 3 mL", "Syringe and safety needle for the dose", "Alcohol swabs", "Labels for the syringe and for a multi-dose vial", "Sharps container"]) + '''
''' + table("Table 13.5 One vial, three concentrations: ceftriaxone 1 g", ["Route and method", "Diluent to add", "Volume you get", "Concentration"], [
 ("IM, regular volume", "3.3 mL", "About 4 mL", "250 mg/mL"),
 ("IM, low volume", "2.2 mL", "About 2.8 mL", "350 mg/mL"),
 ("IV", "9.6 mL of sterile water only", "About 10.1 mL", "100 mg/mL")],
 "Source: Fresenius Kabi Canada (2022). This shows why the route and the volume matter. Other brands can differ, so read the label in your hand.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 13.6 Reconstituting a powdered medication (★ critical step)", [
 (False, "In a clean, quiet place, do steps 1 to 4 of Table 12.6: check the record, the order and the MAR, and clean your hands. Prepare for <strong>one client at a time</strong>. Plan the route, the site and the needle (Table 13.2).", "The client should not wait, uncovered, while you prepare. The before-care routine comes at the bedside.", "Section 12.1"),
 (True, "Check the vial against the order. <strong>Read the label or monograph for this route:</strong> the diluent, the volume, the concentration, how to mix, and how long it lasts.", "The same vial can need a different liquid for IM and for IV. Ceftriaxone mixed with lidocaine for a muscle must never go into a vein.", CEF),
 (False, "Check the name, volume and expiry date of the diluent (<a href=\"#fig-diluent\">{{ref:diluent}}</a>). Scrub both stoppers with alcohol, and let them dry.", "Small bottles of sterile water, saline and lidocaine look alike.", CIG + "; " + PHO),
 (True, "Draw up <strong>exactly the volume of diluent on the label</strong>.", "The concentration on the label is true only for that volume. Every dose from this vial depends on it.", CEF),
 (False, "Push the diluent into the powder vial, down the side of the glass. Let air come back into the syringe.", "This prevents foam, and pressure in the vial.", CIG + "; " + DM),
 (False, "Roll or swirl the vial until the powder is gone. Shake it only if the label says to.", "Shaking can foam or harm some drugs. Others, such as ceftriaxone, must be shaken well.", CIG + "; " + CEF),
 (False, "Hold the vial to the light. There should be no lumps or bits, and the colour should match the monograph. If not, do not use it.", "Bits or a strange colour can mean that the drug is spoiled.", CIG),
 (True, "Work out the volume: dose ordered ÷ <strong>the concentration on the label</strong>. Scrub the stopper again, and draw up the dose with a new needle and syringe.", "If you use the volume of diluent in place of the label, the dose is wrong.", CEF),
 (False, "If doses are left and the label allows it, write on the vial: client, date and time mixed, concentration, time to discard, and your initials. Store it as directed.", "The next nurse cannot see what you added, or when.", PHO + "; " + CEF),
 (False, "<strong>Label the syringe</strong>, and keep the new needle capped until you inject. Take it to the client right away, and give the dose (Table 13.13 for IM).", "Many mixed drugs lose strength within hours.", CEF)]) + '''
{{fig:diluent}}
<p><strong>A worked example.</strong> The order is ceftriaxone 500 mg IM. You add 3.3 mL to a 1 g vial. The label says that this makes 250 mg/mL. Dose ÷ concentration is 500 ÷ 250 = <strong>2 mL</strong>. Practise more in the reconstitution topic of <a href="../Survival_Math/SM07_Reconstitution.html"><em>Survival Math</em></a>.</p>
''' + box("life", "children, pregnancy and older adults", '''<ul>
<li><strong>Infants and children:</strong> doses go by weight. A small muscle holds a small volume, so a stronger mix may be ordered. Ask pharmacy which one to use. Some multi-dose products contain a preservative called benzyl alcohol, which must not be given to newborns (Sanofi-aventis Canada, 2021b). Check with pharmacy before you use any diluent that has a preservative.</li>
<li><strong>Vaccines that come as a powder:</strong> use only the diluent that comes with that vaccine (PHAC, 2026b).</li>
<li><strong>Older adults:</strong> ask about past reactions to the drug and to lidocaine, which is sometimes used as the diluent.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li><strong>To pharmacy:</strong> powder that will not dissolve, a strange colour, or a missing diluent.</li>
<li><strong>To the prescriber and the nurse in charge, right away:</strong> a dose that was given with the wrong diluent, the wrong volume or by the wrong route.</li></ul>
''' + sbar("I gave Mr. Tremblay in room 8 the wrong volume of ceftriaxone IM ten minutes ago.",
 "The order is 500 mg IM. The 1 g vial was mixed with 2.2 mL, which makes 350 mg/mL. I worked it out as 250 mg/mL and gave 2 mL. That is 700 mg.",
 "He is well. Pulse 76, blood pressure 128/74, breathing easily, no rash. The site looks normal.",
 "Please tell me if you want anything more than close watching. I have told the nurse in charge, and I am filing an incident report. Who will tell Mr. Tremblay, and may I be there?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-09-22 1035 Ceftriaxone 1 g vial mixed with 3.3 mL of 1% lidocaine as ordered (250 mg/mL). No allergy to lidocaine or antibiotics. 500 mg (2 mL) given IM, right ventrogluteal. Solution clear, pale yellow. Single-dose vial, remainder discarded. No reaction at 15 min. ——— Hana Yusuf, PN student")

MIX = skill_open(
 '<p>Some clients need a fast insulin and a longer insulin at the same time. Mixing them in one syringe saves one needle. Only some insulins can be mixed. Regular insulin, and most rapid-acting insulins, can be mixed with <strong>NPH</strong>, the cloudy one (Nova Scotia Health Pharmacy &amp; IWK Drug Information Service, 2024). Long-acting insulin, such as glargine, must never be mixed with another insulin or thinned, because it may not work as it should (Sanofi-aventis Canada, 2021a).</p><p>Pens and premixed insulins have made mixing less common. Nurses still do it in some hospitals, and teach it to some clients at home.</p><p>The supply of vials has changed too. Eli Lilly planned to stop selling Humulin vials in Canada by April 30, 2026. Its cartridges and pens stay (Canadian Society of Hospital Pharmacists, 2026). So you will mostly mix from Novolin ge vials, or a rapid-acting vial with NPH. If your unit has only cartridges or pens, <strong>do not draw insulin out of them</strong>. Give two injections, or ask pharmacy.</p>',
 "a high-alert medication", '''<p>RNs and RPNs both mix and give insulin. Most agencies want an independent double check of the types and the dose (ISMP Canada, 2005). Consult the RN or the prescriber when the client's glucose, intake or condition is changing fast.</p>''',
 ["Order and MAR, with the current blood glucose and the meal plan", "Vial of clear insulin (regular or rapid-acting)", "Vial of cloudy insulin (NPH; <a href=\"#fig-nph_vial\">{{ref:nph_vial}}</a>)", "Insulin syringe, marked in units, large enough for the total dose. In hospital, use one with a safety device", "Alcohol swabs", "Medication label for the syringe", "Sharps container"]) + '''
{{fig:nph_vial}}
<h2 id="{ID}-steps">Steps</h2>
<p>The order in this example is regular insulin 6 units and NPH insulin 14 units. The total is 20 units. <a href="#fig-mixing">{{ref:mixing}}</a> shows the same four steps with other doses.</p>
''' + steps("Table 13.7 Mixing two insulins in one syringe (★ critical step)", [
 (False, "In a clean, quiet place, do steps 1 to 4 of Table 12.6: check the record, the order and the MAR, and clean your hands. Prepare for <strong>one client at a time</strong>.", "The client should not wait, uncovered, while you prepare. The before-care routine comes at the bedside.", "Section 12.1"),
 (True, "<strong>Read both labels. Check that these two can be mixed.</strong>", "Many insulins look alike, and mix-ups have been reported. Glargine, detemir, degludec and the rapid insulin Fiasp are not mixed with NPH.", "Sanofi-aventis Canada (2021a); " + NSH),
 (True, "Check the expiry date, the date opened, and the look: regular is clear, and NPH is cloudy.", "Insulin that is old or looks wrong may not work.", "Sanofi-aventis Canada (2021a); " + NSH),
 (True, "<strong>Check the blood glucose, and find out when the client will eat.</strong> Regular insulin needs a meal within 30 minutes.", "Mealtime insulin with no meal causes low blood glucose.", NOVO),
 (False, "Roll the NPH vial between your palms, and tip it, until it is evenly milky. Do not shake it hard (<a href='#fig-roll_bottle'>{{ref:roll_bottle}}</a>). Do not use it if clumps stay.", "NPH settles. If it is not mixed, the dose will be too weak or too strong.", FIT + "; " + LILLY),
 (False, "Scrub both stoppers with alcohol. Let them dry.", "This keeps germs out of both vials.", FIT),
 (False, "<strong>Air into cloudy.</strong> Draw up 14 units of air. Push it into the NPH vial, with the needle above the insulin. Take the needle out. Draw up no insulin yet.", "The vial will need this air later. The needle must not touch the NPH now.", HLBC),
 (False, "<strong>Air into clear.</strong> Draw up 6 units of air, and push it into the regular vial. Leave the needle in.", "This evens the pressure in the clear vial.", HLBC),
 (True, "<strong>Draw up clear first.</strong> Turn the regular vial upside down, and draw up exactly 6 units. Push out bubbles, and check again.", "Clear before cloudy. If NPH gets into the clear vial, every later dose from that vial is changed.", NSH + "; " + LILLY),
 (False, "<strong>Then cloudy.</strong> Put the needle into the NPH vial, and turn it upside down.", "The syringe already holds regular insulin.", NSH + "; " + LILLY),
 (True, "Pull back slowly until the syringe reads <strong>exactly 20 units</strong>.", "Once the two are mixed, no one can take out only the extra.", NSH + "; " + LILLY),
 (True, "Never push insulin back into the vial.", "The syringe now holds a mixture.", NSH + "; " + LILLY),
 (False, "<strong>If the total is wrong, throw the syringe into the sharps container and start again.</strong>", "You cannot fix a mixed dose.", HLBC + "; " + STD),
 (False, "Have a second nurse check both vials and the syringe, as agency policy says.", "A nurse who starts fresh can see a wrong type or dose that you missed.", "ISMP Canada (2005)"),
 (False, "<strong>Label the syringe.</strong> Take it to the client right away, and give it under the skin (Table 13.11).", "A Canadian drug information chart says to inject as soon as it is mixed.", NSH)]) + '''
<p><strong>What the second nurse can and cannot see.</strong> After mixing, the syringe shows only the total, 20 units. It does not show how much of that is regular insulin: 6 and 14 look the same as 14 and 6. No guideline that sets the time for this check was found in December 2026. Ask how your agency does it. The second nurse may watch while you draw up, or check the regular insulin before you add the NPH.</p>
<p><strong>Watch for low glucose twice.</strong> Regular insulin usually peaks about 2 to 3 hours after the injection, but sources range from 1.5 to 5 hours. NPH peaks later, at about 5 to 8 hours (range 4 to 12) (Nova Scotia Health Pharmacy &amp; IWK Drug Information Service, 2024; Novo Nordisk Canada, 2024). So a mixed dose before breakfast can cause low glucose late in the morning, and again in the afternoon.</p>
{{fig:roll_bottle}}
{{fig:mixing}}
''' + box("deeper", "how long before the meal?", '''<p>Sources differ for regular insulin. The Canadian monograph says that a meal should follow within 30 minutes (Novo Nordisk Canada, 2024). A Canadian drug information chart says to give it 30 to 45 minutes before the meal (Nova Scotia Health Pharmacy &amp; IWK Drug Information Service, 2024). What they share is the danger: <strong>insulin without food</strong>. In hospital, trays run late. Give it when the tray is on the unit, or as your agency directs.</p>''') + box("judge", "when to hold and ask", '''<p>Hold the dose, and call the prescriber or the RN, when:</p>
<ul><li>the glucose is low or falling</li>
<li>the client will not eat: nothing by mouth, nausea, or a late tray</li>
<li>the order does not match what the client takes at home.</li></ul>
<p>Do not decide alone to give only one of the two insulins. The order is for both. Do not just skip the dose, either: call right away for a new order. A client with type 1 diabetes always needs some long-acting (basal) insulin, even when fasting, or ketoacidosis can start (Alberta Health Services, 2019).</p>''') + box("life", "children, pregnancy and older adults", '''<ul>
<li><strong>Children:</strong> doses are small, and half a unit can matter. Use a syringe with half-unit marks, or ask about a pen. Give insulin only when the child is ready to eat.</li>
<li><strong>Pregnancy:</strong> insulin needs change from week to week. Check the order each time. Do not rely on last week's dose.</li>
<li><strong>Older adults:</strong> low blood glucose is harder to notice, and it can cause falls and confusion (Berard et al., 2020). Poor sight or shaky hands can make mixing unsafe at home. Ask the team about a pen or a premixed insulin.</li></ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report these before you give the insulin:</p>
<ul><li><strong>A glucose below 3.9 mmol/L.</strong> Treat it first, as the hypoglycemia protocol says. This is the alert value for people who take insulin (Lega et al., 2023). Many agencies use below 4.0 mmol/L. Follow your agency.</li>
<li>A client who cannot eat, or who is vomiting.</li>
<li>A dose that was mixed or given in error, even if the client feels well.</li></ul>
''' + sbar("Mrs. Okafor in room 412 has a glucose of 3.6 mmol/L at 0730. Her regular insulin 6 units and NPH 14 units are due now.",
 "She is 34 and has type 2 diabetes. She had bowel surgery 2 days ago. She ate half her supper last night, and had a snack at 2100.",
 "She is alert and feels well. I gave 15 g of glucose at 0732, as the hypoglycemia protocol says. I will check again at 0747. I have held the insulin.",
 "Please review the insulin order. Do you want any insulin with breakfast, once her glucose is back above our protocol's limit?") + '''
<h2 id="{ID}-doc">Documentation example</h2>
''' + doc("2026-11-09 0735 Capillary glucose 8.4 mmol/L. Breakfast tray on unit. Regular insulin 6 units and NPH insulin 14 units mixed in one syringe (total 20 units). Independent double check by J. Singh, RPN, and L. Fournier, RN. Given subcut, left lower abdomen. 0830 Ate all of breakfast. ——— Noah Whitford, PN student") + '''
<p>For the types of insulin and how they work, see the diabetes chapter of <a href="../Medical-Surgical_Nursing/Ch22_Diabetes.html#s22-4"><em>Medical-Surgical Nursing: A Canadian Open Text</em></a>. For the arithmetic, see the insulin topic of <a href="../Survival_Math/SM12_Insulin.html"><em>Survival Math</em></a>.</p>
'''
