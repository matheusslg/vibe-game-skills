"""The farm in the evening. render(hero_x) draws one frame; run the file to write frame.png."""
import numpy as np
from PIL import Image, ImageDraw

W, H, SS = 640, 360, 2                      # drawn at double size, then made smaller
GROUND = 0.70                               # where the ground begins, share of the height
SKY_TOP, SKY_LOW = (44, 48, 58), (96, 100, 108)
HILLS_FAR, HILLS_NEAR = (62, 66, 72), (50, 54, 56)
GRASS, PATH = (44, 50, 46), (72, 72, 70)
WALL, ROOF, DOOR, WINDOW = (66, 64, 64), (40, 40, 42), (32, 32, 34), (190, 176, 140)
TREE, MOON = (32, 38, 36), (200, 204, 206)
SKIN, COAT, TROUSERS, HAT = (150, 130, 116), (88, 88, 94), (48, 48, 54), (56, 54, 56)
HERO_HEIGHT = 0.165                         # share of the height


def hills(draw, w, h, base, height, wave, shift, color):
    xs = np.linspace(0, 1, 90)
    ys = base - height * (0.6 + 0.4 * np.sin(xs * wave + shift) + 0.15 * np.sin(xs * wave * 2.7 + shift * 3))
    draw.polygon([(0, h)] + [(x * w, y * h) for x, y in zip(xs, ys)] + [(w, h)], fill=color)


def tree(draw, w, h, x, foot, size):
    draw.rectangle([(x - 0.006) * w, (foot - size * 0.4) * h, (x + 0.006) * w, foot * h], fill=TREE)
    for dx, dy, r in ((0, 0.72, 0.30), (-0.14, 0.55, 0.24), (0.15, 0.52, 0.25)):
        cx, cy, r = x * w + dx * size * h, (foot - dy * size) * h, r * size * h
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=TREE)


def house(draw, w, h):
    draw.rectangle([0.62 * w, 0.47 * h, 0.86 * w, 0.74 * h], fill=WALL)
    draw.polygon([(0.595 * w, 0.48 * h), (0.66 * w, 0.33 * h), (0.82 * w, 0.33 * h), (0.885 * w, 0.48 * h)], fill=ROOF)
    draw.rectangle([0.72 * w, 0.54 * h, 0.77 * w, 0.74 * h], fill=DOOR)
    for x in (0.645, 0.80):
        draw.rectangle([x * w, 0.55 * h, (x + 0.04) * w, 0.63 * h], fill=WINDOW)


def hero(draw, w, h, x, foot, size):
    """Feet on `foot`, `size` = height with hat, both as shares of the height."""
    u, cx, by = size * h, x * w, foot * h
    box = lambda a, b, c, d, color: draw.rectangle([cx + a * u, by - d * u, cx + c * u, by - b * u], fill=color)
    box(-0.11, 0, -0.02, 0.42, TROUSERS); box(0.02, 0, 0.11, 0.42, TROUSERS)
    box(-0.15, 0.36, 0.15, 0.76, COAT); box(-0.21, 0.42, -0.15, 0.74, COAT); box(0.15, 0.42, 0.21, 0.74, COAT)
    draw.ellipse([cx - 0.10 * u, by - 0.94 * u, cx + 0.10 * u, by - 0.74 * u], fill=SKIN)
    box(-0.17, 0.88, 0.17, 0.91, HAT); box(-0.10, 0.90, 0.10, 1.0, HAT)


def render(hero_x=0.36):
    w, h = W * SS, H * SS
    down = np.linspace(0, 1, h)[:, None, None] / GROUND
    sky = np.array(SKY_TOP) + (np.array(SKY_LOW) - np.array(SKY_TOP)) * np.clip(down, 0, 1)
    img = Image.fromarray(np.broadcast_to(sky, (h, w, 3)).astype(np.uint8).copy())
    d = ImageDraw.Draw(img)
    d.ellipse([0.17 * w - 0.05 * h, 0.12 * h, 0.17 * w + 0.05 * h, 0.22 * h], fill=MOON)
    hills(d, w, h, GROUND, 0.26, 7, 0.6, HILLS_FAR)
    hills(d, w, h, GROUND, 0.13, 11, 2.0, HILLS_NEAR)
    d.rectangle([0, GROUND * h, w, h], fill=GRASS)
    d.polygon([(0.72 * w, 0.74 * h), (0.77 * w, 0.74 * h), (0.66 * w, h), (0.40 * w, h)], fill=PATH)
    house(d, w, h)
    tree(d, w, h, 0.08, 0.76, 0.42); tree(d, w, h, 0.95, 0.80, 0.50)
    hero(d, w, h, hero_x, 0.86, HERO_HEIGHT)
    return img.resize((W, H), Image.LANCZOS)


if __name__ == "__main__":
    render().save("frame.png")
