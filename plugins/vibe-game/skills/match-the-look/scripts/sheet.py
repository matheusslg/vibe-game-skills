#!/usr/bin/env python3
"""sheet.py out.jpg columns width picture1 picture2 ... : one labelled sheet, so that many pictures are really looked at. Needs Pillow.
Keep each picture at least 600 px wide on the sheet and open the worst ones at full size: small sheets hide floating objects, wrong shadows and unreadable text.
Stops if two files with different names show exactly the same picture: then one of the things you wanted to see was never drawn."""
import hashlib, os, sys
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()      # before numpy is asked for
from PIL import Image, ImageDraw

def main(a):
    if len(a) < 4: sys.exit(__doc__)
    out, cols, W = a[0], int(a[1]), int(a[2]); files = a[3:]; rows = [files[i:i + cols] for i in range(0, len(files), cols)]; strips, seen = [], {}
    for r in rows:
        ims = [Image.open(f).convert("RGB") for f in r]
        for i, f in zip(ims, r): seen.setdefault((i.size, hashlib.sha256(i.tobytes()).digest()), set()).add(os.path.abspath(f))      # the picture, not the file: render programs write the time into it
        ims = [i.resize((W, max(1, round(i.height * W / i.width))), Image.LANCZOS) for i in ims]; s = Image.new("RGB", (W * cols, max(i.height for i in ims) + 22), (20, 20, 20)); d = ImageDraw.Draw(s)
        for k, (i, f) in enumerate(zip(ims, r)): s.paste(i, (k * W, 22)); d.text((k * W + 6, 5), os.path.basename(f), fill=(255, 255, 255))
        strips.append(s)
    same = [sorted(v) for v in seen.values() if len(v) > 1]
    if same: sys.exit("NOT WRITTEN, the same picture under different names:\n" + "\n".join("  " + " = ".join(v) for v in same))
    S = Image.new("RGB", (W * cols, sum(s.height for s in strips))); y = 0
    for s in strips: S.paste(s, (0, y)); y += s.height
    S.save(out, quality=90); print(out, S.size, len(files), "pictures")

def test():
    import tempfile; from PIL.PngImagePlugin import PngInfo; d = tempfile.mkdtemp() + "/"; t = PngInfo(); t.add_text("Date", "another time"); a = Image.new("RGB", (64, 36), (90, 20, 20)); b = a.copy(); b.putpixel((3, 3), (91, 20, 20))
    a.save(d + "walk.png"); a.save(d + "run.png", pnginfo=t); b.save(d + "sit.png"); assert open(d + "walk.png", "rb").read() != open(d + "run.png", "rb").read()
    try: main([d + "bad.jpg", "2", "60", d + "walk.png", d + "sit.png", d + "run.png"]); raise AssertionError("one picture saved twice went through")
    except SystemExit as e: assert "run.png = " in str(e) and "sit.png" not in str(e) and not os.path.exists(d + "bad.jpg"), e
    main([d + "good.jpg", "2", "60", d + "walk.png", d + "sit.png", d + "walk.png"]); assert Image.open(d + "good.jpg").width == 120; print("ok")      # one pixel is a difference; the same file twice on purpose is allowed

if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(sys.argv[1:])
