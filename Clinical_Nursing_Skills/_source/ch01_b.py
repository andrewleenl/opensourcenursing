from lib import steps, box, table, doc, sbar, skill_open
from common import INITIATE

ROUTINE = skill_open(
 '<p>The before-and-after routine is the frame around every skill. Before care, it protects the client from infection, mistaken identity and unwanted treatment. After care, it leaves the client safe and the record complete. Do it in the same order every time, so that it becomes automatic and you notice when a step is missing.</p>',
 "Who does this", '<p>The routine is not a controlled act and needs no order. RNs and RPNs at every level do it, and so do students, under the supervision of their instructor or preceptor. Introduce yourself by name and title, for example "RPN" or "nursing student". Nurses must identify themselves to clients by name, title and role (CNO, {y:conduct}).</p>',
 ["The order or care plan, and the health record", "Alcohol-based hand rub (<a href=\"#fig-hh_station\">{{ref:hh_station}}</a>), or soap and water", "Personal protective equipment (PPE) if the point-of-care risk assessment calls for it (Chapter 2)", "The equipment for the skill, gathered before you start", "Your name badge, where the client can see it"]) + '''
<h2 id="{ID}-steps">Steps: before care</h2>
<p>The four moments when hands must be cleaned are: before first contact with the client or the client's environment, before an aseptic procedure, after a risk of exposure to body fluid, and after contact with the client or the client's environment (Provincial Infectious Diseases Advisory Committee [PIDAC], 2014). Chapter 2 teaches how to clean them.</p>
''' + steps("Table 1.2 The before-care routine (★ critical step)", [
 (False, "Check the order or care plan and the health record: what is to be done, why, and anything that changes how you do it (allergies, precautions, mobility, recent results).", "The plan may have changed since you last looked. Finding out at the bedside is too late.", "CNO ({y:scope})"),
 (False, "Clean your hands. Then gather the equipment, and check that it is clean, working and in date.", "Hands that are not clean contaminate the supplies. Leaving partway through a procedure leaves the client exposed, waiting or at risk.", "PIDAC (2013, 2014); O. Reg. 67/93, s. 44; Doyle &amp; McCutcheon (2015)"),
 (True, "Before you go in, do a point-of-care risk assessment, and read any precautions sign (Chapter 2).", "It tells you which personal protective equipment you need, while you can still put it on.", "PIDAC (2025)"),
 (True, "Clean your hands as you enter the room or bed space, before you touch the client or anything around them (<a href=\"#fig-room\">{{ref:room}}</a>).", "This is Moment 1 of the 4 Moments for Hand Hygiene. It protects the client from microorganisms you carry in.", "PIDAC (2014)"),
 (True, "Put on the PPE that the sign or your risk assessment calls for. For a client on additional precautions, clean your hands and put it on before you go in.", "PPE protects you, and the next client, only if it is on before the contact.", "PIDAC (2025)"),
 (False, "Introduce yourself: your name, your title and why you are there. Ask how the client would like to be addressed.", "Clients have the right to know who is caring for them. Using a person's own name and pronouns shows respect.", "CNO ({y:conduct})"),
 (False, "Provide privacy: close the door or curtain (<a href=\"#fig-curtain\">{{ref:curtain}}</a>), and ask the client whether visitors should stay or step out.", "The next steps are said aloud. A name, a birth date and a treatment are personal health information.", "CNO ({y:conduct}); PHIPA"),
 (True, "Identify the client with two person-specific identifiers (Section 1.2).", "Care for the wrong person can cause harm before anyone notices.", "Accreditation Canada (2020); World Health Organization [WHO] (2007)"),
 (True, "Explain what you will do, check that the client understands, and obtain consent (Section 1.3).", "Nurses are accountable for obtaining consent, and the client may know something that changes the plan.", "CNO ({y:consent})"),
 (False, "Raise the bed to a safe working height, about the waist level of the shortest person helping, and check that the brakes are on. Keep the far side rail up, if rails are in use, when you work alone.", "Working at waist level protects your back. A locked bed does not roll when the client moves.", "Occupational Health Clinics for Ontario Workers (n.d.); Provincial Workplace Safety and Health Working Group (2026); Vancouver Island Health Authority (n.d.)"),
 (False, "Uncover only the area that you need.", "Protects the client's dignity and warmth.", "CNO ({y:conduct})"),
 (True, "Clean your hands again just before you put on gloves for the skill, or start an aseptic step. If you are already wearing gloves, take them off, clean your hands and put on a fresh pair.", "This is Moment 2. You, or the gloves that you came in with, have touched the curtain, the bed and the rail.", "PIDAC (2014, 2025)"),
]) + '''
{{fig:room}}
{{fig:hh_station}}
{{fig:curtain}}
{{fig:bed_manual_electric}}
<h2 id="{ID}-after">Steps: after care</h2>
''' + steps("Table 1.3 The after-care routine (★ critical step)", [
 (True, "If you wore gloves, take them off and clean your hands before you touch the bed, the call bell or the client's belongings. If the client is on contact precautions, then put on a clean pair for the steps that follow.", "Used gloves carry microorganisms to everything that the client will touch next. In a hospital, a client on contact precautions needs gloves for everything that you do in the bed space.", "PIDAC (2014, 2025)"),
 (False, "Make the client comfortable, and ask, \"Is there anything else you need before I go?\"", "Meeting needs now (pain, position, toilet, belongings) means the client is less likely to get up without help.", "Boushon et al. (2008); Mitchell et al. (2014)"),
 (True, "Return the bed to a low position with the brakes on (<a href=\"#fig-bed_manual_electric\">{{ref:bed_manual_electric}}</a>): feet flat on the floor and knees level with the hips for a client who gets up, or the lowest height for one who may roll out. Set side rails as the care plan directs.", "A low bed shortens the distance of a fall, but one that is too low is hard to stand up from (Section 18.1). Rails used to keep someone in bed are a restraint (Chapter 18).", "Accreditation Canada (2020); standard nursing practice, for the height"),
 (True, "Put the call bell where the client can reach it (<a href=\"#fig-call_button\">{{ref:call_button}}</a>), and check that they can use it (<a href=\"#fig-bed_panel\">{{ref:bed_panel}}</a>).", "A client who cannot call for help may try to manage alone.", "Accreditation Canada (2020)"),
 (False, "Clean or discard the equipment, and leave the space tidy with a clear path to the bathroom. Wear gloves for soiled equipment, and clean your hands when you take them off.", "Removes sources of infection and trip hazards.", "PIDAC (2013, 2025); agency policy"),
 (True, "If you wore other PPE, take it off at the exit, in the order of Table 2.12. Keep an N95 on until you are outside the room and the door is closed. Clean your hands as you leave the client's space.", "This is Moment 4. It protects you, the next client and the rest of the unit.", "PIDAC (2014, 2025)"),
 (False, "Document the care as soon as you can (Section 1.5), and report anything that needs action (Section 1.6).", "The next person relies on the record.", "CNO ({y:documentation})"),
]) + '''
{{fig:bed_panel}}
{{fig:call_button}}
{{fig:call_pad}}
''' + box("safety", "\"I will just be a second\"", '''<p>The routine is most often skipped for the smallest tasks: silencing a pump, handing over a drink, moving a pillow. Each of these touches the client or their environment, so hands are cleaned before and after. And each is a chance to see that the bed has been left high or the call bell has slipped to the floor.</p>''') + box("life", "Adapting the routine", '''<ul>
<li><strong>Children:</strong> get down to the child's eye level, speak to the child as well as the parent, offer real choices ("Which arm?") and never leave a child alone with a crib rail or bed rail down.</li>
<li><strong>Older adults:</strong> check that glasses and hearing aids are on before you explain. Face the client, reduce noise, and allow time to answer.</li>
<li><strong>Clients who cannot press a button:</strong> ask for an adapted call device, such as a soft pad that works with light pressure from a hand, elbow or cheek (<a href="#fig-call_pad">{{ref:call_pad}}</a>).</li>
<li><strong>Home and community:</strong> you are a guest. Ask where to clean your hands and set up, carry hand rub with you, and adapt to the space.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>The routine is also your chance to notice. Tell the right person, at the right time:</p>
<ul>
<li><strong>Right away, to your nurse or the nurse in charge:</strong> a client who is not as you expected. Examples are new confusion, trouble breathing, new pain, or a client found on the floor. Stay with the client, and call for help.</li>
<li><strong>Before you go on, to the nurse or the prescriber:</strong> a plan that does not fit the client today, or a client who says that the plan is wrong.</li>
<li><strong>Before you leave the room, to the nurse in charge:</strong> a call bell, brake or bed that does not work. Do not leave the client without a way to call for help.</li>
<li><strong>The same shift:</strong> a near miss, such as a bed left high or a client who was almost given someone else's care.</li>
</ul>
<h2 id="{ID}-document">Documentation</h2>
<p>You do not chart the routine itself each time. Chart what was different or what matters to the next nurse.</p>
''' + doc("2026-01-12 0915. Found bed at working height with call bell on floor on entering room. Bed lowered, brakes on, call bell clipped to gown within reach of R hand. Client showed correct use of bell. States will call before getting up. ——— A. Student, PN student")

IDENT = skill_open(
 '<p>Identifying the client means matching the person in front of you to the care that is meant for them, using at least two pieces of information that belong only to that person. Errors in identification can lead to medication errors, allergic reactions, mislabelled specimens, breaches of privacy and procedures done on the wrong person (Accreditation Canada, 2020; Health PEI, 2025).</p>{{fig:id_band}}',
 "Who does this, and when", '<p>Identifying the client is not a controlled act and needs no order. Whoever gives the care does the check, immediately before the care, every time. You cannot rely on someone else\'s check, or on one you did earlier in the shift. Follow your agency\'s policy on which identifiers to use.</p>',
 ["The order, medication administration record (MAR), requisition or specimen label you will match the client to", "The client's identification band, or your agency's alternative", "A barcode scanner, where the agency uses one"]) + '''
''' + table("Table 1.4 What counts as an identifier", ["Use these", "Why", "Do not use these", "Why not"], [
 ["Full name (first and last)", "Belongs to the person; say it and see it", "Room or bed number", "Clients are moved, and others take their place"],
 ["Date of birth", "Separates people with the same name", "\"The man with the hip fracture\"", "More than one client can match a description"],
 ["Health card or medical record number", "Unique to one person", "A name on the door, whiteboard or meal tray", "Often out of date"],
 ["Home address, confirmed by the client or family", "Useful in community care", "A client simply answering \"yes\" to a name", "People say yes when they have misheard, are confused or want to be polite"],
 ["An accurate photo. In long-term care, a face that the staff know well can be <strong>one</strong> of the two", "Residents may not wear bands", "", ""]],
 "Sources: Accreditation Canada (2020); Health PEI (2025), a summary of the 2024 handbook. Both identifiers may come from one source, such as the band. Your agency decides which ones to use.") + '''
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 1.5 Identifying the client with two identifiers (★ critical step)", [
 (False, "Take the document you are matching to (MAR, order, requisition or label) to the bedside.", "You are comparing two things. Memory is not one of them.", "WHO (2007)"),
 (False, "Ask an open question: \"Please tell me your full name and your date of birth.\" Do not say, \"Are you Mr. Singh?\"", "An open question makes the client supply the information. A closed question invites a yes.", "Women's College Hospital (2022)"),
 (True, "Compare what the client says with the identification band (<a href=\"#fig-id_band\">{{ref:id_band}}</a>) <strong>and</strong> with your document. Every letter and number must match.", "The band can be wrong, and the document can belong to someone else. A three-way match catches both.", "Accreditation Canada (2020); WHO (2007)"),
 (False, "Explain why you keep asking: \"I know you. I ask every time, so that the right care always goes to the right person.\"", "Clients who understand the check take part in it, and will speak up if you forget.", "Health PEI (2025); WHO (2007)"),
 (False, "Scan the band if your agency uses barcodes (<a href=\"#fig-barcode\">{{ref:barcode}}</a>). If the scanner does not work, find out why. Do not scan a copy of the band kept somewhere else.", "A scan adds a check, but only if the band scanned is on the client.", "WHO (2007); agency policy"),
 (False, "Check for an alert for another client with the same or a similar name on the unit.", "Similar names raise the risk of a mix-up.", "Health PEI (2025); WHO (2007)"),
 (True, "If anything does not match, or a band is missing, <strong>stop</strong>. Sort it out and replace the band by your agency's process before you go on.", "Identity must be confirmed before care is given. A small mismatch may be a typing error, or the wrong client. You cannot tell until you check.", "Accreditation Canada (2020); WHO (2007)"),
 (True, "Label specimens at the bedside, in front of the client, right after you collect them.", "A tube carried away unlabelled can be given someone else's name.", "WHO (2007)"),
]) + '''
{{fig:barcode}}
''' + box("judge", "When the client cannot tell you", '''<p>For a client who is unconscious, confused, very young or speaks another language, do not skip the check. Use another source, such as the band, the health record or government identification (Accreditation Canada, 2020; WHO, 2007):</p>
<ul>
<li>Match the band (two identifiers on it) to your document.</li>
<li>Ask a family member or caregiver who knows the client to state the name and date of birth.</li>
<li>If the client speaks another language, use an interpreter or a translated card. Names are not written in the same order in every culture, and some older people never had an exact birth date recorded. Ask how the name is written on the health card, and match that.</li>
<li>If no one can confirm who an emergency client is, follow the agency's process for an unidentified client, which assigns a temporary name and number. Use both until the client's identity is confirmed.</li>
</ul>''') + box("life", "Identification across the lifespan", '''<ul>
<li><strong>Newborns</strong> cannot speak for themselves and look alike. Agencies use matching bands on the baby and the parent: check them every time the baby is taken from or returned to the parent.</li>
<li><strong>Children:</strong> ask the parent or guardian to state the name and date of birth, and check the band. Siblings and twins share a last name, and twins share a birth date.</li>
<li><strong>Older adults</strong> with hearing loss or dementia may agree with any name. Rely on the band, a photo or a person who knows them.</li>
</ul>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Report a wrong, missing or unreadable band, two clients with similar names close together, and any care given to the wrong client, even if there was no harm. For care given to the wrong client, assess both clients first: one received something not meant for them, and the other missed it.</p>
''' + sbar("This is Dana Lavoie, RPN, on 4 West. I'm calling about two clients in one room with nearly the same name: Maria Santos, born March 8, 1949, and Maria Santoso, born August 3, 1952.", "Both have morning insulin ordered, in different doses.", "I caught the mix-up at the bedside when the birth date did not match. No medication was given. The risk of an error is high.", "Please move one of them to another room. I have put a name alert on both records. I will also complete a near-miss report.") + '''
<h2 id="{ID}-document">Documentation</h2>
''' + doc("2026-01-16 0805. Identification band illegible (smudged). Client stated full name and date of birth; both match health record. Band replaced per policy, and new band checked with client. ——— D. Lavoie, RPN")

CONSENT = skill_open(
 '<p>Consent is a conversation, not a signature. Its purpose is to make sure that the client, who will live with the result, understands what you propose and freely agrees to it. Explaining well also lowers fear, improves cooperation and often brings out information that changes the plan, such as an allergy or a bad experience with the same procedure.</p>',
 "Who obtains consent", '''<p>The health practitioner who <strong>proposes</strong> a treatment is responsible for making sure there is informed consent and for deciding whether the client is capable. One practitioner can obtain consent to a whole plan of treatment for the team. Even then, <strong>explain every procedure yourself</strong> before you do it, and do not go ahead if you doubt that the client understands or is capable (CNO, {y:consent}). When you propose the care yourself, you obtain the consent.</p>
<p>Some activities, such as taking a history, a general assessment, helping with personal care, and treatment with little or no risk of harm, are outside the Act's definition of treatment. Common law and nursing standards still require consent for them (CNO, {y:consent}).</p>''',
 ["The information the client needs, in words and formats they can use", "A private place, and enough time", "Glasses, hearing aids or other communication aids", "A professional interpreter, if the client needs one", "The agency's consent form, if one is required for this procedure"]) + '''
<h2 id="{ID}-elements">What makes consent valid</h2>
<p>Under the <em>Health Care Consent Act, 1996</em>, consent must relate to the treatment, be informed, be voluntary, and not be obtained through misrepresentation or fraud. It is <strong>informed</strong> when the client has been told the following, and has had their questions answered (CNO, {y:consent}):</p>
''' + table("Table 1.6 The information a client needs, with an example for starting an intravenous (IV) line", ["What to explain", "Example in plain language"], [
 ["The nature of the treatment", "\"I'd like to put a small, soft plastic tube into a vein in your arm, so that we can give you fluid.\""],
 ["Expected benefits", "\"You are dehydrated. This works faster than drinking, and it should help the dizziness.\""],
 ["Material risks and side effects", "\"It stings for a moment. You may get a bruise. Sometimes the fluid leaks into the skin or the vein gets sore. Tell me if it hurts, and I will take it out.\""],
 ["Alternatives", "\"We could try small, frequent drinks first and see how you feel in an hour.\""],
 ["What is likely to happen without it", "\"You could get more dehydrated, and that could make you feel worse and strain your kidneys.\""]]) + '''
{{fig:explain}}
<p>A person is <strong>capable</strong> when they can understand the information that matters to the decision <em>and</em> appreciate what is likely to happen if they decide one way or the other, or do not decide. Presume that every client is capable unless you have reasonable grounds to think otherwise. Capacity belongs to a decision, not to a person: a client may be capable of deciding about a blood test but not about surgery, and capable in the morning but not in the evening (CNO, {y:consent}). A diagnosis of dementia, a mental illness, old age or a decision you disagree with does not make a person incapable.</p>
<p>Consent can be <strong>express</strong> (spoken or written) or <strong>implied</strong> (the client rolls up a sleeve when you say that you would like to take a blood pressure). A client can withdraw consent at any time, even halfway through (<em>Health Care Consent Act, 1996</em>). A signed form records the conversation. It does not replace it.</p>
<h2 id="{ID}-steps">Steps</h2>
''' + steps("Table 1.7 Explaining a procedure and obtaining consent (★ critical step)", [
 (False, "Choose the moment. Make the space private, sit down if you can (<a href=\"#fig-explain\">{{ref:explain}}</a>), and check that the client is comfortable and is wearing their glasses or hearing aids.", "Pain, noise and feeling rushed all make it harder to understand.", "CNO ({y:conduct})"),
 (False, "Ask what language the client prefers. If it is not one you share, use a professional interpreter, in person or by phone or video. Do not rely on family members for consent, and never on a child or teenager.", "Care is better with a professional interpreter than with an untrained one. Untrained interpreters, family included, leave out, add and change words. The role can also harm a young person.", "Hui (2024), for the Canadian Paediatric Society; Karliner et al. (2007)"),
 (False, "Ask first: \"What have you been told about this?\"", "Builds on what the client already knows, and shows you what they have misunderstood.", "CNO ({y:consent})"),
 (True, "Explain the five points in Table 1.6, in plain language and small pieces. Tell the truth about pain.", "Without this information, consent is not informed.", "<em>Health Care Consent Act, 1996</em>, s. 11; CNO ({y:consent})"),
 (False, "Use teach-back: \"I want to be sure that I explained this well. Can you tell me in your own words what I'm going to do?\" Explain again if you need to.", "\"Do you understand?\" nearly always gets a yes. Teach-back shows what was understood, and a systematic review found it effective across many settings and populations.", "Talevski et al. (2020)"),
 (False, "Invite questions: \"What questions do you have?\" Answer them, or find someone who can.", "Consent is informed only when the client's questions have been answered.", "CNO ({y:consent})"),
 (True, "Ask for the decision, and wait: \"Is it all right with you if I go ahead?\" Accept no for an answer.", "Consent must be voluntary. Giving in to pressure is not consent.", "<em>Health Care Consent Act, 1996</em>, s. 11; CNO ({y:consent})"),
 (False, "If the client refuses or seems unsure, stop. Ask why, offer alternatives, explain what may happen without the treatment, and tell the practitioner who proposed it.", "Clients have a legal right to refuse. The reason is often something you can fix.", "CNO ({y:consent})"),
 (True, "If you doubt that the client is capable, do not go ahead. Tell the practitioner who proposed the treatment, who must assess capacity.", "Treating an incapable person on their own apparent consent is treating them without consent.", "CNO ({y:consent})"),
 (False, "Keep checking during the procedure: \"Are you all right for me to keep going?\" If the client says stop, stop as soon as it is safe, and tell the practitioner who proposed it.", "Consent is an ongoing process and can change at any time.", "CNO ({y:consent})"),
]) + '''
{{tab:teachback}}
<h2 id="{ID}-sdm">When the client is not capable</h2>
<p>Consent comes from the <strong>substitute decision-maker</strong> who ranks highest in the Act, is available and is willing. The order is (CNO, {y:consent}): (1) a guardian appointed by the court; (2) an attorney for personal care; (3) a representative appointed by the Consent and Capacity Board; (4) a spouse or partner; (5) a child, a parent with custody or a children's aid society; (6) a parent who has only a right of access; (7) a brother or sister; (8) another relative. The Public Guardian and Trustee comes last. Whoever decides must be capable of making this decision, and must be at least 16 unless they are the client's parent (<em>Health Care Consent Act, 1996</em>, s. 20). The substitute follows the wishes the client expressed when they were capable and at least 16 years old. If those wishes are not known, the substitute decides in the client's best interests.</p>
<p>Include the client as much as you can, even when someone else decides. Nurses do not act as substitute decision-makers for their own clients.</p>
<h3>When you find that a client is not capable</h3>
<p>The nurse who proposes a treatment, RN or RPN, decides whether the client is capable of consenting to it. This happens in wound care, foot care and clinics. A finding takes away a person's right to decide, so it comes with duties. CNO ({y:consent}) sets out what to tell the client, and the Act sets out when treatment must wait:</p>
<ul>
<li><strong>Judge this decision only.</strong> Can the client understand the information? Can they see what may happen if they say yes, say no or do not choose? A refusal, an unusual choice or a diagnosis is not a reason.</li>
<li><strong>Treat the cause first, if the treatment can wait.</strong> Pain, low glucose, infection, sedation or a missing hearing aid can all be fixed.</li>
<li><strong>Tell the client</strong>, in words that fit their condition, that a substitute will make this decision.</li>
<li><strong>Listen to the answer.</strong> If the client is unhappy with the finding or with the choice of substitute, find out why. Tell them that they can ask the Consent and Capacity Board to review the finding, or to appoint a representative of their choice. Help them to apply.</li>
<li><strong>Wait, if the client means to apply.</strong> Once you know that the client has applied to the Board, or plans to, do not start the treatment, and make sure that nobody else does. Wait until 48 hours pass with no application, the application is withdrawn, or the Board has decided and there is no appeal. An emergency is the exception (<em>Health Care Consent Act, 1996</em>, s. 18; Ontario Hospital Association, 2023).</li>
<li><strong>If someone else made the finding</strong> and the client objects, tell that practitioner, and plan the next step together.</li>
<li><strong>Use judgment.</strong> It is not reasonable to give this advice to a young child, or to a client with advanced dementia who cannot follow it.</li>
</ul>
<p>Chart what you asked, what the client said, what you told them, and what you did next.</p>
''' + box("rn", "When capacity changes from hour to hour", '''<p>A client with delirium, sepsis or sedation may be capable at 1000 and not at 1600. An RN often leads the plan for a client who is this hard to predict.</p>
<ul>
<li><strong>Judge each new decision again,</strong> at the client's clearest time of day. Yesterday's finding does not settle today's question.</li>
<li><strong>Sort the treatments.</strong> Which ones can wait until the client can decide? Which ones cannot?</li>
<li><strong>Tell the whole team</strong> who decides for now, whether the client means to apply to the Board, and what must wait until then.</li>
<li><strong>Bring people together early</strong> when the client, the substitute and the team do not agree.</li>
</ul>''') + box("safety", "Emergencies", '''<p>There is an emergency when the client seems to be in severe suffering, or is at risk of serious bodily harm if treatment is delayed. Treatment can be given without consent in two cases (<em>Health Care Consent Act, 1996</em>, s. 25; CNO, {y:consent}):</p>
<ul>
<li>The client is <strong>not capable</strong>, and the time needed to reach a substitute would prolong the suffering or add to the risk.</li>
<li>The client seems <strong>capable, but you cannot communicate</strong> because of a language barrier or a disability. You have tried what is reasonable, waiting would add to the suffering or the risk, and there is no reason to believe that the client does not want the treatment.</li>
</ul>
<p>Keep trying to reach the substitute or an interpreter. Chart why it was an emergency.</p>
<p>There is a limit. Do not treat when there are reasonable grounds to believe that the client, while capable and at least 16, expressed a wish to refuse this treatment. Look for a wallet card, a bracelet or an advance care plan, and tell the team what you find (<em>Health Care Consent Act, 1996</em>, s. 26).</p>''') + box("life", "Consent across the lifespan", '''<ul>
<li><strong>Children and teens:</strong> there is no minimum age. Use your judgment about whether this young person understands and appreciates this decision. A capable 14-year-old decides for themselves, and the information about that decision is theirs to control (PHIPA, s. 23). When a child is not capable, a parent consents. Still explain, and ask the child to agree.</li>
<li><strong>Older adults:</strong> speak to the client, not over them to the family. Being hard of hearing is not being incapable.</li>
<li><strong>Clients with changing alertness</strong> (delirium, pain, sedation): choose the clearest time of day, and reassess.</li>
</ul>''') + '''
<h2 id="{ID}-senses">When the client cannot hear or see well</h2>
<p>Ask each client who has hearing or vision loss one question first: "What is the best way for us to talk?" Do not guess (Alberta Health Services [AHS], 2024). Write the answer in the care plan, so that the client does not have to teach every shift.</p>
<p><strong>A client who is Deaf or hard of hearing</strong></p>
<ul>
<li>Get the client's attention before you speak. Say their name, wave, or tap them gently. Face them in good light, and keep your hands away from your mouth. Speak slowly and clearly, in short sentences (AHS, 2024).</li>
<li>If you are not understood, say it in another way. Write down what matters. Ask the client to tell it back to you (AHS, 2024).</li>
<li>Your mask hides your lips. If you must keep it on, write or type instead.</li>
<li>For many people who are culturally Deaf, sign language is their first language, and English is their second. Written notes are fine for a short exchange. For consent, teaching or bad news, book a sign language interpreter (Southlake Regional Health Centre &amp; Canadian Hearing Society, 2015). In Canada, that may be American Sign Language (ASL), Langue des signes québécoise (LSQ) or an Indigenous sign language (<em>Accessible Canada Act</em>, 2019). Ask which one the client uses.</li>
<li>Look at the client, and speak to the client, not to the interpreter. The interpreter stands or sits beside you, so that the client can see both of you (Southlake Regional Health Centre &amp; Canadian Hearing Society, 2015).</li>
<li><strong>Answer the call bell in person.</strong> A voice over the speaker is no use to this client. With the client's permission, mark the call system, the chart and the ID band (Southlake Regional Health Centre &amp; Canadian Hearing Society, 2015).</li>
<li>Keep hearing aids and cochlear implant parts in a labelled container, never in a tissue or on a meal tray, where they are thrown out by mistake. Section 4.8 has their care.</li>
</ul>
<p><strong>A client who is blind or has low vision</strong></p>
<ul>
<li>Say who you are every time you come in, even if you were there ten minutes ago (CNIB, n.d.-b). Say when you leave, so that the client is not left talking to an empty room.</li>
<li>Use your normal voice. Say what you will do before you touch the client. Say what things are, and exactly where: "The call bell is by your right hand", not "It's over there."</li>
<li>Ask before you help. To guide someone, offer your arm. The client holds it just above the elbow, and walks half a step behind you. Never push or pull the client along (CNIB, n.d.-a). Do not touch a white cane or a guide dog without asking.</li>
<li>Put things back exactly where they were. Leave doors fully open or fully closed, because a half-open door can hurt someone (CNIB, n.d.-b).</li>
<li>At meals, describe the plate as a clock: "Your potatoes are at three o'clock" (CNIB, n.d.-b).</li>
<li>Offer to read forms aloud, in private. A signature on a page that nobody read to the client is not informed consent.</li>
</ul>
<h2 id="{ID}-virtual">Care by phone or video</h2>
<p>You may call a client at home after surgery, or see them on a screen. The same standards apply as in person (CNO, {y:virtual}). What changes is that you cannot touch the client, and you may not see them.</p>
<ol>
<li><strong>Say who you are:</strong> your name, title and role.</li>
<li><strong>Check who they are, and where they are.</strong> Use two identifiers. Ask for the address where they are right now, so that you can send help. CNO also expects you to confirm that they are in Ontario. If they are not, the rules of that place apply, so ask before you give care.</li>
<li><strong>Ask whether they can talk privately.</strong> Someone else in the room may change what they feel safe to say. Be in a private place yourself, and use only the phone or program that your employer approves.</li>
<li><strong>Get consent for the call.</strong> Say what it can and cannot do, whether it is recorded, and who else is listening. They can stop at any time, or ask to be seen in person.</li>
<li><strong>Ask more, because you see less.</strong> Listen to the breathing and the speech. Can they finish a sentence? Ask them to describe what they see, or to show you on the camera.</li>
<li><strong>Use teach-back,</strong> and say exactly when to call again, and when to call 911.</li>
<li><strong>Chart it</strong> like any other visit: the time, the way you spoke, who was there, what you heard, the advice that you gave, and the plan.</li>
</ol>
<p><strong>If you are not sure, the client needs to be seen in person.</strong> For chest pain, trouble breathing, signs of a stroke, or a client who stops answering, get 911 to the address, and stay on the line. Know the plan for a dropped call before you begin.</p>
''' + box("judge", "Your relationship with the client, and its limits", '''<p>Clients let you touch them, and tell you things that they tell nobody else. They need your care, so you hold the power. A <strong>therapeutic nurse-client relationship</strong> rests on trust, respect and empathy, and the client's needs are its focus, never yours. <strong>Professional boundaries</strong> are the limits that keep it that way, and keeping them is your job, not the client's (College of Nurses of Ontario [CNO], n.d.-d).</p>
<ul>
<li><strong>Touch:</strong> say what you will do, ask, and wait for the answer. Cover what you do not need to see. Holding a hand can comfort, but ask first, and keep it short (CNO, n.d.-a).</li>
<li><strong>Talking about yourself:</strong> only if it helps the client. Keep it brief, and turn the talk back to them (CNO, n.d.-a).</li>
<li><strong>Gifts and money:</strong> never accept cash, or a personal or expensive gift. A small thank-you may be fine if your employer's policy allows it and you are open about it. Do not lend a client money (CNO, n.d.-a).</li>
<li><strong>Keeping in touch:</strong> do not give out your own phone number or accept a friend request. Offer the number of the unit or clinic (CNO, n.d.-a).</li>
<li><strong>A friend, relative or partner who needs care:</strong> tell the nurse in charge, and hand the care to someone else as soon as you can. In an emergency, help first (CNO, n.d.-c).</li>
<li><strong>Sex and romance:</strong> sexual touching, remarks or a sexual relationship are sexual abuse, even if the client agrees. For this rule, a person is still your client for one year after the care ends. With some clients, such as those who are vulnerable, it may never be right (CNO, n.d.-b).</li>
</ul>
<p><strong>Signs that a line is close:</strong> you share a secret with a client, give one client extra time or favours, think about them often after work, or hide something from your team. Too little care is a warning too: a call bell ignored, rough care, or a client whom you avoid (CNO, n.d.-d).</p>
<p><strong>What to do:</strong> stop, tell your instructor or the nurse in charge, and chart the facts. <strong>When your care ends,</strong> say so ahead of time, thank the client, and tell them who takes over.</p>''') + '''
<h2 id="{ID}-report">What to report</h2>
<p>Stop, and tell the practitioner who proposed the treatment, when:</p>
<ul>
<li>the client refuses, or changes their mind, even after signing. Say what the reason is</li>
<li>the client cannot explain the treatment back to you, or has a question that you cannot answer</li>
<li>you doubt that the client is capable</li>
<li>family members are pressing the client to decide.</li>
</ul>
<p>Tell the nurse in charge right away if a treatment was started without consent, or if you cannot get an interpreter.</p>
''' + sbar("This is S. Roy, RN, in day surgery. Mr. Ali Osman, born June 3, 1958, has signed the consent for his hernia repair, but he does not understand what will be done.", "He speaks mainly Somali. He signed in the clinic last week. I see no note about an interpreter. He is booked for 1030.", "I spoke with him through a telephone interpreter. He thinks that he is here for a scan. He is alert, and I have no reason to think that he is not capable.", "Please explain the surgery to him through the interpreter before he leaves this unit. I have told the operating room that he is not ready. When can you come?") + '''
<h2 id="{ID}-document">Documentation</h2>
<p>Record what you explained, how you checked understanding, the interpreter's name or number, and the decision in the client's own words, especially for a refusal.</p>
''' + doc("2026-01-18 1020. Indwelling catheter insertion explained via telephone interpreter (Punjabi, ID 4471): purpose, steps, discomfort, infection risk, alternative of intermittent catheterization, and risk of not draining bladder. Client explained procedure back correctly. Asked how long catheter would stay in; told it is reviewed daily. Client stated, \"Yes, go ahead.\" ——— S. Roy, RN")
