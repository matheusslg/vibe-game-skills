#!/usr/bin/env python3
"""ab.py run.csv [--json NAME] : what one thing costs, from ONE run in which it was switched on and off again and again.
run.csv: one line per frame, "arm,ms" with arm off or on (other columns are ignored). Switch at least 8 times, better 16 to 30, 2 to 4 s each, and begin some rounds with "on", others with "off".
The first fifth of each stretch is thrown away (things settle). Prints the difference with its uncertainty (95 %), or says that none can be shown. Two separate runs are refused: they differ by more than the thing you test."""
import csv, json, random, statistics as st, sys
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()

T95 = {1: 12.71, 2: 4.30, 3: 3.18, 4: 2.78, 5: 2.57, 6: 2.45, 7: 2.36, 8: 2.31, 9: 2.26}      # few pairs know little: Student's t, not "twice the error"

def stretches(rows):
    out = []
    for arm, ms in rows:
        if not out or out[-1][0] != arm: out.append((arm, []))
        out[-1][1].append(ms)
    return [(a, st.median(m[len(m) // 5:])) for a, m in out if len(m) >= 10]

def compare(rows):
    s = stretches(rows); arms = {a for a, _ in s}
    if arms != {"on", "off"}: raise SystemExit(f"need the arms on and off, found {sorted(arms)}")
    if len(s) < 8: raise SystemExit(f"only {len(s)} stretches: switch at least 8 times inside one run, or drift looks like a result")
    d = [(b - a) * (1 if y == "on" else -1) for (x, a), (y, b) in zip(s, s[1:]) if x != y]       # neighbours in time only, so slow drift cancels
    pairs = [(d[i] + d[i + 1]) / 2 for i in range(0, len(d) - 1, 2)]                              # a step up and the next step down share the drift
    m = st.mean(pairs); err = 1.16 * T95.get(len(pairs) - 1, 2.23) * st.stdev(pairs) / len(pairs) ** .5      # 1.16: neighbouring pairs share a stretch, so they are not quite independent
    return m, err, len(s), st.mean(v for a, v in s if a == "off")

def read(path):
    R = [(r["arm"].strip().lower(), float(r["ms"])) for r in csv.DictReader(open(path, encoding="utf-8"))]
    if not R: raise SystemExit("no frames in " + path)
    return R

def test():
    r = random.Random(1)
    run = lambda cost, drift: [("on" if k % 2 else "off", 10 + cost * (k % 2) + drift * (k * 120 + i) / 1920 + r.gauss(0, .3)) for k in range(16) for i in range(120)]
    m, e, n, _ = compare(run(.5, 2)); assert abs(m - .5) < .1 and e < .2 and n == 16, (m, e)       # finds 0.5 ms although the whole run drifts by 2 ms
    for n in (8, 16, 30):                                                                          # and invents nothing: a cost of zero is called a cost in about 1 of 20 runs, not more
        few = lambda: [("on" if k % 2 else "off", 10 + x) for k in range(n) for x in [r.gauss(0, .3)] for _ in range(10)]; wrong = sum(abs(m) > e for m, e, *_ in (compare(few()) for _ in range(600))) / 600; assert wrong < .08, (n, wrong)
    try: compare([("off", 10.)] * 500 + [("on", 9.)] * 500); raise AssertionError
    except SystemExit: pass
    import subprocess; assert "ab.py run.csv" in subprocess.run([sys.executable, __file__, "x.csv", "--name", "fog"], capture_output=True, text=True).stderr, "an unknown switch was passed over in silence"
    print("ok")

if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--test"]: test(); sys.exit()
    if len(a) not in (1, 3) or a[1:2] not in ([], ["--json"]): sys.exit(__doc__)
    m, e, n, base = compare(read(a[0]))
    if len(a) == 3: print(json.dumps({a[2] + ".ms": round(m, 3), a[2] + ".uncertainty_ms": round(e, 3)}))
    else: print(f"{n} stretches, {base:.2f} ms without it. " + (f"It costs {m:.2f} +- {e:.2f} ms per frame." if m > e else f"It saves {-m:.2f} +- {e:.2f} ms per frame." if -m > e else f"No difference can be shown ({m:+.2f} +- {e:.2f} ms). Measure longer or call it free."))
