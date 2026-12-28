from common import outcomes
from lib import box

OUTCOMES = outcomes(2)      # the outcomes and their competency numbers are in competencies.json

INTRO = '''<p>Most microorganisms in health care travel on hands (<a href="#fig-handprint">{{ref:handprint}}</a>). They move from a client to a bed rail, from the bed rail to a nurse, and from the nurse to the next client. No one sees it happen. This chapter teaches the eight skills that break that chain: cleaning your hands in two ways, deciding what protection you need, putting it on, taking it off, checking an N95 respirator, setting up precautions, and staying safe around sharps.</p>
<p>These skills protect three people at once: the client in front of you, the next client, and you. Later chapters do not repeat them. When a steps table says "Clean your hands" or "Put on PPE", it means the steps taught here.</p>
<p>Before your first placement, know your own protection. You need proof of two doses of measles, mumps and rubella (MMR) vaccine and two doses of chickenpox vaccine, or of immunity on a blood test. You also need a full hepatitis B vaccine series with an antibody (anti-HBs) result, one dose of whooping cough (pertussis) vaccine, given as Tdap, a tetanus booster every 10 years, and an influenza vaccine every year. Have a tuberculin skin test before you start, done in two steps unless your records show that one step is enough (PIDAC, 2026). If you have ever had a positive test, say so first. Your school may ask for more. Keep the record where you can find it fast.</p>
<p><strong>Stay home when you are sick.</strong> Do not come to placement with a new cough or fever, vomiting or diarrhea, pink eye, or an open, infected sore on your hands (Public Health Agency of Canada, 2013; PIDAC, 2025b). Call your instructor, and follow the rules of your school and agency on when you can return. Staying home is part of infection control, and not a failure to attend.</p>
''' + box("canada", "Whose rules are these?", '''<ul>
<li>In Ontario, the main guidance comes from the Provincial Infectious Diseases Advisory Committee (PIDAC), which advises Public Health Ontario. This chapter uses its documents on hand hygiene (PIDAC, 2014), acute respiratory infection (PIDAC, 2025a), routine practices and additional precautions (PIDAC, 2025b) and clinical offices (PIDAC, 2026).</li>
<li>Canada-wide guidance comes from the Public Health Agency of Canada (PHAC).</li>
<li>Posters, videos and older textbooks from other countries may show a different order for taking off protective equipment, or a different time for cleaning hands. Learn the Ontario order, then follow your agency's policy.</li>
<li>Guidance changes. Public Health Ontario updated parts of its material in 2025 and 2026. Check for the current version when you start on a new unit.</li>
</ul>''') + '''
<h2 id="chain">How infection spreads, and where you can stop it</h2>
{{fig:handprint}}
<p>For an infection to spread, a microorganism needs a source, a way out, a route to travel, a way in, and a person who can be infected. Nurses can break the chain at almost every link, but the route is where your hands and your equipment matter most. There are three main routes:</p>
<ul>
<li><strong>Contact:</strong> by touch, either directly from the person or from a surface or item they have contaminated.</li>
<li><strong>Droplet:</strong> in particles from coughs and sneezes that reach another person's eyes, nose or mouth at close range.</li>
<li><strong>Airborne:</strong> in tiny particles that stay in the air and are breathed in, sometimes at a distance.</li>
</ul>
<p>In real life, the line between droplet and airborne spread is not sharp. Respiratory viruses spread in particles of many sizes, most easily at close range (PIDAC, 2025a). The categories are still useful, because they tell you what to wear and where the client should be.</p>

<h2 id="two-tiers">Two levels of protection</h2>
<p><strong>Routine practices</strong> are used with <em>every</em> client, every time, whether or not an infection is known. They include hand hygiene, risk assessment, protective equipment when exposure is likely, safe handling of sharps, and clean equipment and surfaces. <strong>Additional precautions</strong> are added for certain infections or symptoms. They never replace routine practices (PIDAC, 2025b).</p>
<p>The reason is simple. Many people who carry an infection do not know it, and neither do you. If you are careful only with clients who have a sign on the door, you will miss most of the risk.</p>
''' + box("judge", "Precautions are for germs, not for people", '''<p>A mask, a gown and a sign on the door can make a person feel dirty or blamed. Say what the equipment is for, for example, "I'm wearing this so I don't carry anything from one person to another." Keep your voice and your eye contact warm. Never use extra equipment because of who a client is, where they live or what you assume about them. Use it because of what you might touch or breathe in.</p>''')
