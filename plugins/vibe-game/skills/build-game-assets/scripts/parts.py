#!/usr/bin/env python3
"""parts.py parts.json [--json] : checks the sizes of an object by arithmetic BEFORE anybody builds it.
parts.json: {"unit": "mm", "tolerance": 2, "parts": [{"name": "leg_1", "at": [x, y, z], "size": [x, y, z], "on": "seat" | "ground" | ["leg_1", "leg_2"], "material": "steel", "inside": {"min": [x, y, z], "max": [x, y, z]}, "into": ["seat"]}]}
at = the middle of the part, z up, ground at z = 0. "on" = what holds it. "inside" = the box it must stay in (optional). "into" = parts it is allowed to go into (a screw, a tenon).
Reports: outside its box, below the ground, not touching what holds it, held by nothing, two parts in the same place.
Boxes only, not turned: give a slanted part the box around it and list its neighbours in "into"."""
import json, sys
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()

def problems(d):
    try: json.dumps(d, allow_nan=False)
    except ValueError: return ["the list contains NaN or infinity: every comparison with it would pass, so nothing was checked"]
    tol = d.get("tolerance", 1); u = d.get("unit", ""); B = {}; out = [] if d["parts"] else ["the list has no parts: nothing was checked"]
    for p in d["parts"]:
        if p["name"] in B: out.append(f"{p['name']}: the name is used twice")
        B[p["name"]] = ([c - s / 2 for c, s in zip(p["at"], p["size"])], [c + s / 2 for c, s in zip(p["at"], p["size"])], p)
    gap = lambda a, b: max(max(a[0][i] - b[1][i], b[0][i] - a[1][i]) for i in range(3))          # below 0: they overlap by that much
    def holders(p): h = p.get("on", []); return [h] if isinstance(h, str) else h
    for n, (lo, hi, p) in B.items():
        if min(p["size"]) <= 0: out.append(f"{n}: a size is zero or negative")
        if lo[2] < -tol: out.append(f"{n}: {-lo[2]:g} {u} below the ground")
        box = p.get("inside")
        for i, ax in enumerate("xyz") if box else ():
            if lo[i] < box["min"][i] - tol: out.append(f"{n}: {box['min'][i] - lo[i]:g} {u} outside its box ({ax}, low side)")
            if hi[i] > box["max"][i] + tol: out.append(f"{n}: {hi[i] - box['max'][i]:g} {u} outside its box ({ax}, high side)")
        if not holders(p): out.append(f"{n}: nothing holds it (\"on\" is missing)")
        for h in holders(p):
            if h == "ground": g = lo[2]
            elif h not in B: out.append(f"{n}: is held by {h}, which does not exist"); continue
            else: g = gap(B[n], B[h])
            if g > tol: out.append(f"{n}: {g:g} {u} away from {h}, which should hold it")
    safe = {"ground"}; more = True
    while more: more = [n for n, (_, _, p) in B.items() if n not in safe and any(h in safe for h in holders(p))]; safe |= set(more)
    out += [f"{n}: no chain of parts leads from it to the ground" for n, (_, _, p) in B.items() if n not in safe and holders(p)]
    N = list(B)
    for i, a in enumerate(N):
        for b in N[i + 1:]:
            if b in B[a][2].get("into", []) or a in B[b][2].get("into", []): continue
            g = gap(B[a], B[b])
            if g < -tol: out.append(f"{a} and {b}: {-g:g} {u} into each other")
    return out

def test():
    box = lambda n, at, size, on, **k: dict(name=n, at=at, size=size, on=on, **k)
    good = {"unit": "mm", "parts": [box("leg_1", [0, 0, 200], [40, 40, 400], "ground"), box("leg_2", [500, 0, 200], [40, 40, 400], "ground"), box("seat", [250, 0, 415], [600, 300, 30], ["leg_1", "leg_2"], inside={"min": [-60, -160, 0], "max": [560, 160, 440]})]}
    assert problems(good) == [] and problems({"parts": []}), problems(good)
    for k in ("at", "size"): nan = json.loads(json.dumps(good)); nan["parts"][0][k][1] = float("nan"); assert problems(nan), f"NaN in {k} passed"
    bad = json.loads(json.dumps(good)); bad["parts"][2]["at"][2] = 460; bad["parts"].append(box("lamp", [0, 0, 100], [30, 30, 30], "seat")); r = "\n".join(problems(bad))
    assert "away from leg_1" in r and "outside its box (z, high side)" in r and "leg_1 and lamp" in r and "lamp: 330" in r, r; print("ok")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")      # an arrow in a text must not stop the tool on a computer with an older character set
    a = [x for x in sys.argv[1:] if x != "--json"]
    if a == ["--test"]: test(); sys.exit()
    if len(a) != 1: sys.exit(__doc__)
    d = json.load(open(a[0], encoding="utf-8")); r = problems(d)
    print(json.dumps({"parts.problems": len(r), "parts.count": len(d["parts"])}) if "--json" in sys.argv else "\n".join(r + [f"{len(d['parts'])} parts, {len(r)} problems"])); sys.exit(bool(r))
