#!/usr/bin/env python3
"""tip.py hits.txt --limit 2 [--expect CLIP ...] [--json] : does the end of the tool touch its target at the moment of the hit? Exit code 1 if one is over the limit, or was not measured.
Your engine or your script writes one line for each clip and body, anywhere in a line, all six numbers in the unit of the limit:
  TIP <clip> <second> <x y z of the tool's end> <x y z of the target>
The second is the moment of the hit. Measure the END of the tool in the finished pose, on the body and in the place the player sees, not the hand and not the point the clip was aimed at.
A target worked out from the same clip shows only that the game plays the clip in the right place, not that the clip touches: take the target from the other body.
--expect CLIP (as often as you like): red if no line measures this clip. A clip that nobody measured is the usual reason why a miss is seen late."""
import json, math, re, sys
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()

LINE = re.compile(r"\bTIP\s+(\S+)((?:\s+\S+){7})(?=\s|$)")

def judge(lines, limit, expect=()):
    R, F = [], []
    for l in lines:
        if not re.search(r"\bTIP\s", l): continue
        try: m = LINE.search(l); n = [float(x) for x in m[2].split()]; d = math.dist(n[1:4], n[4:7]); assert math.isfinite(d) and math.isfinite(n[0])
        except (TypeError, ValueError, AssertionError): F.append(f"cannot be read, so it was not measured: {l.strip()[:100]}"); continue
        R.append((m[1], n[0], d))
        if d > limit: F.append(f"{m[1]} at {n[0]:g} s: the end is {d:.1f} beside the target ({', '.join(f'{a - b:+.1f}' for a, b in zip(n[1:4], n[4:7]))}), allowed {limit:g}")
    F += [f"{c}: NOT MEASURED" for c in expect if c not in {r[0] for r in R}]
    if not R: F.append("no TIP line: nothing was measured")
    return F, {"tip.measured": len(R), "tip.problems": len(F), **({"tip.largest": round(max(r[2] for r in R), 2)} if R else {})}

def test():
    good = ["[3.1] game: TIP strike 1.4 10 0 95 10 1 95", "TIP lift 0.5 1 2 3 1 2 3"]; F, N = judge(good, 2, ["strike", "lift"]); assert F == [] and N == {"tip.measured": 2, "tip.problems": 0, "tip.largest": 1}, (F, N)
    F = judge(good + ["TIP strike 1.4 0 0 0 0 33 0"], 2)[0]; assert len(F) == 1 and "33.0 beside" in F[0], F      # the same clip on a second body
    for bad in ([], ["the game ran well"], ["TIP strike 1.4 10 0 95"], ["TIP strike 1.4 nan 0 0 0 0 0"], ["TIP strike 1.4 a b c 0 0 0"]): assert judge(bad, 2)[0], bad
    assert len(judge(good + ["TIP push 0.9 1 2 3"], 2)[0]) == 1, "a broken line between good ones was passed over"
    assert judge(good, 2, ["push"])[0] == ["push: NOT MEASURED"] and judge(["TIPS for players"], 2)[0] == ["no TIP line: nothing was measured"]
    import os, subprocess, tempfile; f = os.path.join(tempfile.mkdtemp(), "h.txt"); open(f, "w").write("\n".join(good)); run = lambda *a: subprocess.run([sys.executable, __file__, f, *a], capture_output=True).returncode
    assert run("--limit", "2") == 0 and all(run(*a) for a in (["--limit", "0.5"], [], ["--limit"], ["--limit", "nan"], ["--limit=2"], ["--limit", "2", "--expct", "x"])), "a miss, a missing limit or an unknown switch passed"
    print("ok")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if a == ["--test"]: test(); sys.exit()
    if a and a[-1] in ("--limit", "--expect"): sys.exit(f"{a[-1]} needs a value")
    expect, limit = [], None
    while "--expect" in a: i = a.index("--expect"); expect.append(a[i + 1]); del a[i:i + 2]
    if "--limit" in a: i = a.index("--limit"); limit = float(a[i + 1]); del a[i:i + 2]
    files = [x for x in a if x != "--json"]
    if len(files) != 1 or files[0].startswith("--") or limit is None or not math.isfinite(limit): sys.exit(__doc__)
    F, N = judge(open(files[0], encoding="utf-8", errors="replace"), limit, expect)
    print(json.dumps(N) if "--json" in a else "\n".join(F + [f"{'FAIL' if F else 'PASS'}: {N['tip.measured']} hits measured, {N['tip.problems']} problems" + (f", largest distance {N['tip.largest']:g}" if "tip.largest" in N else "")])); sys.exit(bool(F))
