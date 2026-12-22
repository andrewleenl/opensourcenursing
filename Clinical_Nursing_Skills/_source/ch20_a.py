from lib import box, table
from common import outcomes

OUTCOMES = outcomes(20)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>This last chapter brings together eight skills that belong to certain times of life or certain units. Five are about birth and childhood. One is about medicine for children. One belongs to urology units. The last is the care that a nurse gives after a person has died.</p>
<p>They look very different, but three ideas run through all of them:</p>
<ul>
<li><strong>The numbers change with age.</strong> A heart rate of 140 is normal in a newborn, and an alarm in an adult. Never judge a child by adult values.</li>
<li><strong>The body can hide trouble.</strong> A newborn, a child or a healthy new parent can look almost well until very late. Small changes, and a trend in the wrong direction, are your warning.</li>
<li><strong>The family is part of the care.</strong> A parent is the expert on their child. When a parent says that something is wrong, take it as a finding, and act on it.</li>
</ul>
<p>In this chapter, <strong>newborn</strong> means the first 28 days, <strong>infant</strong> the first year, and <strong>child</strong> anyone under 18. “Parent” means the person who is caring for the child. “Client” in Section 20.3 means the person who gave birth. Not everyone who gives birth is a woman or uses the word mother, and not everyone says breastfeeding. Some people say chestfeeding. Ask for a person's name, pronouns and words, and then use them.</p>
''' + box("canada", "consent, age and who decides", '''<ul>
<li><strong>Ontario has no minimum age for consent.</strong> A person of any age who understands the treatment and its likely results can consent to it or refuse it (<em>Health Care Consent Act, 1996</em>, s. 4). Ability can differ from one treatment to the next.</li>
<li>When a child is not able to decide, a substitute decision-maker, most often a parent, decides. Still explain to the child, in words that fit the age, and listen. Children do better when they have a part in decisions (Coughlin, 2018).</li>
<li><strong>Touching needs consent too.</strong> Tell a parent, and the child, what you will do before you undress, measure or hold a child.</li>
<li><strong>If you suspect that a child under 16 is being harmed or neglected, you must report it yourself</strong>, right away, to a children's aid society. Tell your preceptor, but do not leave the call to another person (<em>Child, Youth and Family Services Act, 2017</em>, s. 125). For ages 16 and 17, you may report. Section 18.6 has more on abuse at any age.</li></ul>''') + box("judge", "When a child or new parent “just isn't right”", '''<p>Ask three questions before you look at any number:</p>
<ol><li><strong>How do they look?</strong> Alert or limp, pink or grey, interested or too quiet?</li>
<li><strong>How are they breathing?</strong> Easy, or hard work?</li>
<li><strong>What does the parent or family say?</strong> “This is not like my baby” counts.</li></ol>
<p>If any answer worries you, call for help first (Section 19.1). Then finish the vital signs.</p>''')
