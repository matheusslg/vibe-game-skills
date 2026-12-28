#!/usr/bin/env python3
"""targets.py check targets.json numbers.json [more.json ...] [--note TEXT] : wanted against measured, with the value of the round before. Exit code 1 if anything fails OR was not measured.
targets.py history targets.json [name] : how each number moved over the rounds
targets.json: {"targets": [{"name": "jump.delay_ms", "max": 50, "from": "source" | "measured" | "guess" | "choice", "how": "node measure_jump.js", "why": "..."}]}   use min, max or both
numbers.json: a flat list {"jump.delay_ms": 33}. Every tool in this library prints it with --json. Rounds are kept in <targets>.history.jsonl beside the targets."""
import json, math, os, sys, time
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()

def verdict(t, v):
    if v is None: return "NOT MEASURED"
    if not math.isfinite(v): return "FAIL, not a number"
    if "min" in t and v < t["min"]: return f"FAIL, {t['min'] - v:g} too low"
    if "max" in t and v > t["max"]: return f"FAIL, {v - t['max']:g} too high"
    return "pass"

def wanted(t): return " to ".join(f"{t[k]:g}" for k in ("min", "max") if k in t) if "min" in t and "max" in t else f">= {t['min']:g}" if "min" in t else f"<= {t['max']:g}"

def load(path):
    T = json.load(open(path, encoding="utf-8"))["targets"]
    for t in T:
        assert "name" in t and ("min" in t or "max" in t), f"a target needs a name and min or max: {t}"
        assert all(math.isfinite(t[k]) for k in ("min", "max") if k in t), f"{t['name']}: a limit is not a number, every value would pass"
        assert t.get("from") in ("source", "measured", "guess", "choice"), f"{t['name']}: \"from\" must be source, measured, guess or choice, so that nobody takes a guess for a fact"
    return T

def rounds(path): return [json.loads(l) for l in open(path + ".history.jsonl", encoding="utf-8")] if os.path.exists(path + ".history.jsonl") else []

def check(path, files, note):
    T, now = load(path), {}
    if not T: print("the list has no targets: nothing was checked"); return 1
    for f in files: now.update({k: v for k, v in json.load(open(f, encoding="utf-8")).items() if isinstance(v, (int, float))})
    old = rounds(path); last = old[-1]["numbers"] if old else {}; bad = 0
    print(f"{'what':34}{'wanted':>16}{'before':>10}{'now':>10}  verdict")
    for t in T:
        v, r = now.get(t["name"]), verdict(t, now.get(t["name"])); bad += r != "pass"; b = last.get(t["name"])
        print(f"{t['name'][:33]:34}{wanted(t):>16}{'-' if b is None else format(b, '.4g'):>10}{'-' if v is None else format(v, '.4g'):>10}  {r}{'  (the target is a guess)' if t['from'] == 'guess' and r != 'pass' else ''}")
    worse = [t["name"] for t in T if verdict(t, last.get(t["name"])) == "pass" and verdict(t, now.get(t["name"])) != "pass"]
    if worse: print("PASSED LAST ROUND, NOT NOW: " + ", ".join(worse))
    open(path + ".history.jsonl", "a", encoding="utf-8").write(json.dumps({"time": time.strftime("%Y-%m-%d %H:%M"), "note": note, "numbers": now}) + "\n")
    print(f"{len(T) - bad} of {len(T)} pass"); return bad

def history(path, name=None):
    R = rounds(path)
    for t in load(path):
        if name in (None, t["name"]): print(f"{t['name']} (wanted {wanted(t)}): " + " -> ".join("-" if r["numbers"].get(t["name"]) is None else f"{r['numbers'][t['name']]:g}" for r in R))

def test():
    assert verdict({"max": 50}, 83) == "FAIL, 33 too high" and verdict({"min": 60, "max": 150}, 100) == "pass" and verdict({"min": 1}, None) == "NOT MEASURED" and wanted({"min": 1, "max": 2}) == "1 to 2"
    assert verdict({"max": 5}, float("nan")) != "pass" and verdict({"min": 5}, float("inf")) != "pass"
    import subprocess; assert "targets.py check targets.json" in subprocess.run([sys.executable, __file__, "history", "x.json", "--foo"], capture_output=True, text=True).stderr, "an unknown switch was passed over in silence"
    import tempfile; d = tempfile.mkdtemp(); p = d + "/t.json"; json.dump({"targets": [{"name": "a", "max": 5, "from": "guess"}, {"name": "b", "min": 1, "from": "choice"}]}, open(p, "w")); json.dump({"a": 4, "b": 2}, open(d + "/1", "w")); json.dump({"a": 9}, open(d + "/2", "w"))
    assert check(p, [d + "/1"], "") == 0 and check(p, [d + "/2"], "") == 2 and len(rounds(p)) == 2
    json.dump({"targets": []}, open(p, "w")); assert check(p, [d + "/1"], ""), "an empty list passed"
    json.dump({"targets": [{"name": "a", "max": float("nan"), "from": "guess"}]}, open(p, "w"))
    try: load(p); raise SystemExit("a limit that is not a number was accepted")
    except AssertionError: print("ok")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")      # an arrow in a text must not stop the tool on a computer with an older character set
    a = sys.argv[1:]; a[-1:] == ["--note"] and sys.exit("--note needs a value"); note = a.pop(a.index("--note") + 1) if "--note" in a else ""; a = [x for x in a if x != "--note"]
    if a == ["--test"]: test()
    elif len(a) >= 3 and a[0] == "check": sys.exit(check(a[1], a[2:], note) > 0)
    elif len(a) >= 2 and a[0] == "history" and not any(x.startswith("--") for x in a): history(*a[1:3])
    else: sys.exit(__doc__)
