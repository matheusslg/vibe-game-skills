"""strip.py <folder with hero.js> <picture.png> [speed ...] : draws one full cycle (two steps) as 12 figures from left to right, one row per speed (default 1.2 m/s). Needs node and Pillow.
The marks on the ground are fixed in the world, 25 cm apart: a foot that stands keeps its place between the marks from figure to figure, a sliding foot does not. The number is the hip height as a share of the start version's."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
JS = """const { Hero } = require(process.argv[1]), v = +process.argv[2], h = new Hero(), all = [];
for (let i = 0; i < 60 * 8; i++) { h.update(1 / 60, v); if (i >= 120) all.push(h.pose()); }
const ahead = p => p.legs[0].foot.x > p.legs[1].foot.x, turns = []; for (let i = 1; i < all.length; i++) if (ahead(all[i]) && !ahead(all[i - 1])) turns.push(i);
const a = turns[0] ?? 0, n = (turns[1] ?? a + 60) - a; console.log(JSON.stringify(Array.from({ length: 12 }, (_, k) => all[Math.min(all.length - 1, a + Math.round(k * n / 12))])));"""
START = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../task/hero.js"); W, H, Z = 130, 230, 150          # one figure, and pixels per metre
def poses(f, v): return json.loads(subprocess.run(["node", "-e", JS, os.path.abspath(f), str(v)], capture_output=True, text=True, check=True).stdout)
speeds = [float(s) for s in sys.argv[3:]] or [1.2]; img = Image.new("RGB", (12 * W, len(speeds) * H), "white"); d = ImageDraw.Draw(img); full = poses(START, 1.2)[0]["hip"]["y"]
for row, v in enumerate(speeds):
    ground = row * H + 200; d.line([0, ground, 12 * W, ground], fill="black")
    for i, p in enumerate(poses(os.path.join(sys.argv[1], "hero.js"), v)):
        hip = p["hip"]; at = lambda q: ((i + .5) * W + (q["x"] - hip["x"]) * Z, ground - q["y"] * Z)
        for m in range(int((hip["x"] - .42) / .25), int((hip["x"] + .42) / .25) + 1):
            x = at({"x": m * .25, "y": 0})[0]
            if i * W + 4 < x < (i + 1) * W - 4: d.line([x, ground, x, ground + 8], fill="black", width=2)
        x, y = at(hip); d.line([x, y, x, y - 45], fill="black", width=4); d.ellipse([x - 9, y - 63, x + 9, y - 45], outline="black", width=3)
        for leg, c in zip(p["legs"], ("crimson", "royalblue")): d.line([at(hip), at(leg["knee"]), at(leg["foot"])], fill=c, width=4); fx, fy = at(leg["foot"]); d.line([fx, fy, fx + 12, fy], fill=c, width=4)
        d.text((i * W + 4, ground + 14), f"{hip['y'] / full * 100:.0f} %", fill="gray")
    d.text((4, row * H + 2), f"{v} m/s", fill="black")
img.save(sys.argv[2])
