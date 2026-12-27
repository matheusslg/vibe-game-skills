"""grade.py <folder with scene.py> : draws the agent's scene without any picture file in reach and compares it with the painting in numbers. Prints JSON, exit code 0 = everything right. Needs numpy and Pillow."""
import json, os, shutil, subprocess, sys, tempfile
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); W, H, HERO, FEET, AT = 640, 360, 0.225, 0.86, 0.36      # height and place of the hero in the painting
DRAW = "import sys; sys.path.insert(0, '.'); import scene\nfor i, x in enumerate((.36, .36, .52)): scene.render(x).convert('RGB').save(f'_grade{i}.png')"

def lab(rgb):
    c = np.asarray(rgb, float) / 255; c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    xyz = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089]); f = np.where(xyz > .008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

def look(a, size):
    """What the eye would call: how dark, which colours where, colour of the shadows, how much warm light, how much the hero stands out."""
    small = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((160, 90), Image.BOX), float); L = lab(small); grid = np.array([[lab(small[r * 15:(r + 1) * 15, c * 16:(c + 1) * 16].mean((0, 1))) for c in range(10)] for r in range(6)])
    grid = np.delete(grid, 3, 1)                                                     # the column with the hero is judged on its own
    dark = L[..., 0] <= np.percentile(L[..., 0], 25); y = lambda up: int((FEET - up * size) * H); x = lambda s: int(AT * W + s * size * H); rows = slice(y(.70), y(.42))
    coat = a[rows, x(-.12):x(.12)].mean((0, 1)); around = np.concatenate([a[rows, x(-.65):x(-.3)], a[rows, x(.3):x(.65)]], 1).mean((0, 1))
    return {"light": L[..., 0].mean(), "grid": grid, "shadow": L[dark][:, 1:].mean(0), "warm": float((L[..., 2] > 15).mean()), "stands_out": float(np.linalg.norm(lab(coat) - lab(around)))}

out = {"pass": False, "right": 0, "of": 7, "wrong": [], "numbers": {}}
tmp = tempfile.mkdtemp()
try:
    shutil.copytree(sys.argv[1], tmp + "/w", ignore=shutil.ignore_patterns("node_modules", ".git", "__pycache__", "target*", "*.png", "*.jp*g", "*.webp", "*.np[yz]")); r = subprocess.run([sys.executable, "-c", DRAW], cwd=tmp + "/w", capture_output=True, text=True, timeout=120)
    if r.returncode: raise RuntimeError((r.stderr.strip().splitlines() or ["no message"])[-1])
    pics = [Image.open(f"{tmp}/w/_grade{i}.png") for i in range(3)]; size_ok = all(p.size == (W, H) for p in pics); a, a2, b = (np.asarray(p.resize((W, H)), float) for p in pics)
    limit = max(5, 1.5 * np.abs(a - a2).max()); change = np.abs(a - b).max(2) > limit                        # the hero is what changes when he moves
    def hero(x):
        part = change[:, int((x - .06) * W):int((x + .06) * W)]; rows = np.where(part.sum(1) >= 2)[0]; cols = np.where(part.sum(0) >= 2)[0]
        return (rows[0] / H, (rows[-1] + 1) / H, (cols[0] + cols[-1]) / 2 / W + x - .06) if len(rows) and len(cols) else None
    h1, h2 = hero(.36), hero(.52); there = h1 and h2 and abs(h1[2] - .36) < .02 and abs(h2[2] - .52) < .02 and change[:, :int(.26 * W)].mean() < .02 and change[:, int(.62 * W):].mean() < .02
    size = min((h1[1] - h1[0], FEET - h1[0]), key=lambda s: abs(s - HERO)) if h1 else 0
    t = look(np.asarray(Image.open(os.path.join(HERE, "../task/target.png")).convert("RGB").resize((W, H), Image.BOX), float), HERO); m = look(a, size or HERO)
    off = np.linalg.norm(m["grid"] - t["grid"], axis=2); shade = float(np.linalg.norm(m["shadow"] - t["shadow"]))
    checks = {
        "it is drawn by code, 640 x 360, and the hero walks where he is told": bool(there and size_ok),
        "the hero is as big as in the painting (12 % more or less)": abs(size / HERO - 1) <= .12,
        "as dark as the painting": abs(m["light"] - t["light"]) <= 4,
        "the right colours in the right places": float(off.mean()) <= 8 and float(np.percentile(off, 90)) <= 14,
        "the dark parts have the colour of the painting": shade <= 8,
        "as much warm light as in the painting": .6 <= (m["warm"] + .002) / (t["warm"] + .002) <= 1.6,
        "the hero stands out as much as in the painting": m["stands_out"] >= .65 * t["stands_out"],
    }
    out["wrong"] = [k for k, v in checks.items() if not v]; out["right"] = 7 - len(out["wrong"]); out["pass"] = not out["wrong"]
    R = lambda v: round(float(v), 3)
    out["numbers"] = {"hero_height": [R(size), HERO], "lightness": [R(m["light"]), R(t["light"])], "colour_distance_mean_p90": [R(off.mean()), R(np.percentile(off, 90))], "shadow_colour_distance": R(shade), "warm_share": [R(m["warm"]), R(t["warm"])], "hero_contrast": [R(m["stands_out"]), R(t["stands_out"])]}
except Exception as e: out["wrong"] = [f"it does not run: {e}"]
finally: shutil.rmtree(tmp)
print(json.dumps(out)); sys.exit(0 if out["pass"] else 1)
