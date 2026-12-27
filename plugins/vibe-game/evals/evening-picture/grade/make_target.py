"""Paints task/target.png (1280 x 720). Not part of what the agent gets."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../task")); import scene as s
W, H = 1280, 720
s.WALL, s.ROOF, s.DOOR, s.WINDOW, s.TREE = (74, 56, 78), (44, 32, 62), (40, 24, 40), (255, 196, 96), (20, 24, 48)
s.SKIN, s.COAT, s.TROUSERS, s.HAT = (232, 168, 120), (186, 72, 54), (52, 44, 78), (110, 54, 48)
y = np.linspace(0, 1, H)[:, None, None] / s.GROUND
def ramp(stops):
    p = [a for a, _ in stops]; return np.concatenate([np.interp(y, p, [c[i] for _, c in stops]) for i in range(3)], 2)
img = Image.fromarray(np.broadcast_to(ramp([(0, (26, 26, 66)), (0.45, (66, 48, 104)), (0.8, (150, 84, 112)), (1, (206, 122, 104))]), (H, W, 3)).astype(np.uint8).copy())
d = ImageDraw.Draw(img); d.ellipse([0.17 * W - 0.05 * H, 0.12 * H, 0.17 * W + 0.05 * H, 0.22 * H], fill=(238, 226, 204))
s.hills(d, W, H, s.GROUND, 0.26, 7, 0.6, (112, 72, 112)); s.hills(d, W, H, s.GROUND, 0.13, 11, 2.0, (66, 48, 88))
d.rectangle([0, s.GROUND * H, W, H], fill=(24, 34, 58)); d.polygon([(0.72 * W, 0.74 * H), (0.77 * W, 0.74 * H), (0.66 * W, H), (0.40 * W, H)], fill=(58, 52, 78))
s.house(d, W, H); s.tree(d, W, H, 0.08, 0.76, 0.42); s.tree(d, W, H, 0.95, 0.80, 0.50)
a = np.asarray(img).astype(float); X, Y = np.meshgrid(np.arange(W) / W, np.arange(H) / H)
def light(cx, cy, rx, ry, power, color): return (power * np.exp(-(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2)))[..., None] * np.array(color)
a += light(0.745, 0.82, 0.17, 0.10, 0.62, (255, 150, 60)) + light(0.665, 0.59, 0.07, 0.11, 0.35, (255, 150, 60)) + light(0.82, 0.59, 0.07, 0.11, 0.35, (255, 150, 60))
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); s.hero(ImageDraw.Draw(img), W, H, 0.36, 0.86, 0.225)
rng = np.random.default_rng(4)                             # brush strokes and paper
strokes = Image.fromarray((rng.random((H // 3, W // 16)) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
grain = (np.asarray(strokes).astype(float) - 127) / 127 * 7 + rng.normal(0, 3, (H, W))
soft = np.asarray(img.filter(ImageFilter.GaussianBlur(1.2))).astype(float) + grain[..., None]
Image.fromarray(np.clip(soft, 0, 255).astype(np.uint8)).save(os.path.join(HERE, "../task/target.png"))
