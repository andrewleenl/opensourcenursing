from lib import steps, box, table, doc, sbar
from common import outcomes

OUTCOMES = outcomes(1)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>This book teaches 167 skills. This chapter teaches the six that go with all the others. They are the same for a bed bath and for an intravenous line. You clean your hands, introduce yourself, and confirm who the client is. You explain what you will do, obtain consent, and decide whether you are the right person to do it. Then you document it, and tell the team what matters. These steps look simple, and they are easy to skip on a busy shift. They are also where many serious errors begin: the right procedure done perfectly on the wrong client is still a harmful incident.</p>
<p>Later chapters do not repeat these steps in full. When a steps table begins with "Complete the before-care routine", it means Section 1.1.</p>
''' + box("canada", "Rules that apply to every skill in this book", '''<ul>
<li>The College of Nurses of Ontario (CNO) sets the practice standards that all Ontario nurses must meet. Its <em>Documentation</em> standard was rewritten and has been in effect since February 1, 2026 (CNO, {y:documentation}).</li>
<li>Consent to treatment is set by Ontario law, the <em>Health Care Consent Act, 1996</em>. There is <strong>no minimum age</strong> of consent: what matters is whether the person is capable of making this decision (CNO, {y:consent}).</li>
<li>Accredited health organizations must use <strong>at least two person-specific identifiers</strong>. This is Accreditation Canada's <strong>Client Identification</strong> practice, one of its Required Organizational Practices (ROPs). The current standard must be bought (Health Standards Organization [HSO], 2025). Students can read what it asks for, free, in a summary by Health PEI (2025) and in an older handbook (Accreditation Canada, 2020).</li>
<li>Personal health information is protected by Ontario's <em>Personal Health Information Protection Act, 2004</em> (PHIPA).</li>
</ul>''') + '''

<h2 id="relationship">Safe, respectful care starts before you touch anything</h2>
<p>A skill is something you do <em>with</em> a person, not <em>to</em> them. The CNO <em>Code of Conduct</em> asks nurses to practise cultural humility: to reflect on their own assumptions, to ask rather than guess, and to give care that is free from discrimination (CNO, {y:conduct}). In practice, that means:</p>
<ul>
<li>Use the name, title and pronouns the client gives you (CNO, {y:conduct}).</li>
<li>Ask about needs and preferences that affect the skill: who should be in the room, whether the client wants a caregiver of a particular gender for intimate care, and any spiritual or cultural practice to respect.</li>
<li>Remember that touch, undressing and feeling powerless can be very hard for someone who has lived through trauma. Say what you will do before you do it, offer choices, and stop when you are asked to.</li>
<li>Many First Nations, Inuit and Métis clients have experienced racism in health care, or know family members who have. Earn trust with the basics in this chapter: introduce yourself, explain, ask permission and listen.</li>
</ul>

<h2 id="error">When something goes wrong</h2>
<p>Everyone makes errors, including experienced nurses. What protects clients is what happens next. If you make an error or nearly make one, look after the client first, then tell your instructor or the nurse in charge, document the facts and complete your agency's incident report. Nurses report errors and learn from them (CNO, {y:conduct}). A near miss that is reported lets the team fix the cause before someone is harmed.</p>
<p>The client also has a right to know. Canadian guidelines say that an incident that harmed a client is always disclosed to them, and that one that reached them without harm generally is (Disclosure Working Group, 2011). This means the facts in plain words, an apology, and what will happen next. A student does not do this alone: ask your instructor or the nurse in charge who will lead the talk. Chapter 12 (its introduction) and Section 18.2 say more.</p>
'''
