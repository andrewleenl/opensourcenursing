from lib import box, table
from common import outcomes, INITIATE

OUTCOMES = outcomes(12)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Giving medications is one of the most frequent things that a nurse does, and one of the most risky. The hand skills are quite easy to learn. The thinking is harder: is this the right medication for this person, at this moment, and what will I watch for afterward? This chapter starts with the checks that are the same for every route. Then it takes one route at a time.</p>
<p>Some medication skills are in other chapters: pain and opioid monitoring in Section 7.5, medications through a feeding tube in Section 8.7, rectal suppository technique in Section 10.2, injections in Chapter 13, intravenous (IV) medications in Chapter 14, oxygen in Chapter 16, anaphylaxis in Section 19.5, naloxone in Section 19.6, low blood sugar in Section 19.7, and medications for children in Section 20.6. To practise dose calculations, use the companion book, <a href="../Survival_Math/index.html"><em>Survival Math: A Canadian Open Text</em></a>.</p>
''' + box("canada", "What has changed, or is different from what you may hear", '''<ul>
<li><strong>There is no single official list of "rights".</strong> Schools teach five, seven, eight or 10. The College of Nurses of Ontario (CNO) does not list any. It asks for authority, competence and safety (CNO, {y:medication}). This book uses 10. They are the same 10 that the two nursing colleges in Prince Edward Island publish (College of Registered Nurses of Prince Edward Island [CRNPEI] &amp; College of Licensed Practical Nurses of Prince Edward Island [CLPNPEI], 2020).</li>
<li><strong>Canada has new rules for controlled substances.</strong> On October 1, 2026, the <em>Controlled Substances Regulations</em> replaced the old <em>Narcotic Control Regulations</em> and several others (Ontario College of Pharmacists, 2026).</li>
<li><strong>The "Do Not Use" list was updated in 2025.</strong> New entries include codes for the ears, Roman numerals, the letter “d”, and fractions such as 2/52 for two weeks (Institute for Safe Medication Practices Canada [ISMP Canada], 2025a).</li>
<li><strong>A double check works only if it is independent.</strong> A quick "can you sign this?" is not a check (ISMP Canada, 2005).</li>
</ul>''') + '''
<h2 id="authority">Do I have the authority?</h2>
<p>RNs and RPNs need an order for a medication in three situations (CNO, {y:medication}):</p>
<ul>
<li>the route is a <strong>controlled act</strong>, such as giving a substance by injection or inhalation, or putting an instrument, hand or finger beyond the anal verge or the labia majora;</li>
<li>the medication needs a <strong>prescription</strong>, even if the route is not a controlled act (for example, a prescription tablet or cream);</li>
<li>the <strong>law</strong> for the setting requires an order. In a hospital, this covers every treatment.</li>
</ul>
''' + f"<p>{INITIATE} Section 1.4 takes you through this decision.</p>" + '''
<p>An order can be a <strong>client-specific order</strong>, which is for one client, or a <strong>directive</strong>, which is for many clients who meet set conditions. A directive is always in writing (CNO, {y:directives}). Orders for controlled substances must be client-specific orders (CNO, {y:medication}).</p>
<h2 id="order">Is the order clear, complete and appropriate?</h2>
<p>Accept an order only if it is clear, complete and appropriate. If it is not, <strong>do not give the medication</strong>. Contact the prescriber promptly (CNO, {y:medication}). As an example, one province asks for these parts in every order (Alberta Health Services [AHS], 2018):</p>
<ul>
<li>the date and time;</li>
<li>the client's first and last name, and one more identifier;</li>
<li>the medication name, dose, route and frequency;</li>
<li>the prescriber's name, title and signature;</li>
<li>if it applies: the weight, the form and strength, how long to continue, the reason, and when to hold a dose.</li>
</ul>
<h3>Verbal and telephone orders</h3>
<p>A spoken order can be misheard. CNO ({y:scope}) accepts verbal orders only in an emergency, or when the prescriber cannot document, such as during surgery. Ontario hospitals can allow telephone orders. The person who takes the order must be someone that the hospital has named. They write down the order, the prescriber's name, the date and the time, and sign. The prescriber signs at the next visit (Hospital Management, R.R.O. 1990, Reg. 965, s. 24).</p>
<p>If you are allowed to take one, write it down as you hear it. Then <strong>read it back</strong> word for word. Spell the medication name, and say numbers one digit at a time ("five zero, fifty"). Hear the prescriber confirm it (CRNPEI &amp; CLPNPEI, 2020). <strong>Students do not usually take verbal or telephone orders.</strong> Ask the nurse to come to the phone.</p>
<h3>PRN and range orders</h3>
<p><strong>PRN</strong> means "as needed". Before you give a PRN dose, check the reason in the order, the time of the last dose, and the total that the client has had. Assess first, and go back to see whether it worked. Give it <strong>only for the reason in the order</strong>: dimenhydrinate that is ordered for nausea is not a sleeping pill (CRNPEI &amp; CLPNPEI, 2020).</p>
<p>A <strong>range order</strong>, such as "morphine 5 to 10 mg every 4 hours PRN", can be read in more than one way. Can you give 5 mg, and then 5 mg more two hours later? Nurses do not agree, so ISMP Canada (2016c) says that each organization needs a policy. If your policy does not answer the question, call the prescriber.</p>
<h3>Acetaminophen: count every source</h3>
<p>Acetaminophen seems harmless, and it is easy to give too much. It is in more than 475 products in Canada, such as cold remedies and tablets that also contain an opioid, and it is the leading cause of acute liver failure in this country (Health Canada, 2015). In nearly 20% of overdoses, the person did not mean to take too much (ISMP Canada, 2017).</p>
<ul>
<li><strong>The adult limit is 4 g (4,000 mg) in 24 hours, from all products and all routes together</strong> (Health Canada, 2015). The order may set a lower limit. Follow the lower one.</li>
<li><strong>Look for clients who may need less:</strong> liver disease, heavy alcohol use, poor nutrition, or many days of use. The liver has been injured below 4 g a day in clients like these (ISMP Canada, 2017). Ask the prescriber or the pharmacist.</li>
<li><strong>Add before you give.</strong> Count regular doses, PRN doses, combination tablets, suppositories, and what the client took at home. For example, 1 g four times a day is already 4 g. One more PRN dose is too much.</li>
<li><strong>If the total is over the limit, do not wait for symptoms.</strong> They may not appear for many hours (Health Canada, 2016). Hold the next dose, and call the prescriber. At home, the client calls the poison centre at once.</li>
</ul>
<p>Doses for children go by weight (Section 20.6).</p>
<h2 id="dnu">Write so that no one can misread it</h2>
''' + table("Table 12.2 Some entries from the ISMP Canada “Do Not Use” list", ["Do not write", "Why it is a problem", "Write this"], [
 ["U or IU", "U is read as the letter O or a zero. IU is read as 10 or IV", "units; International units"],
 ["µg or ug", "Read as mg, which is 1000 times as much", "microgram or mcg"],
 ["cc", "Read as 00 or as u", "mL"],
 ["OD, QD", "OD is read as right eye. QD is read as four times a day", "daily"],
 ["QOD, EOD", "Read as daily or four times a day", "every other day"],
 ["OS, OD, OU; AS, AD, AU", "Eyes and ears are mixed up, and so are left and right", "left eye, right ear, both eyes"],
 ["5.0 mg", "Read as 50 mg if the point is missed", "5 mg (no zero after the point)"],
 [".5 mg", "Read as 5 mg if the point is missed", "0.5 mg (always a zero before the point)"],
 ["d, x/7, y/52", "“d” can mean days or doses. Fractions are read as the wrong length of time", "days or doses; x days; y weeks"],
 ["ii, iv", "Read as 11, or as a route (IV)", "2, 4"],
 ["&gt; and &lt;", "Read as the opposite, or as a number", "greater than, less than"],
 ["Short forms of medication names (MSO4, MTX)", "Read as a different medication", "The full name"],
], "Adapted from the ISMP Canada safety bulletin <em>Do Not Use: Dangerous Abbreviations, Symbols, and Dose Designations</em> (ISMP Canada, 2025a).") + '''
<p>If you see one of these in an order, do not guess. Ask. Leave a space between the name, the number and the unit: "Propranolol20mg" has been read as 120 mg (ISMP Canada, 2025b).</p>
<h2 id="bpmh">What is the client really taking?</h2>
<p>The <strong>best possible medication history (BPMH)</strong> is a list of what the client actually takes, including non-prescription products. It comes from an organized interview with the client or family and <strong>at least one other reliable source</strong>, such as the pharmacy list or the labelled bottles. <strong>Medication reconciliation</strong> then compares that list with the orders at admission, transfer and discharge, so that differences are found and fixed (Canadian Patient Safety Institute &amp; ISMP Canada, 2017).</p>
<p><strong>The list is only as good as the interview.</strong> Three habits make it better:</p>
<ul>
<li><strong>Ask everyone about traditional, herbal and natural medicines,</strong> in an open way: “Do you use any medicines from a healer, an Elder, a shop or your garden?” Little is published about many traditional First Nations medicines, so the usual drug references may not help (Swidrovich, 2019). Do not tell the client to stop. Ask what it is for and how they take it, write it down, and ask pharmacy to look for interactions.</li>
<li><strong>Do not trust one database.</strong> A prescription that was paid for by the federal plan for First Nations and Inuit may not show on the provincial record (Swidrovich, 2019). Ask which pharmacies the client uses.</li>
<li><strong>Use a professional interpreter</strong> if the client is more at ease in another language. Care is better with a professional interpreter than with a relative or a co-worker who helps out (Karliner et al., 2007). Never ask a child to do it.</li>
</ul>
<h2 id="error">When something goes wrong</h2>
<p>CNO ({y:medication}) expects nurses to report medication errors, <strong>near misses</strong> and adverse reactions. A near miss is an error that was caught before it reached the client. Report those too, because the next one may not be caught.</p>
<ol>
<li><strong>Look after the client first.</strong> Assess, stop the medication if it is still running or still on the skin, and call for help if you need it.</li>
<li><strong>Tell the nurse in charge and the prescriber.</strong> Students tell their instructor or preceptor right away.</li>
<li><strong>Follow the new orders,</strong> and keep watching the client.</li>
<li><strong>Tell the client.</strong> See below.</li>
<li><strong>Document the facts</strong> in the health record: what was given, when, what you saw and what you did. Do not guess or blame.</li>
<li><strong>Complete the incident report.</strong> Its purpose is to repair the system, not to punish a person.</li>
</ol>
<p>Canadian guidelines say that a harmful incident is always disclosed to the client. One that reached the client without harm is generally disclosed. A near miss generally does not need to be, unless a risk continues (Disclosure Working Group, 2011). Say what happened in plain words, say that you are sorry, and say what will happen next. Keep to the facts. A student does not do this alone.</p>
''' + box("canada", "Reports that the law requires", '''<ul>
<li><strong>Hospitals</strong> must tell the client or the substitute decision-maker about a critical incident as soon as is practicable: the facts, the consequences, and what is being done (Hospital Management, R.R.O. 1990, Reg. 965, s. 2).</li>
<li><strong>Hospitals</strong> must report serious adverse drug reactions to Health Canada in writing <strong>within 30 days</strong> of the first documentation in the hospital (Health Canada, 2019). Nurses notice and record them first.</li>
<li><strong>Long-term care homes</strong> must document every medication incident and adverse reaction, with the actions taken. They report it to the resident, the substitute decision-maker, the home's nursing and medical leaders, and the prescriber (O. Reg. 246/22, s. 147).</li>
<li><strong>Nurses and other health care providers</strong> must report an adverse event following immunization (AEFI) to the local public health unit, on the Ontario AEFI form. If you are not sure whether to report, report it (Public Health Ontario, 2025). See Section 13.8.</li>
</ul>''') + box("safety", "Student limits", '''<p>Schools and agencies set extra rules, and the stricter one applies. Here are some common examples. An instructor or nurse directly supervises every controlled substance. Students do not carry the keys or access cards, and do not sign as a witness for waste (Unity Health Toronto, 2021). They do not count as one of the two people in an independent double check (University of Calgary, 2026). In Ontario long-term care homes, a student may give medications only if the home has checked the student's education and trained them in its policies, and a nurse supervises (O. Reg. 246/22, s. 140). Find out your rules <strong>before</strong> your first shift.</p>''') + '''
<h2 id="hazard">Protect yourself</h2>
<p>Some medications can harm the person who handles them. They may cause cancer, harm a pregnancy, or pass through the skin. Cancer medications are the best known, but some hormones, antivirals and drugs that suppress the immune system are on hazardous lists too. Look for a hazard label. Regulators expect nurses to wear protective equipment for hazardous medications (College of Registered Psychiatric Nurses of Alberta, 2025). Section 2.7 covers urine, vomit and linen after chemotherapy. Follow agency rules for which equipment, do not crush or split these products, and tell your supervisor if you are pregnant, breastfeeding or trying to conceive.</p>'''
