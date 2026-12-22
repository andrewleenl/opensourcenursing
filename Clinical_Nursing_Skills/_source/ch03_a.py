from lib import steps, box, table, doc, sbar
from common import outcomes

OUTCOMES = outcomes(3)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Helping people move is one of the most common things that nurses do, and one of the most dangerous. Musculoskeletal disorders (injuries of muscles, joints, tendons and nerves) are the most common cause of lost-time injuries among Ontario health care workers (Government of Ontario, 2022). Clients are hurt too: skin is torn by dragging, shoulders are injured by pulling, and bones are broken in falls.</p>
<p>Not moving is also harmful. About 30% of older adults lose some ability to care for themselves during a hospital stay (Hartley et al., 2022). The answer to a risky move is therefore not to leave the client in bed. It is to choose a safer way to move.</p>
''' + box("canada", "The law is on the side of safe handling", '''<ul>
<li>In Ontario, employers must take every reasonable precaution to protect workers, under the <em>Occupational Health and Safety Act</em>. For client handling, the province expects each client's mobility to be assessed and documented, lifts and slings to be inspected before use, and the manufacturer's instructions to be followed (Government of Ontario, 2022).</li>
<li>Equipment in hospitals and long-term care homes must be suitable for its use, inspected immediately before use, maintained as the manufacturer directs, and operated by a trained worker (Health Care and Residential Facilities, O. Reg. 67/93, s. 44).</li>
<li>You have duties as well: use the equipment that your employer requires, and report broken equipment and hazards (<em>Occupational Health and Safety Act</em>, s. 28).</li>
<li>Students follow the same rules. If you have not been trained on a lift, you do not operate it.</li>
</ul>''') + '''

<h2 id="evidence">What the evidence says about "lifting properly"</h2>
<p>For many years, nurses were taught that good body mechanics would protect their backs. You may still see that promise on posters and in older textbooks. The evidence does not support it. A Cochrane review of 18 studies found no sign that training in lifting technique, with or without assistive devices, prevents back pain (Verbeek et al., 2011). An earlier review, in which most of the studies were about moving clients, reached the same conclusion (Martimo et al., 2008).</p>
<p>The reason is simple: people are too heavy. A commonly used limit for lifting a client by hand, under good conditions, is <strong>16 kg (35 lb)</strong> (Waters, 2007). One leg of a large adult can weigh more than that. Good posture still helps you to work comfortably, but it does not make an unsafe load safe. What protects you is a plan that takes the load away: assess the client, let them do what they can, and use equipment for the rest.</p>

<h2 id="words">Transfer, lift or reposition?</h2>
<p>These words have exact meanings in the care plan. In a <strong>transfer</strong>, the client does part of the work: they can bear weight through at least one leg or both arms, and can cooperate. In a <strong>lift</strong>, equipment carries the client's weight. To <strong>reposition</strong> is to change the client's position on the same surface, such as in bed (Public Services Health and Safety Association [PSHSA], 2008). Many injuries happen when a transfer suddenly turns into a lift (Canadian Centre for Occupational Health and Safety [CCOHS], 2025b).</p>

<h2 id="check">Check again, every time</h2>
<p>The care plan tells you how the client moved at the last assessment. It cannot tell you how the client is now. Just before every move, take a few seconds to ask whether anything has changed. PSHSA (2008) teaches this check with the word <strong>CARE</strong>:</p>
''' + table("Table 3.2 The CARE check before every move", ["Letter", "Ask yourself", "Example of a change"], [
 ["C: Communication", "Can the client understand me and follow simple directions, as before?", "Newly confused, or too drowsy to answer"],
 ["A: Ability", "Are strength, movement, energy and alertness the same?", "One leg gives way; just had pain medication"],
 ["R: Resistance", "Is the client willing and calm?", "Frightened, angry, pulling away"],
 ["E: Equipment and environment", "Is the right equipment here and working, and is the path clear?", "Wrong size of sling; wet floor"],
], "Adapted from PSHSA (2008). If anything has changed, stop and reassess. You may move up to a safer method on your own judgment. Moving down to one with less help needs a new assessment first (PSHSA, 2008).") + '''
<p>Two related topics are in other chapters. Measuring blood pressure lying and standing is taught in Chapter 5. Preventing falls, bed and chair alarms, and restraints are in Chapter 18.</p>
'''
