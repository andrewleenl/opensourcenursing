from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE

SCOPE = skill_open(
 '<p>"Am I allowed to do this?" is really four questions: Do I have the <strong>authority</strong>? Does this <strong>context</strong> support it? Do I have the <strong>competence</strong>? And is it right for <strong>this client</strong> now? All four must be yes. This section teaches you to ask them in order, for any activity, for the rest of your career.</p>',
 "The legal frame", '''<p>The <em>Regulated Health Professions Act, 1991</em> lists <strong>controlled acts</strong>: activities that could harm someone if done by an unqualified person. The <em>Nursing Act, 1991</em> says which of them nurses may perform. An employer can <strong>limit</strong> what a nurse does but can never expand it beyond the law (CNO, {y:scope}).</p>''',
 ["The order or directive, if there is one", "Your employer's or school's policy for the activity", "The client's record and your own assessment", "Someone to consult: an RN, the charge nurse, the prescriber or your instructor"]) + '''
<h2 id="{ID}-acts">The controlled acts nurses perform</h2>
''' + table("Table 1.9 Controlled acts authorized to RNs and RPNs in Ontario", ["Controlled act", "Examples in this book"], [
 ["Performing a prescribed procedure below the dermis or a mucous membrane", "Starting an IV, drawing blood, packing a deep wound (Chapters 14, 15)"],
 ["Administering a substance by injection or inhalation", "Insulin, vaccines, IV fluids, inhaled medications, oxygen (Chapters 12, 13, 14, 16)"],
 ["Putting an instrument, hand or finger beyond the external ear canal; the point in the nasal passages where they normally narrow; the larynx; the opening of the urethra; the labia majora; the anal verge; or into an artificial opening into the body", "Nasogastric tube, suctioning, urinary catheter, suppository, tracheostomy care (Chapters 8, 9, 10, 16)"],
 ["Treating a serious disorder of thought, cognition, mood, emotional regulation, perception or memory by psychotherapy technique", "Needs further education; not taught in this book"],
 ["Dispensing a drug", "See the CNO <em>Medication</em> standard"]],
 "Source: CNO ({y:scope}). RNs with prescribing authority and nurse practitioners are authorized to perform more.") + '''
<h2 id="{ID}-order">Three ways to have authority</h2>
<p><strong>1. An order.</strong> A <strong>client-specific order</strong> is for one client. You will also hear it called a direct order. A <strong>directive</strong> is a written order for a number of clients who meet set conditions, such as "adults with chest pain may have a 12-lead ECG". Nurses accept orders for controlled acts from physicians, nurse practitioners, dentists, chiropodists, midwives and RNs with prescribing authority. Use verbal orders only in an emergency or when the prescriber cannot document, as in the operating room (CNO, {y:scope}). An order by phone needs the same care: follow your agency's policy, write the order down as you hear it, and read it back (Section 1.6). An order must be clear, complete and appropriate. If it is not, do not carry it out: contact the prescriber. An order for a controlled substance must be a client-specific order, never a directive (CNO, {y:medication}).</p>
<p><strong>2. Initiation.</strong> ''' + INITIATE + '''</p>
''' + table("Table 1.10 What RNs and RPNs may initiate, when every condition is met", ["Procedure", "Limits in the regulation"], [
 ["Wound care below the dermis or a mucous membrane: cleansing, soaking, irrigating, probing, debriding, packing, dressing", "None listed beyond the conditions below"],
 ["Venipuncture to establish peripheral IV access and keep it open", "Only with 0.9% sodium chloride, when the client needs medical attention <strong>and</strong> a delay is likely to be harmful"],
 ["Putting an instrument beyond the narrowing of the nasal passages, the larynx or the opening of the urethra", "To assist with health management activities"],
 ["Putting an instrument or finger beyond the anal verge or into an artificial opening", "To assess, or to assist with health management activities"],
 ["Putting an instrument, hand or finger beyond the labia majora", "To assess, or to assist with health management activities"],
 ["Psychotherapy technique for a serious disorder (the fourth act in Table 1.9)", "Only with the additional competence it requires"]],
 "Source: O. Reg. 275/94, ss. 15 and 15.1.") + '''
<p>To initiate, the nurse must have the knowledge, skill and judgment to do the procedure, and to decide whether the client's condition calls for it. The nurse must weigh the risks and benefits, how predictable the outcome is, and the safeguards available. And the nurse must accept accountability for the decision (O. Reg. 275/94).</p>
<p><strong>3. Delegation to you.</strong> An order covers only the acts in Table 1.9. For any other controlled act, such as telling a client a diagnosis, an order is not enough. A professional who is authorized to do the act must also <strong>delegate</strong> it to you. You must have the knowledge, skill and judgment for it, and you may say no. Chart the details of the delegation (CNO, {y:scope}). The box on delegation, below, has the rules for the nurse who delegates.</p>
<p><strong>The law also makes a few exceptions.</strong> Anyone may give first aid in an emergency (Chapter 19). Nurses may use ultrasound to scan a bladder as part of a routine assessment, without an order (Section 9.3). Your employer's policy still applies.</p>
''' + box("canada", "RN and RPN: same acts, different clients", '''<p>RNs and RPNs are authorized to perform the same five controlled acts (CNO, {y:scope}). Their education is not the same, so the clients that each can care for alone are not always the same. Look at the client: how complex, how predictable, and how likely to get worse? As these rise, the RPN consults the RN more, and the care may move to the RN. CNO asks every nurse to consult, or to transfer care, when the client's safety needs it (CNO, {y:rpn}, {y:scope}). The question is never only "Is an RPN allowed to do this?" It is "Is this nurse the right nurse for this client today?"</p>''') + '''
<h2 id="{ID}-steps">Steps</h2>
{{tab:scope_decision}}
''' + steps("Table 1.12 Deciding whether an activity is in your scope (★ critical step)", [
 (False, "Name the activity exactly, and decide whether it is a controlled act (Table 1.9).", "\"Wound care\" may mean changing a dry dressing (not a controlled act) or packing a wound below the dermis (a controlled act).", "CNO ({y:scope})"),
 (True, "Confirm your authority: find the order or directive and read it. If there is none, ask whether you may initiate this procedure in this setting. For a controlled act that is not in Table 1.9, find out who delegated it to you.", "Performing a controlled act without authority breaks the law, however well it is done.", "CNO ({y:scope}); O. Reg. 275/94"),
 (False, "Check that the order is clear, complete and appropriate for this client now.", "The nurse is accountable for what they do, even when it was ordered.", "CNO ({y:medication})"),
 (False, "Check the context: employer or school policy, equipment, time, and who will help if the client gets worse.", "An activity can be legal and still be unsafe or not permitted in this setting.", "CNO ({y:scope})"),
 (True, "Check your competence. Can you explain why it is being done, when not to do it, what could go wrong, and what you would do then?", "Competence includes judgment and managing the outcome, not only technique.", "CNO ({y:scope})"),
 (False, "Consider the client: how stable, how complex, how predictable? What do they want? Is there consent?", "The client's condition helps to decide which nurse should give the care, and whether now is the right time.", "CNO ({y:scope}, {y:consent})"),
 (True, "If any answer is no or \"I'm not sure\", do not do it. Say so and consult.", "Knowing when to ask is part of competence. Nurses must not perform activities they are not competent to do.", "CNO ({y:scope})"),
 (False, "If all are yes, go ahead, monitor the client, and document what you did and the outcome.", "Your accountability continues until the outcome has been managed.", "CNO ({y:scope}, {y:documentation})"),
]) + box("rn", "When a client outgrows the assignment", '''<p>An RN often decides who cares for whom. That decision is made again each time the client changes.</p>
<ul>
<li><strong>Signs that the plan no longer fits:</strong> needs that rise by the hour, a cause that no one can name, a plan that has stopped working, or an outcome that you cannot predict.</li>
<li><strong>Ask:</strong> What could go wrong in the next few hours? Who here could manage it? Does this nurse have the knowledge, skill and judgment for it?</li>
<li><strong>Choose together with the RPN:</strong> stay available for questions, share the care, or take it over. Never direct anyone to give care that they are not competent to give (CNO, {y:conduct}).</li>
<li><strong>Make the change clear.</strong> Give a full handover (Section 1.6). Say who is now responsible, and chart the time.</li>
</ul>
<p><strong>An RN may also give an order.</strong> Outside hospitals, an RN who meets every condition to initiate a procedure in Table 1.10 may order it for another RN or an RPN to perform. An RPN may initiate these procedures, but may not order them (O. Reg. 275/94, ss. 15, 15.1; CNO, {y:scope}). The RN who orders is accountable for having judged that this client needs it, so assess the client yourself first. Many employers do not allow this, so check your agency's policy first.</p>''') + box("scope", "Nursing students", '''<p>The law makes an exception for a person who is learning to become a member of the profession. A student may perform a controlled act <strong>under the supervision or direction of a member</strong>, when the procedure is within that member's scope (CNO, {y:scope}). In practice, do only what you have been taught and have practised in lab, and only what your school and the agency allow. Never do a procedure for the first time without your instructor or preceptor present. The student exception applies to your placement, not to a part-time job.</p>
<p><strong>Say that you are a student, and accept a no.</strong> A client may not want a student to give or watch their care. One Ontario teaching hospital tells its clients that they have the right to decline, and that the team will talk about the options with them (London Health Sciences Centre [LHSC], n.d.). Thank the client, tell your instructor and the nurse, and do not take it personally. The client does not have to give a reason.</p>''') + box("judge", "Saying no, professionally", '''<p>Try: "I haven't done this before, and I'm not comfortable doing it without support. Could you do it with me?" Or: "I don't have an order for that. I'll call and get one." Pressure and hurry do not change the four questions.</p>''') + '''
<h2 id="{ID}-psw">Giving a task to a support worker</h2>
<p>You will work every day with personal support workers (PSWs) and other unregulated care providers. They answer to their employer, not to CNO, and the employer decides what they may do. They do not work "under your licence". You answer for what you do: what you ask them, whom you ask, and how you follow up (CNO, n.d.-e).</p>
<p>When you assign a task, CNO (n.d.-e) expects you to do four things:</p>
<ol>
<li><strong>Assess first.</strong> Is the client well enough, and is the place safe, for this task to be done by someone who is not a nurse?</li>
<li><strong>Make sure that the person can do it.</strong> Ask, "Have you done this before, with a client like this one?" A yes from last year with another client is not enough.</li>
<li><strong>Teach or supervise if it is the first time.</strong></li>
<li><strong>Follow up.</strong> Ask what the person saw, and look at the client yourself.</li>
</ol>
<p>Say what to do, for whom, by when, and what to call you about. "Please help Mr. Osei to wash at 0900. He is short of breath when he lies flat, so keep his head up. Stop and call me if his lips look blue or he gets dizzy. Tell me how his heels look." That is safer than "Can you do bed 6?"</p>
<p><strong>Do not hand over the thinking.</strong> A support worker can count, measure, help and tell you what they see. The nurse assesses, decides what a finding means, and changes the plan. And listen to them. They are often with the client longer than anyone else, so "she is not herself today" is a finding. Go and look.</p>
<p>If you are worried about how someone does a task, help them, and tell the manager they report to (CNO, n.d.-e). A controlled act usually needs more than an assignment: it needs delegation (below).</p>
<p><strong>There is one exception.</strong> A support worker may give an injection or an inhaled medication, or put an instrument, hand or finger into a body opening, as part of a client's <strong>routine activities of living</strong>. "Routine" means that the need, the response and the outcome have been established over time and are predictable (CNO, {y:ucp}). The worker must be taught, and the employer must allow it. If the client changes, the act is no longer routine. A procedure below the skin, such as packing a wound, is never part of this exception.</p>
''' + box("deeper", "Delegation", '''<p><strong>Delegation</strong> is when a regulated professional who is authorized and competent to perform a controlled act temporarily grants that authority to someone else. A community nurse might delegate an insulin injection to a paid helper of a client whose doses still change from week to week, so that the injection is not yet routine. The nurse teaches the helper and checks their skill first. The regulation asks for a nurse-client relationship, a written record, and an end to the delegation if the person can no longer do the act safely. Nurses cannot delegate an act that was delegated to them, and RNs and RPNs cannot delegate dispensing or psychotherapy technique (CNO, {y:scope}).</p>
<p>From March 1, 2027, the practice standard adds requirements of its own. The nurse who delegates must:</p>
<ul>
<li>assess the client, tell the client about the plan to delegate, and get consent;</li>
<li>ask whether the nurse should do the act instead, and never delegate mainly for money or convenience;</li>
<li>check that the place is safe and suitable, including infection prevention and control;</li>
<li>check the skill of the person, by watching where possible, and check that they can manage problems or call for help;</li>
<li>if the person is a regulated health professional, check with their college that they may accept the delegation;</li>
<li>keep supervising the person, and follow up with the client.</li>
</ul>
<p>Delegation hands over one controlled act for one client, for a time. The nurse who delegates stays responsible for the client's ongoing nursing care: assessment, planning and follow-up (CNO, {y:scope}).</p>
<p>CNO's Council approved these requirements in September 2026, with matching changes to the <em>Medication</em> standard (CNO, {y:council}). This book cites the versions that take effect on <strong>March 1, 2027</strong>.</p>''') + box("life", "Context changes with the client", '''<ul>
<li><strong>Children and pregnant clients</strong> can get worse quickly and need doses and equipment chosen for them. Competence with other adults does not carry over automatically.</li>
<li><strong>Older adults</strong> often have several conditions at once, which makes outcomes harder to predict.</li>
<li><strong>Home care:</strong> help is farther away. Before you start, plan what you will do if something goes wrong.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li><strong>To the nurse in charge, as soon as you know:</strong> an activity that you are not authorized or not competent to do. Say so early, so that the client does not wait.</li>
<li><strong>To the prescriber, before you act:</strong> an order that is not clear, not complete, or does not fit the client today.</li>
<li><strong>To the RN, if you are an RPN:</strong> a client who is becoming less stable or harder to predict.</li>
<li><strong>To your manager:</strong> a policy that conflicts with a CNO standard. The standard comes first (CNO, {y:scope}).</li>
<li><strong>Students, to your instructor:</strong> any request to do something that you have not been taught, or to do it alone.</li>
</ul>
''' + sbar("This is Tessa Osei, RPN. I have an order to pack the left calf wound of Karl Lind, born October 9, 1957, this afternoon. I should not do it on my own.", "The wound was debrided yesterday. This is the first packing since then.", "It is 4 cm deep, with undermining. I have packed simple wounds, but never one with undermining. He is stable, and his pain is 2 out of 10.", "Can you assess the wound with me at 1330, and do the packing? I would like to assist, so that I can learn.") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-01-21 1340. Order received to pack L calf wound. Wound 4 cm deep with undermining; first packing since debridement. Writer has not packed a wound with undermining. Consulted J. Park, RN, who assessed wound and completed packing with writer assisting. See wound record. ——— T. Osei, RPN")

DOCUMENT = skill_open(
 '<p>The health record is how the team thinks together across shifts. It shows what the client needed, what you did, why, and how the client responded. It is also a legal document: if care is not recorded, others may conclude that it was not given (CNO, {y:documentation}).</p>{{fig:bedside_charting}}',
 "Who documents what", '<p>Documenting is part of every nurse\'s accountability. Document the care <strong>you</strong> gave. Do not chart for someone else, except as the designated recorder in a situation such as a cardiac arrest, and do not co-sign entries (CNO, {y:documentation}). Students document under their own name and title, as their school and agency direct.</p>',
 ["Your own login: never use someone else's, and never share yours", "The correct client's record, checked against two identifiers", "A device placed so that others cannot read the screen", "Your agency's flow sheets, templates and approved abbreviations"]) + '''
<h2 id="{ID}-what">What good documentation looks like</h2>
''' + table("Table 1.13 From vague to useful", ["Instead of", "Write", "Because"], [
 ["\"Client had a good night.\"", "\"Slept from 2300 to 0500. Woke once to void. Rates pain 2/10 at 0530.\"", "Facts can be compared with tomorrow's facts"],
 ["\"Client is aggressive.\"", "\"Shouted 'Get out' and pushed writer's hand away when BP cuff was applied.\"", "Describes behaviour, not character; labels follow people and lead to bias"],
 ["\"Wound looks better.\"", "\"Wound 3 × 2 × 0.5 cm (was 4 × 2.5 × 1 cm on Dec 12). Base red, no odour.\"", "Measurements show change"],
 ["\"Dr. aware.\"", "\"1415: Reported BP 86/50 to Dr. A. Mehta by phone. Order received for IV bolus.\"", "Names who, when, how and the result"],
 ["\"Refused meds.\"", "\"Declined furosemide 40 mg: 'It keeps me up all night.' Purpose explained. NP L. Roy notified 2110.\"", "The reason leads to a solution"],
 ["\"Seems drunk.\"", "\"Speech slurred, gait unsteady, sweating. Glucose 3.1 mmol/L.\"", "Record what you observe and measure: here, the cause is low blood glucose"]]) + '''
<p><strong>Subjective</strong> information is what the client or family tells you: put their exact words in quotation marks. <strong>Objective</strong> information is what you see, hear, feel, smell or measure. Agencies use different formats, such as DAR (data, action, response), SOAP (subjective, objective, assessment, plan) or charting by exception. The format matters less than covering what you found, what you did and how the client responded.</p>
{{fig:clock24}}
{{fig:nurses_station}}
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 1.14 Documenting in the electronic health record (★ critical step)", [
 (False, "Log in with your own credentials. Turn the screen away from others.", "The record shows who looked and who wrote. Your login identifies you.", "CNO ({y:documentation})"),
 (True, "Open the right client's record and check two identifiers against the banner on the screen.", "Charting on the wrong client harms two people: one has a false record, and the other has a gap. It happens often. In one study of four hospitals, about 5,200 electronic orders went to the wrong client in a year. Making people confirm the client lowered the risk.", "Adelman et al. (2013)"),
 (True, "Document at the time of the care or as soon as possible after it (<a href=\"#fig-bedside_charting\">{{ref:bedside_charting}}</a>), and <strong>never before</strong> it.", "Memory fades. And if the plan changes, a record made in advance is false.", "CNO ({y:documentation})"),
 (False, "Enter the date and time of the care, in the 24-hour clock (<a href=\"#fig-clock24\">{{ref:clock24}}</a>) if your agency uses it (as most do). Keep entries in order.", "The sequence of events often explains a change in the client.", "CNO ({y:documentation})"),
 (False, "Record what you found, what you did, how the client responded, and what you told to whom (name, title, how, and the outcome).", "Shows your thinking and gives the next person a full picture.", "CNO ({y:documentation})"),
 (True, "Use only approved abbreviations. Never use those on the Do Not Use list (Table 1.15).", "Misread abbreviations have been involved in harmful medication errors.", "Institute for Safe Medication Practices Canada [ISMP Canada] (2025)"),
 (False, "If you copy forward, use a template or have a note drafted by artificial intelligence (AI), read every line and correct it before you sign. Use AI tools only as your agency's policy allows and with the client's informed consent.", "Copied text can spread old errors and can land in the wrong chart. You are accountable for what you sign.", "CNO ({y:documentation}); Tsou et al. (2017)"),
 (False, "To correct an error, use the system's correction function, so that the original can still be retrieved. On paper, draw one line through it and add the date, time and your initials. Never erase or delete.", "Hiding an original entry looks like, and may be, falsifying the record.", "CNO ({y:documentation})"),
 (False, "For a late entry, label it \"late entry\", and give both the time you are writing and the time that the care happened.", "An honest late entry is far better than a gap.", "CNO ({y:documentation})"),
 (False, "Sign with your name and title, and <strong>log out or lock the screen</strong> every time you step away (<a href=\"#fig-nurses_station\">{{ref:nurses_station}}</a>).", "Protects the client's privacy, and stops others from charting under your name.", "CNO ({y:documentation}); PHIPA"),
]) + '''
''' + table("Table 1.15 Some dangerous abbreviations: never use these for medications", ["Do not write", "The problem", "Write instead"], [
 ["U or IU", "U read as 0; IU read as IV or 10", "units; International units"],
 ["QD; QOD, EOD", "Mistaken for one another, or for \"four times a day\"", "daily; every other day"],
 ["OD (for \"daily\")", "Means \"right eye\" to others", "daily"],
 ["OS, OD, OU", "Confused with one another", "left eye; right eye; both eyes"],
 ["D/C", "\"Discharge\" read as \"discontinue\"", "discharge; discontinue"],
 ["μg", "Read as mg: a thousandfold error", "microgram or mcg"],
 ["5.0 mg (a zero after the decimal point)", "Point missed: 50 mg, a tenfold error", "5 mg"],
 [".5 mg (no zero before the decimal point)", "Point missed: 5 mg, a tenfold error", "0.5 mg"]],
 "Source: ISMP Canada (2025). The list was updated in 2025. It also includes short forms of medication names, cc, @, &gt; and &lt;, \"d\" for days or doses, fractions such as 2/52 for two weeks, AS, AD and AU for the ears, and Roman numerals (Table 12.2).") + box("safety", "Looking is also an action", '''<p>You may open a record only to provide or support care for that client, or for another purpose that PHIPA permits. Opening the chart of a relative, a neighbour, a celebrity or a classmate out of curiosity or concern is <strong>unauthorized access</strong>, often called snooping. Under PHIPA, just looking counts as using the information (s. 2). Electronic systems can show who opened a record. If an employer disciplines a nurse for it, the employer must tell CNO (s. 17.1). On purpose, it is an offence, with a fine of up to $200,000, up to a year in jail, or both (s. 72). Since 2024, Ontario's Information and Privacy Commissioner can also order a person to pay a penalty of up to $50,000, or more if they made money from it (O. Reg. 329/04). You have a right to see your own record, but ask the health records department for it. Do not use your work login. Never photograph client information on a personal phone, and never post about clients, even without a name.</p>''') + box("safety", "Your phone, and what you post", '''<p>Most privacy breaches on social media are not planned. A nurse is proud, or tired, or upset, and posts.</p>
<ul><li><strong>Taking out the name is not enough.</strong> The place, the date or an unusual injury can point to one person (CNO, {y:social}). So can a face, a whiteboard or a screen behind your selfie. A "private" group is not private, because anyone in it can copy the post.</li>
<li><strong>Never share anything from a client's record,</strong> such as an X-ray, a test result or a rare finding (CNO, {y:social}).</li>
<li><strong>A client's "yes" does not make it safe.</strong> The client can change their mind, but the internet does not forget (CNO, {y:social}).</li>
<li><strong>Do not follow clients or accept their friend requests</strong> on your own accounts. Say, "I keep my accounts private, but I'm glad to talk with you here."</li>
<li><strong>Do not text client information from your own phone.</strong> Use the system that your agency gives you.</li></ul>
<p>Before you post, ask one question: "Would I be comfortable if this client, my manager or CNO saw it?" If you are not sure, leave it out. If you have already posted something, take it down and tell your manager or privacy office right away. Taking it down does not undo the breach.</p>''') + box("judge", "What must not wait", '''<p>Documenting comes <strong>after</strong> caring for the client and telling someone who can act. A blood pressure of 78/40 that is charted but not reported has not been dealt with. Call first, then chart that you called.</p>''') + box("life", "Documentation across the lifespan", '''<ul>
<li><strong>Children:</strong> record who gave the history and their relationship to the child, and the child's own words.</li>
<li><strong>Older adults:</strong> record the usual (baseline) function and thinking. "Confused" means little without knowing what is normal for this person.</li>
<li><strong>Gender and identity:</strong> record the name and pronouns that the client uses, as your system allows, so that they do not have to explain again and again.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<ul>
<li><strong>Right away, to the client's nurse and the nurse in charge:</strong> something charted on the wrong client, or a wrong number that someone may already have acted on. Correct the record after you have made the clients safe.</li>
<li><strong>Right away, to the nurse in charge:</strong> a record system that is down. Ask for the paper forms.</li>
<li><strong>The same shift:</strong> file an incident report for an error or a near miss. In the health record, chart the facts, your assessment and the care that you gave. Do not write there that you filed an incident report, unless your agency asks you to (Section 18.2).</li>
<li><strong>The same shift, to the nurse in charge or the privacy office:</strong> a lost printout, a screen left open, a login that someone else used, or anyone who opens a record without a reason.</li>
</ul>
''' + sbar("This is Sam Diaz, nursing student, on 4 West. I charted a glucose on the wrong client, Daniel Leung, born May 2, 1950, and he may be given insulin because of it.", "At 0800 I entered 16.2 mmol/L in Mr. Leung's record. The result belongs to David Lee, born November 14, 1948. Mr. Leung has insulin ordered by glucose level.", "His insulin is not charted as given yet. His own glucose at 0750 was 5.4 mmol/L. Mr. Lee's record shows no result.", "Please hold Mr. Leung's insulin while I correct both records. Mr. Lee's nurse knows his result. I will also file an incident report.") + '''
<h2 id="{ID}-document">Documentation example</h2>
<p>A narrative note in DAR format, then a late entry:</p>
''' + doc("2026-01-23 1410. D: Client reports \"pounding\" headache, 7/10, since lunch. BP 178/96 R arm sitting (138/82 at 0800). No change in vision, no weakness. A: Assisted to bed, lights dimmed. 1415: BP repeated, 176/94. 1416: Reported to J. Park, RN, in person; RN assessing. R: Client states is \"a bit better lying down.\" ——— T. Osei, RPN") + doc("2026-01-25 1530. LATE ENTRY for 2026-01-25 1130: Assisted client to walk 20 m in hallway with walker and 1 person. Steady gait. Denied dizziness. ——— T. Osei, RPN")

SBAR = skill_open(
 '<p>Nurses are often the first to notice that a client has changed. Noticing helps only if the message reaches someone who can act, in a form that leads to action. <strong>SBAR</strong> (Situation, Background, Assessment, Recommendation) puts the message in the order that the listener needs it. A systematic review found moderate evidence that SBAR improves client safety, especially for phone calls, although the authors called for better studies (Müller et al., 2018).</p>',
 "Who reports, and to whom", '<p>Reporting a concern is every nurse\'s duty and needs no order. Students report to their nurse and their instructor, right away. If the person you told does not respond, or the response does not fit how worried you are, go to the next person. That is called <strong>escalating</strong>. It is expected of you, not rude. Accepting an order by phone has limits: see Section 1.4 and your agency\'s policy. Most schools and agencies do not let students take telephone orders.</p>',
 ["The client's record, open in front of you", "Current vital signs and the finding that worries you", "Allergies, code status, recent medications and results", "The client's name, date of birth and location", "A way to record the response as you hear it"]) + '''
<h2 id="{ID}-parts">The four parts</h2>
''' + table("Table 1.16 Building an SBAR message", ["Part", "Answers the question", "What to include", "Common mistake"], [
 ["S: Situation", "What is happening right now?", "Who you are, where, which client (two identifiers), and the problem in one sentence", "Starting with the history, so that the listener does not know why you called"],
 ["B: Background", "What led to this?", "Reason for admission, the relevant history, treatments and recent changes: two or three facts", "Telling everything you know"],
 ["A: Assessment", "What do I think is going on?", "Vital signs, key findings, the trend, and your judgment. \"I don't know, but I'm worried\" is an assessment", "Giving numbers without saying what they mean"],
 ["R: Recommendation", "What do I need, and how soon?", "A clear request with a time: \"Please come and see her now.\" Ask what to do in the meantime", "Hanging up without a plan"]]) + '''
<p>Some agencies use <strong>ISBAR</strong> or <strong>ISBARR</strong>, which add Identify (yourself and the client) at the start, and Repeat or Read-back at the end.</p>
<h2 id="{ID}-steps">Steps: calling about a concern</h2>
''' + steps("Table 1.17 Reporting a change with SBAR (★ critical step)", [
 (True, "If the client is in immediate danger (for example, unresponsive, not breathing normally or choking), call the emergency team now. Do not stop to prepare an SBAR.", "Minutes matter (Chapter 19). A person who does not respond and is not breathing normally is treated as a cardiac arrest.", "Heart and Stroke Foundation of Canada (n.d.)"),
 (False, "Assess the client yourself and take a full set of vital signs just before you call.", "The first question will be, \"What are the vital signs?\" Old numbers hide a change.", "Standard nursing practice"),
 (True, "Compare what you found with your agency's list of reasons to call the rapid response team. If the client meets one, <strong>call the team first</strong>, and then the prescriber.", "The team can be at the bedside in minutes. One Ontario hospital's list includes a systolic pressure of 90 or lower, a drop of 40 or more, and a nurse who is worried (Table 19.5).", "Fernando et al. (2019); Section 19.1"),
 (False, "Open the record, and jot down the four parts.", "A few seconds of preparation makes a short, clear call.", "Müller et al. (2018)"),
 (False, "Say who and where you are, then the client's full name and a second identifier.", "It is as easy to discuss the wrong client as it is to treat the wrong client.", "WHO (2007)"),
 (False, "Give S, B, A and R in order, in about a minute. Say plainly how worried you are.", "Structure keeps key facts from being lost, and the recommendation turns information into action.", "Müller et al. (2018)"),
 (True, "Record any order or critical result as you hear it. Then <strong>read it back</strong>, with the client's name, and wait for \"Yes, that's right.\"", "In a study of 822 telephoned laboratory results, 29 (3.5%) were misheard. Reading back caught them, and took 13 seconds a call.", "Barenfanger et al. (2004)"),
 (False, "Agree on the plan: what will happen, who will do it, by when, and when to call again.", "\"Keep an eye on her\" is not a plan.", "Standard nursing practice"),
 (True, "If you are still worried, or there is no answer, escalate: the charge nurse, the next physician or nurse practitioner, or the rapid response team.", "You are accountable for acting until the client is safe.", "CNO ({y:scope})"),
 (False, "Document the call: the time, the name and title, what you reported, the response and what you did.", "Completes the record and supports follow-up.", "CNO ({y:documentation})"),
]) + '''
<h2 id="{ID}-example">Example: from vague to clear</h2>
<p><strong>Vague:</strong> "Hi, it's 4 West. Mrs. Gill isn't really herself, and her pressure's a bit low. She's the one with the hip. Just thought I'd let you know."</p>
<p><strong>Clear:</strong></p>
''' + sbar("Dr. Mehta, this is Tessa Osei, RPN on 4 West. I'm calling about Harpreet Gill, born April 2, 1944. Her blood pressure is 88/52, and she has become drowsy in the last hour.", "She is 2 days after repair of a hip fracture. She could not pass urine this morning, and a catheter was ordered at 1000. She had hydromorphone 1 mg by mouth at 1300. Her blood pressure this morning was 132/76. She has no known allergies, and she is full code.", "Heart rate 118, respirations 24, temperature 38.4 °C, SpO₂ 91% on room air, glucose 7.2 mmol/L. She opens her eyes to voice, and she was fully alert this morning. I'm concerned about sepsis or bleeding.", "I need you to come and see her now. The RN is with her, and has called the rapid response team. What would you like us to start while you are on your way?") + '''
<h2 id="{ID}-handover">Handing over care</h2>
<p>Care is handed over at shift change, at breaks, when a client goes for a test and when a client moves to another unit. Each time, information can be lost. Accreditation Canada (2020) asks organizations to decide what must be shared at each handover, and to use standard tools for it, such as SBAR, checklists and read-back. In a study at nine hospitals, a structured handover program for resident physicians, with a memory aid, training and coaching, was followed by 23% fewer medical errors and 30% fewer preventable adverse events (Starmer et al., 2014). A good handover:</p>
<ul>
<li>happens <strong>at the bedside</strong> when possible, and includes the client. Ask the client's permission first, and share private details where others cannot hear;</li>
<li>follows the same order every time, with the record open (<a href="#fig-handover_desk">{{ref:handover_desk}}</a>);</li>
<li>covers who the client is, why they are here, allergies, code status, what has changed, what is due next, <strong>what you are worried about</strong>, and what to do if it happens;</li>
<li>includes a safety check together: identification band, IV site and pump rate, drains, oxygen, alarms, bed and call bell;</li>
<li>gives the incoming nurse time to ask questions and repeat back the main points;</li>
<li>has a clear end: "She's yours now." "I have her."</li>
</ul>
{{fig:handover_desk}}
<h2 id="{ID}-home">Sending a client home</h2>
<p>Going home is also a handover. This time, the client and the family take over the care. Ontario's quality standard asks that every client leave hospital with teaching, a written plan and follow-up that is already booked (Ontario Health, 2026). Start on the day of admission, and teach a little each day. The last hour is a poor time to learn.</p>
<p><strong>Cover these points, out loud and in writing</strong> (Ontario Health, 2026):</p>
<ol>
<li><strong>Medications:</strong> what each one is for, how and when to take it, and what is new, changed or stopped. Ask whether the client can pay for them.</li>
<li><strong>Self-care:</strong> what the client and the helper will do, such as a dressing change, an injection or a transfer. Let them practise with you before the day they leave.</li>
<li><strong>Daily life:</strong> changes to food and activity.</li>
<li><strong>Warning signs:</strong> which ones mean a phone call, and which ones mean the emergency department.</li>
<li><strong>Appointments:</strong> the place, date and time, or who to call if one is not booked yet.</li>
<li><strong>A phone number</strong> for someone who can answer questions.</li>
</ol>
<p>Use plain language, and an interpreter if the client needs one. Include the family or helper if the client agrees. <strong>Check with teach-back</strong> (Section 1.3): "When you are home, what would make you call us?" When 21 Ontario hospitals began to use a plain-language summary that covers most of these points, more clients had teach-back, and more families were included. Return visits to hospital did not clearly change (Hahn-Goldberg et al., 2021).</p>
<p><strong>Stop and tell the nurse in charge or the prescriber before the client leaves</strong> if vital signs or symptoms are worse. Do the same if the client cannot do the care and has no one to help, or if the equipment, home care or medications are not in place. Before the client goes, remove any IV that is not going home with them. Chart what you taught, who was there, what they could show or tell you, and what you gave them in writing.</p>
''' + '''
<h2 id="{ID}-report">What to report</h2>
<p>This whole section is about reporting. The hard part is what to do <strong>when a report does not get an answer</strong>.</p>
<ul>
<li><strong>Decide how long you can wait</strong> before you call. If the client is getting worse, the answer is minutes.</li>
<li><strong>No answer, or no action that fits:</strong> call again, and say that it is the second call. Then go to the next person: the nurse in charge, the next physician or nurse practitioner, or the rapid response team (Section 19.1).</li>
<li><strong>The client gets worse while you wait:</strong> do not wait. Call the emergency team.</li>
<li><strong>Stay with the client</strong>, and send someone else to call, if you can.</li>
<li><strong>Chart each call:</strong> the time, who you told, what you said, and what they said.</li>
<li><strong>Afterward</strong>, tell the nurse in charge about the delay, so that it can be fixed.</li>
</ul>
''' + box("safety", "When you are not being heard", '''<p>Step up in small, clear stages. <strong>Concerned:</strong> "I'm concerned about her breathing." <strong>Uncomfortable:</strong> "I'm uncomfortable waiting until rounds." <strong>Safety:</strong> "This is a safety issue. I need someone to see her now." If that does not work, call the next person.</p>''') + box("life", "Who else needs to hear", '''<ul>
<li><strong>Children:</strong> include the parent's view. "Mom says he is not himself" is important information.</li>
<li><strong>Older adults:</strong> state the baseline. New confusion is a change in condition, not "just age".</li>
<li><strong>Long-term care and home care:</strong> the person you call may never have met the client. Give more background, and say what can and cannot be done where you are.</li>
</ul>''') + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-01-30 1422. Found drowsy, opens eyes to voice. BP 88/52, HR 118, RR 24, T 38.4 °C, SpO₂ 91% RA, glucose 7.2 mmol/L. 1423: J. Park, RN, called to bedside; RN called rapid response team. 1425: Reported above to Dr. A. Mehta by phone; concern for sepsis or bleeding stated. Telephone orders received, recorded and read back by writer, and confirmed; see orders. 1429: Rapid response team at bedside. O₂ and IV bolus started by team as ordered. 1436: Dr. Mehta at bedside. BP 96/58, HR 110, SpO₂ 95% on O₂ 3 L/min by nasal prongs; opens eyes to voice. ——— T. Osei, RPN")
