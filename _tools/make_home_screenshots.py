"""Takes the three screenshots shown on the homepage ("Simulator and games") and on the games page, into assets/img/home.

Run from the site folder:   python _tools/make_home_screenshots.py              (all three)
                            python _tools/make_home_screenshots.py sim          (one: sim, critical-cues or rosies-rounds)

- The simulator is opened from this folder in Microsoft Edge through Playwright, as the simulator checks do.
- Critical Cues is opened the same way, from the web build in games/critical-cues/play, and shows its title screen.
- Rosie's Rounds is run from its project folder with Godot, in a window placed off the screen. It is skipped if the
  project or Godot is not on this computer.

It prints the new file names. Put them in SHOTS in index.html and in the two <img> tags of games/index.html.
The name changes when the picture changes, and a game's picture changes a little on every run, because the game is
moving when it is taken. If a screen shows something new, bring its alt text up to date as well.

The simulator screenshot is taken at the start of a shift, before any dose is given or held, so that the picture
shows no clinical action that could be wrong.
"""
import glob, hashlib, io, os, subprocess, sys, tempfile

from PIL import Image

OUT = "assets/img/home"
SIZE = (1280, 720)            # the games: shown at up to 640 x 360, so it stays sharp on a high-density screen
SIM_SIZE = (1440, 900)        # the simulator: shown at 720 x 450 in the navy card, where its right side runs off the edge
HOME = os.path.expanduser("~")                      # the game projects are kept outside this repository
GODOT = os.path.join(HOME, "GameDev", "Godot", "Godot_v4.7.2-stable_win64_console.exe")
GAMES = os.path.join(HOME, "GameDev", "Projects")
AWAY = ["--resolution", "%dx%d" % SIZE, "--position", "-6000,-6000"]


def simulator():
    """The MAR of the first patient in simulation c1 (4 North), as a student sees it at 07:30."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sim_checks"))
    from simlib import serve, launch
    from playwright.sync_api import sync_playwright
    base = serve()
    with sync_playwright() as p:
        b = launch(p)
        pg = b.new_page(viewport={"width": 1024, "height": 640}, device_scale_factor=2)
        pg.goto(base + "ehrsim"); pg.wait_for_selector("#app *")
        unit = pg.evaluate("id=>(SCN[id].units||[]).find(k=>UNITS[k])", "c1")
        pg.evaluate("([u,id])=>{ACT.openUnit({dataset:{u}});ui.name='Student Nurse';ACT.startScenario({dataset:{id}})}", [unit, "c1"])
        pg.click('button[data-act="openChart"][data-id="%s"]' % pg.evaluate("S.assigned")[0])
        for box in pg.locator("#modalRoot input[id^=ppe]").all():
            box.check()
        if pg.locator('#modalRoot [data-act="ppeGo"]').count():
            pg.click('#modalRoot [data-act="ppeGo"]')
        pg.click('[data-act="tab"][data-tab="mar"]'); pg.wait_for_timeout(400)
        png = pg.screenshot()
        b.close()
    return Image.open(io.BytesIO(png))


def game(folder, args):
    """One picture from a game: the game saves it itself, then closes."""
    project = os.path.join(GAMES, folder)
    if not (os.path.isdir(project) and os.path.exists(GODOT)):
        print("skipped: %s or Godot is not on this computer" % project)
        return None
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, "shot.png").replace("\\", "/")
        subprocess.run([GODOT, "--path", "."] + AWAY + ["--"] + [a.replace("{png}", png) for a in args], cwd=project,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        if not os.path.exists(png):
            print("no picture came back from", folder)
            return None
        return Image.open(png).copy()


def critical_cues():
    """The title screen of the web build in this folder, as a new player sees it, with the ambulance at the emergency entrance."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "sim_checks"))
    from simlib import serve, launch
    from playwright.sync_api import sync_playwright
    base = serve()
    with sync_playwright() as p:
        b = launch(p)
        pg = b.new_page(viewport={"width": SIZE[0], "height": SIZE[1]})
        pg.goto(base + "games/critical-cues/play/index.html")
        pg.wait_for_selector("#status", state="detached", timeout=120000)      # the loading picture is gone
        pg.wait_for_timeout(24000)      # the ambulance drives by about now; look at the picture and change this if it is missed
        png = pg.screenshot(timeout=60000)
        b.close()
    return Image.open(io.BytesIO(png))


def rosies_rounds():
    """The title screen, with a made-up player's progress."""
    return game("Rosies-Rounds", ["--screen=title", "--wait=3.5", "--demo", "--shot={png}"])


def save(name, im, size=SIZE):
    im = im.convert("RGB")
    if im.size != size:
        im = im.resize(size, Image.LANCZOS)
    kinds = []
    for kw in (dict(lossless=True, quality=100, method=6), dict(quality=90, method=6)):      # keep the smaller file
        b = io.BytesIO(); im.save(b, "WEBP", **kw); kinds.append(b.getvalue())
    data = min(kinds, key=len)
    olds = []
    for old in glob.glob(f"{OUT}/{name}-shot-????????.webp"):
        os.remove(old)
        olds.append(os.path.basename(old))
    p = f"{OUT}/{name}-shot-{hashlib.sha256(data).hexdigest()[:8]}.webp"
    open(p, "wb").write(data)
    for page in ["index.html"] + glob.glob("games/**/index.html", recursive=True):      # the pages that show the picture
        t = old_t = open(page, encoding="utf-8", newline="").read()
        for old in olds:
            t = t.replace(old, os.path.basename(p))
        if t != old_t:
            open(page, "w", encoding="utf-8", newline="").write(t)
    print(p, len(data) // 1024, "KB")


if __name__ == "__main__":
    SHOTS = {"sim": ("ehr-simulator", simulator), "critical-cues": ("critical-cues", critical_cues), "rosies-rounds": ("rosies-rounds", rosies_rounds)}
    for key in (sys.argv[1:] or list(SHOTS)):
        name, take = SHOTS[key]
        im = take()
        if im is not None:
            save(name, im, SIM_SIZE if key == "sim" else SIZE)
