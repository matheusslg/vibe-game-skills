#!/usr/bin/env python3
"""playlog.py game.log [--slow SECONDS] [--version V] [--expect TEXT] [--json] : judges a run of the robot player from what the game wrote. A run is only green if every step was PLAYED.
The game writes one line for each event, anywhere in a line:
  ROBOT START <version>           ROBOT STEP <name>            the step has begun
  ROBOT DONE <name>               finished by playing          ROBOT END            the ending was reached
  ROBOT SKIP|FORCED|TELEPORT|STUCK <name> <why>                the robot got help or gave up: counts as a failure
Lines may begin with a time in seconds, "[123.4]", so that the length of each step is known. --version V: a log that another build wrote is red.
--expect TEXT (as often as you like): red if no line contains TEXT. Name what the game writes when the variant you ordered really runs, not the switch itself: a log may repeat its own start line."""
import json, re, sys
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()
L = re.compile(r"(?:^\[(\d+(?:\.\d+)?)\])?.*?\bROBOT (START|STEP|DONE|END|SKIP|FORCED|TELEPORT|STUCK)\b\s*(\S*)\s*(.*)"); 
BAD = re.compile(r"\b(fatal|assert(ion)? failed|missing|traceback|segmentation fault|core dumped|panicked|default material will be used)\b|\berror\s*:|\bscript error\b|(?-i:[a-z]Error\b|\bERROR\b|\bSIG(SEGV|ABRT|BUS|ILL)\b)|\berror [A-Z]+\d+\b|\bsignal \d+ caught\b|(?<!the )\b\w*exception\b", re.I)
NONE = re.compile(r"\b(no|without( any)?)\s+(\w+\s+)?(missing|fatal|errors?|exceptions?)\b|\b0\s+(\w+\s+)?(missing \w+s|fatal \w+s|errors|exceptions)\b|\b(missing|errors?|exceptions?)( \w+)?\s*[:=]\s*(0|none)\b", re.I)

def judge(lines, slow=None, version=None, expect=()):
    lines = list(lines); steps, order, help_, errors, start, end, now, t = {}, [], [], [], None, False, None, None
    for l in lines:
        m = L.search(l)
        if not m:
            if BAD.search(NONE.sub('', l)): errors.append(l.strip()[:160])
            continue
        t = float(m[1]) if m[1] else t; what, name, why = m[2], m[3], m[4].strip()
        if what == "START": start = name
        elif what == "STEP": now = name; order.append(name); steps[name] = [t, None, False]
        elif what == "DONE" and name in steps: steps[name][1:] = [t, True]
        elif what == "END": end = True
        elif what not in ("DONE",): help_.append(f"{what} in {name or now}{': ' + why if why else ''}")
    long = {n: s[1] - s[0] for n, s in steps.items() if s[2] and s[0] is not None and s[1] is not None}; open_ = [n for n in steps if not steps[n][2]]; F = []
    if start is None: F.append("the log has no ROBOT START: the game never ran")
    elif version and start != version: F.append(f"the log is from build {start or '(none named)'}, not {version}")
    if not order: F.append("no ROBOT STEP: nothing was played")
    F += [f"expected, but not in the log: {e!r}" for e in expect if not e or not any(e in l for l in lines)]
    F += help_ + [f"{n}: begun, never finished by playing" for n in open_] + ([] if end else ["the ending was not reached"]) + [f"{n}: {s:.0f} s, more than {slow:g}" for n, s in long.items() if slow and s > slow] + [f"error in the log: {e}" for e in errors[:10]]
    return F, {"robot.steps_begun": len(steps), "robot.steps_played": sum(s[2] for s in steps.values()), "robot.helped": len(help_), "robot.errors_in_log": len(errors), "robot.reached_end": int(end), "robot.longest_step_s": round(max(long.values(), default=0), 1)}

def test():
    good = ["[0] ROBOT START 12", "[1] ROBOT STEP key", "[9.5] x: ROBOT DONE key", "[10] ROBOT STEP door", "[70] ROBOT DONE door", "[71] ROBOT END"]; assert judge(good)[0] == [] and judge(good)[1]["robot.longest_step_s"] == 60 and len(judge(good, 30)[0]) == 1
    f = judge(good[:3] + ["[70] ROBOT TELEPORT door after 60 s", "[70] ROBOT STEP door", "[71] ROBOT END", "Missing clip walk_2"])[0]; assert len(f) == 3 and "TELEPORT" in f[0], f
    assert judge([])[0] and judge(["ROBOT START 12", "ROBOT END"])[0]                       # nothing played is not green
    for bad in ("NullReferenceException: x", "Traceback (most recent call last):", "TypeError: x is undefined", "SCRIPT ERROR: x", "ERROR: x", "Segmentation fault: 11", "LOD 0 missing", "[ERROR] could not load level", "error CS0103: x", "SIGSEGV", "Signal 11 caught", "Warning: Default Material will be used in game"): assert len(judge(good + [bad])[0]) == 1, bad
    for fine in ("0 missing files", "missing files: 0", "Error: none", "no errors", "a night of terror", "all but the exception of one"): assert judge(good + [fine])[0] == [], fine
    assert judge(good, version="12")[0] == [] and judge(good, version="13")[0]
    film = good + ["FILM ending_rain 22.0"]; assert judge(film, expect=["ending_rain", "ROBOT START 12"])[0] == [] and len(judge(film, expect=["ending_rain", "ending_sun", ""])[0]) == 2      # another variant ran; an empty text is no check
    n = judge(good[:3] + good[1:])[1]; assert n["robot.steps_begun"] == n["robot.steps_played"] == 2, n      # a step that was tried twice is one step
    import subprocess; assert "playlog.py game.log" in subprocess.run([sys.executable, __file__, "x.log", "--version=13"], capture_output=True, text=True).stderr, "an unknown switch was passed over in silence"
    print("ok")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")      # an arrow in a text must not stop the tool on a computer with an older character set
    a = sys.argv[1:]
    if a == ["--test"]: test(); sys.exit()
    if a and a[-1] in ("--expect", "--slow", "--version"): sys.exit(f"{a[-1]} needs a value")
    expect = []
    while "--expect" in a: i = a.index("--expect"); expect.append(a[i + 1]); del a[i:i + 2]
    take = lambda n: a.pop(a.index(n) + 1) if n in a else None; slow = float(take("--slow") or 0) or None; version = take("--version"); files = [x for x in a if not x.startswith("--")]
    if len(files) != 1 or any(x.startswith("--") and x not in ("--slow", "--version", "--json") for x in a): sys.exit(__doc__)      # a switch it does not know, --version=13 too, must not be passed over in silence
    F, N = judge(open(files[0], errors="replace", encoding="utf-8"), slow, version, expect)
    print(json.dumps(N) if "--json" in a else "\n".join(F + [f"{'FAIL' if F else 'PASS'}: {N['robot.steps_played']} of {N['robot.steps_begun']} steps played, {N['robot.helped']} times helped, end reached: {'yes' if N['robot.reached_end'] else 'no'}"])); sys.exit(bool(F))
