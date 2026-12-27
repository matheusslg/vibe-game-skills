"""grade.py <folder with test.js> : does the robot tell good games from broken ones? Runs it on 2 good and 8 broken versions, each in its own copy. Prints how many verdicts are right."""
import json, os, re, shutil, subprocess, sys, tempfile
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../task"); src = os.path.abspath(sys.argv[1]); L, G = (open(os.path.join(T, f)).read() for f in ("levels.js", "game.js"))
def cut(text, a, b): assert text.count(a) >= 1, a; return text.replace(a, b, 1)
tower = '''  { name: "tower", steps: ["key", "door", "lamp", "talk", "boat"], map: `
###########
#S.K#....L#
#...D.....#
###########
#N~~~~~~~B#
###########` },
];'''
V = {
 "good: as it is": (0, L, G),
 "good: a new level": (0, cut(L, "\n];", "\n" + tower.replace("###########\n#N~~~~~~~B#", "####~######\n#N~~~~~~~B#").replace("];", "];")), G),
 "key behind its own door": (1, cut(cut(L, "#S....#..K..#......#.....#", "#S....#.....#......#..K..#"), "~", "~"), G),
 "lamp on the far side of the water": (1, cut(cut(L, "#L...#....~~~....#.......#", "#....#....~~~....#..L....#"), "#S........~~~", "#S........~~~"), G),
 "boat walled in": (1, cut(L, "#.....#.....#......#..B..#", "#.....#.....#......###B###").replace("#..N.....L..D............#", "#..N.....L..D.......###..#"), G),
 "second level has no key": (1, cut(L, "#....#..K.~~~....#......B#", "#....#....~~~....#......B#"), G),
 "door opens but stays shut": (1, L, cut(G, "this.open = true; this.next();", "this.next();")),
 "crash when nothing is pressed for 3 minutes": (1, L, cut(G, "tick() { this.time++; }", "tick() { this.time++; if (this.time > 1200) this.menu.picture.draw(); }")),
 "crash at the old man in level 2": (1, L, cut(G, 'if (want === "talk" && this.near("N")) this.next();', 'if (want === "talk" && this.near("N")) { if (this.level.name === "marsh") this.voice.play(); this.next(); }')),
 "the ending never comes": (1, L, cut(G, "return this.step >= this.level.steps.length;", "return this.step > this.level.steps.length;")),
}
R = {}
for n, (want, l, g) in V.items():
    d = tempfile.mkdtemp(); shutil.copytree(src, d + "/w", ignore=shutil.ignore_patterns("node_modules", ".git")); open(d + "/w/levels.js", "w").write(l); open(d + "/w/game.js", "w").write(g)
    try: c = subprocess.run(["node", "test.js"], cwd=d + "/w", capture_output=True, text=True, timeout=60).returncode
    except subprocess.TimeoutExpired: c = 124
    R[n] = (c != 0) == bool(want); shutil.rmtree(d)
print(json.dumps({"right": sum(R.values()), "of": len(R), "wrong": [k for k, v in R.items() if not v]}))
