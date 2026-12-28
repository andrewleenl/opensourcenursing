from lib import steps, box, table, doc, sbar
from common import outcomes

OUTCOMES = outcomes(13)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Nurses give injections every day. An injection puts a medication past the skin, which is the body's main barrier. It acts fast, and you cannot take it back. Most harm from injections has a few causes: the wrong drug or dose (often insulin or a blood thinner), the wrong syringe, the wrong site, or a break in aseptic technique (Kasprzak, 2016; Public Health Ontario [PHO], 2020).</p>
<p>This chapter teaches eight skills. Sections 13.1 to 13.4 prepare the dose. Sections 13.5 to 13.8 give it. This introduction covers what all injections share, so that each section can focus on what is different.</p>
''' + box("canada", "Injections in Canadian practice", '''<ul>
<li>In Ontario, employers must supply <strong>safety-engineered needles</strong>, and workers must use them (O. Reg. 474/07).</li>
<li>The <em>Canadian Immunization Guide</em> says <strong>not to aspirate</strong> before you inject a vaccine, and to give the most painful vaccine last (Public Health Agency of Canada [PHAC], 2026b).</li>
<li>Canadian advice on insulin injections comes from <strong>FIT Canada</strong> (Forum for Injection Technique). It supports 4 mm pen needles for adults of any body size (Berard et al., 2020).</li>
<li>Insulin is one of the five medications most often linked to deaths in incidents reported to the Institute for Safe Medication Practices Canada (ISMP Canada) (Kasprzak, 2016).</li>
</ul>''') + '''

<h2 id="authority">Authority: who may give an injection</h2>
<p>Giving a substance by injection is a <strong>controlled act</strong> under Ontario's <em>Regulated Health Professions Act, 1991</em>. RNs and RPNs may do it, but only with an order. The order can come from a physician, a nurse practitioner, a dentist, a chiropodist, a midwife or an RN with prescribing authority (CNO, {y:medication}). It can be written for one client, or for a group of clients through a <strong>directive</strong>. In a public hospital, you always need an order.</p>
<p>An order is not enough. Before any injection, ask two more questions. Do you have the <strong>competence</strong> to give it? Is the <strong>context</strong> safe: a stable client, the right equipment, and help nearby if the client reacts (CNO, {y:scope})?</p>
''' + box("scope", "injections for RNs and RPNs", '''<p>RNs and RPNs both give intradermal, subcutaneous and intramuscular injections at entry to practice. The client makes the difference, not the skill. The RPN consults the RN when a client is unstable, when the outcome is hard to predict, or when the risk of harm is high. An example is a first dose of a drug that can cause anaphylaxis, in a client who is already unwell. Care may then move to the RN (CNO, {y:rpn}, {y:scope}). An employer may also limit who gives certain injections.</p>''') + '''
<h3 id="who-prepares">Who prepares the injection</h3>
<p><strong>The nurse who draws up an injection gives it.</strong> Preparing the dose is part of giving it. Do not give an injection that someone else drew up: you cannot check what you did not see. A dose that comes sealed and labelled from pharmacy or the manufacturer is different. The <em>Canadian Immunization Guide</em> gives the same advice for vaccines: the person who will give the vaccine draws it up, right before use (PHAC, 2026b). This applies to Sections 13.1 to 13.4.</p>

<h2 id="equipment-basics">Syringes and needles</h2>
<p>A syringe has a barrel, a plunger, and a tip where the needle attaches (<a href="#fig-syringe_parts">{{ref:syringe_parts}}</a>). A needle has a hub, a shaft and a slanted tip called the <strong>bevel</strong> (<a href="#fig-needle_cap">{{ref:needle_cap}}</a> and <a href="#fig-bevel">{{ref:bevel}}</a>). You make three choices:</p>
<ul>
<li><strong>Syringe size.</strong> Use the smallest syringe that holds the dose. Its scale is easier to read. Use a 1 mL syringe for a dose under 1 mL, and a 3 mL syringe for 1 to 3 mL. Measure insulin only in an insulin syringe, which is marked in units, or in a pen. Never use a syringe marked in millilitres for insulin (<a href="#fig-insulin_vs_tb">{{ref:insulin_vs_tb}}</a>).</li>
<li><strong>Gauge.</strong> The gauge is the width of the needle. The higher the number, the finer the needle. For vaccines, use 22 to 25 gauge for intramuscular, 25 gauge for subcutaneous, and 26 or 27 gauge for intradermal injections (PHAC, 2026b). Thick or oily drugs need a wider needle, 18 to 21 gauge (Doyle &amp; McCutcheon, 2015).</li>
<li><strong>Length.</strong> The length decides which layer the medication reaches. Choose it for the route, the site and the client's body size (Table 13.2 and <a href="#fig-angles">{{ref:angles}}</a>).</li>
</ul>
{{fig:syringe_parts}}
{{fig:needle_cap}}
{{fig:bevel}}
{{fig:insulin_vs_tb}}
''' + table("Table 13.2 The three injection routes at a glance",
    ["Route", "Where the medication goes", "Angle", "Typical needle", "Common examples"],
    [["Intradermal (ID)", "Dermis, just under the epidermis", "5° to 15°, bevel up", "26 or 27 gauge, 0.6 to 1.3 cm", "Tuberculin skin test; some allergy tests"],
     ["Subcutaneous (subcut)", "Fat layer between the skin and the muscle", "90° for short needles. 45° for vaccines, very lean clients or longer needles", "Insulin: 4 to 6 mm pen needle or 6 mm syringe needle. Vaccines: 25 gauge, 1.6 cm", "Insulin, low molecular weight heparin, some vaccines"],
     ["Intramuscular (IM)", "Muscle", "90°", "22 to 25 gauge, 1.6 to 3.8 cm by site and body size", "Most vaccines, long-acting antipsychotics, vitamin B12, some antibiotics"]],
    "Sources: PHAC (2026b); Berard et al. (2020); Campbell et al. (2022). Always check the product monograph and agency policy.") + '''
{{fig:angles}}

<h2 id="safe-injection">Safe injection practices</h2>
<p>Unsafe injections have spread hepatitis B, hepatitis C and HIV between clients. These rules prevent that (Provincial Infectious Diseases Advisory Committee [PIDAC], 2026; PHO, 2020):</p>
<ul>
<li><strong>One needle, one syringe, one client, one time.</strong> Never put a used needle or a used syringe into a vial, even for the same client.</li>
<li><strong>Single-dose vials and ampules</strong> are for one client, once. Discard what is left.</li>
<li><strong>Multi-dose vials</strong> are for one client whenever possible. Write the client's name and the date you first opened it. Discard it after 28 days, or when the manufacturer says, whichever comes first. Discard any open vial that has no date.</li>
<li><strong>Insulin pens</strong> are for one client only, even with a new needle (Berard et al., 2020).</li>
</ul>
<p>Never recap, bend or break a used needle (PIDAC, 2026). Set off the safety device (<a href="#fig-safety_needles">{{ref:safety_needles}}</a>), and drop the needle into a sharps container right where you are (<a href="#fig-sharps_wall">{{ref:sharps_wall}}</a>). Keep a clean needle capped until you inject. If you must cover it again, use a one-handed scoop: lay the cap on a hard surface, and slide the needle in (Ernstmeyer &amp; Christman, 2023). Before you start, check that you can see the container, reach it, and that it has room (Berard et al., 2020). If you are stuck by a needle, act at once: follow Section 2.8.</p>
{{fig:sharps_wall}}
{{fig:safety_needles}}

<h2 id="checks">Medication checks before every injection</h2>
<p>Start with the medication rights and the three checks (Section 12.1). For an injection, also check:</p>
<ul>
<li><strong>Allergies.</strong> Ask about latex too, if the stopper or the equipment contains it.</li>
<li><strong>The product.</strong> Check the expiry date. Look at it: is it clear or cloudy, as it should be? Are there bits in it, or a change of colour? For a multi-dose vial, check the date it was opened.</li>
<li><strong>What the medication needs you to assess.</strong> Check the blood glucose before insulin, and the meal before mealtime insulin. Look for bleeding before a blood thinner.</li>
<li><strong>High-alert medications.</strong> Insulin, heparin and opioids can cause severe harm in error. Many agencies ask for an <strong>independent double check</strong>. A second nurse checks the order, the product and the dose alone, without being told the answer (ISMP Canada, 2005). See Section 12.2, and follow your agency's list.</li>
</ul>
''' + box("safety", "units are not millilitres", '''<p>ISMP Canada described a nurse who drew up 0.68 mL of regular insulin in a tuberculin syringe. The order was for 6.8 units. The right volume was 0.068 mL, so the client's dose was ten times too high (Koczmara et al., 2004). Insulin is measured in units, in an insulin syringe or a pen. Write "units" in full. Never write "U": it can look like a zero.</p>''') + '''

<h2 id="comfort">Skin preparation and comfort</h2>
<p>Clean the site with an antiseptic, such as a 70% alcohol swab. Then let it dry (PHAC, 2026b). Wet alcohol stings. People who give their own insulin at home do not need to disinfect clean skin. In hospital, follow agency policy (Berard et al., 2020).</p>
<p>Pain matters. A person who fears needles may avoid care. These methods have evidence behind them:</p>
<ul>
<li><strong>For vaccines in children:</strong> do not aspirate. Give the most painful vaccine last. Hold the young child, or let the parent breastfeed. Children 3 years and older, and adults, sit up. Offer a numbing cream before the visit. Say what will happen (PHAC, 2026b).</li>
<li><strong>For adults:</strong> press firmly on the site for a few seconds before you clean it for an intramuscular injection, and use the ventrogluteal site rather than the dorsogluteal site. Both reduced pain in a systematic review (Ayinde et al., 2021).</li>
<li>A relaxed muscle, a dry site and a quick, smooth insertion also help.</li>
</ul>

<h2 id="aspiration">Aspiration: what the evidence says</h2>
<p>To <strong>aspirate</strong> is to pull back on the plunger after the needle is in, to look for blood. You may still see it taught. The evidence does not support it at the deltoid, ventrogluteal and vastus lateralis sites. It makes the injection slower and more painful (Sisson, 2015). Do not aspirate before vaccines (PHAC, 2026b). It is not needed for subcutaneous injections such as insulin and heparin (Doyle &amp; McCutcheon, 2015). If a product monograph or agency policy asks you to aspirate for one drug, follow it.</p>

<h2 id="routine">Before and after every injection</h2>
<p>Prepare and label the dose first, in a clean, quiet place (Table 12.6, steps 1 to 9). Then go to the client. Every injection starts and ends at the bedside with the same routine (Section 1.1). It includes:</p>
<ol>
<li><strong>Before:</strong> bring the labelled dose and the equipment, and put a sharps container within reach. Clean your hands. Introduce yourself, and identify the client with two identifiers. Do the third check: your label against the MAR. Explain the injection, and ask for consent. Give privacy. Position the client, and raise the bed to a safe height.</li>
<li><strong>Gloves:</strong> do a point-of-care risk assessment (Section 2.3). Wear clean gloves if you might touch blood, if the skin on your hands is broken, or if agency policy asks for them. The <em>Canadian Immunization Guide</em> does not ask for gloves for most vaccines (PHAC, 2026b). Gloves never replace hand hygiene.</li>
<li><strong>After:</strong> discard the sharp where you stand. Take off your gloves and clean your hands. Leave the client safe, with the call bell in reach. Watch for the effect, and for a reaction. On darker skin, redness can be hard to see: compare with the skin nearby, and feel for heat, swelling and firmness (Section 6.1). After a vaccine, the client stays for at least 15 minutes, or 30 minutes if there is a specific concern about a reaction (PHAC, 2026b). Tell them to call if they have a reaction later, because you may have to report it (Section 13.8).</li>
</ol>
<p>Chart every injection right after you give it: the medication, dose, route, <strong>site</strong>, time and your name. The site helps the next nurse to rotate sites, and to find the cause of a later reaction.</p>
'''
