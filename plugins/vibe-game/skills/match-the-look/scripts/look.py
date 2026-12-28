#!/usr/bin/env python3
"""look.py [--target a.png,b.png] shot1.png shot2.png ... [--json] : the look of pictures in numbers. Needs numpy and Pillow.
With --target: target, ours, the difference, and the largest differences first. Pictures without menus or text on them, the same kind of place in both.
Trust large differences; one target picture proves little below 15 %. The numbers show the direction, the eye decides."""
import json, os, sys
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()      # before numpy is asked for
import numpy as np
from PIL import Image
HUES = [("red", 335, 18), ("orange", 18, 40), ("yellow", 40, 65), ("green", 65, 140), ("mint", 140, 175), ("teal", 175, 215), ("blue", 215, 260), ("violet_pink", 260, 335)]
WARM, COLD = ("red", "orange", "yellow"), ("mint", "teal", "blue")

def measure(rgb):
    """rgb: height x width x 3, 0 to 1 as seen on the screen. Results in % of the scale or of the picture."""
    h, w, _ = rgb.shape; y = rgb @ np.array([.2126, .7152, .0722]); mx, mn = rgb.max(2), rgb.min(2); c = mx - mn; r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; d = np.where(c > 1e-6, c, 1)
    hue = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60 % 360; p = np.percentile(y, [1, 5, 50, 95, 99]) * 100
    o = {"brightness_average": y.mean() * 100, "brightness_middle": p[2], "black_level_darkest_1pct": p[0], "nearly_black_area": (y < .04).mean() * 100, "highlights_brightest_1pct": p[4], "bright_area_over_half": (y > .5).mean() * 100, "contrast_spread": y.std() * 100, "range_5_to_95": p[3] - p[1]}
    see = mx > .10; col = see & (c > .05); o["colour_strength"] = c[see].mean() * 100 if see.any() else 0; o["strong_colour_area"] = (c > .5).mean() * 100; o["coloured_area"] = col.mean() * 100      # strongest minus weakest channel: HSV saturation calls every dark pixel colourful
    n = max(col.sum(), 1); share = {k: ((((hue >= a) & (hue < z)) if a < z else ((hue >= a) | (hue < z))) & col).sum() / n * 100 for k, a, z in HUES}; o.update({"share_" + k: v for k, v in share.items()})
    wa, co = sum(share[k] for k in WARM), sum(share[k] for k in COLD); o["warm_of_warm_and_cold"] = wa / max(wa + co, 1e-6) * 100
    for name, lo, hi in (("dark", 0, 1 / 3), ("middle", 1 / 3, 2 / 3), ("light", 2 / 3, 1)): m = (y >= np.quantile(y, lo)) & (y <= np.quantile(y, hi)); o[f"red_minus_blue_{name}_third"] = (r - b)[m].mean() * 100
    s = y[:h // 8 * 8, :w // 8 * 8].reshape(h // 8, 8, w // 8, 8); o["fine_detail"] = s.std((1, 3)).mean() * 100                                                                              # spread inside blocks of 8 x 8 pixels: plain walls are low
    return o

def load(f): im = Image.open(f).convert("RGB"); im = im.resize((1280, max(8, round(im.height * 1280 / im.width))), Image.LANCZOS); return np.asarray(im, float) / 255              # the same width for all, or fine detail cannot be compared
def mean(files): v = [measure(load(f)) for f in files]; return {k: float(np.mean([m[k] for m in v])) for k in v[0]}, v

def test():
    f = lambda c, h=80, w=120: np.ones((h, w, 3)) * np.array(c, float); a = measure(f((1, .5, 0))); assert a["share_orange"] == 100 and a["warm_of_warm_and_cold"] == 100 and a["contrast_spread"] < 1e-9
    assert measure(f((0, .5, .45)))["share_mint"] == 100 and measure(f((1, .1, .1)))["share_red"] == 100; g = measure(f((.5, .5, .5))); assert g["coloured_area"] == 0 and abs(g["brightness_average"] - 50) < 1e-6
    m = measure(np.concatenate([f((0, 0, 0)), f((1, 1, 1))], 1)); assert abs(m["contrast_spread"] - 50) < 1e-6 and m["nearly_black_area"] == 50; print("ok")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--test"]: test(); sys.exit()
    js = "--json" in a; a = [x for x in a if x != "--json"]; T = a.pop(a.index("--target") + 1).split(",") if "--target" in a else None; a = [x for x in a if x != "--target"]
    if not a: sys.exit(__doc__)
    ours, each = mean(a)
    if js: print(json.dumps({"look." + k: round(v, 2) for k, v in ours.items()})); sys.exit()
    if not T:
        print(f"{'':28}" + "".join(f"{os.path.splitext(os.path.basename(f))[0][-12:]:>13}" for f in a)); [print(f"{k:28}" + "".join(f"{m[k]:13.1f}" for m in each)) for k in ours]; sys.exit()
    want, _ = mean(T); far = lambda k: abs(ours[k] - want[k]) / max(abs(want[k]), 5); print(f"{'(% ; largest difference first)':34}{'target':>9}{'ours':>9}{'ours from-to':>16}")
    for k in sorted(ours, key=far, reverse=True): lo, hi = min(m[k] for m in each), max(m[k] for m in each); print(f"{k:34}{want[k]:9.1f}{ours[k]:9.1f}{f'{lo:.1f}-{hi:.1f}':>16}  {'<-- ' + ('too high' if ours[k] > want[k] else 'too low') if far(k) > .15 else 'close'}")
