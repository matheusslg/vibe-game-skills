#!/usr/bin/env python3
"""starts.py 20 --timeout 60 [--ok-text "ready"] [--json] -- command to start the game ... : how often does the game start? One good start proves nothing.
A start counts as good if the program ends with 0, or prints the ok text (then it is stopped). Without an ok text a time-out counts as bad: a frozen game also "does not crash".
The counter is tested on two fake games, one that crashes and one that freezes, before the real one runs."""
import json, os, shutil, signal, subprocess, sys, tempfile, time
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()

def stop(p):
    """The game AND everything it started: many games begin with a small launcher that is gone long before."""
    if os.name == "nt": subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)      # ponytail: finds no children of a launcher that has ended; a job object would
    else:
        for s in (signal.SIGTERM, signal.SIGKILL):
            try: os.killpg(p.pid, s)
            except (ProcessLookupError, PermissionError): break      # nobody left in the group
            time.sleep(.3); p.poll()
    p.wait()

def one(cmd, limit, text):
    with tempfile.TemporaryFile("w+", errors="replace") as f:
        p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, start_new_session=True); end = time.time() + limit
        try:
            while time.time() < end:
                c = p.poll()
                if text: f.seek(0); seen = text in f.read()
                if text and seen: return "ok"
                if c is not None: return "ok" if c == 0 and not text else f"ended with {c}"
                time.sleep(.2)
            return "time-out"
        finally: stop(p)      # also when the counter itself is stopped: the game has its own process group and does not hear Ctrl-C

if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    py = [sys.executable, "-c"]; assert one(py + ["import sys; sys.exit(3)"], 10, None) == "ended with 3" and one(py + ["import time; time.sleep(9)"], .5, None) == "time-out" and one(py + ["print('ready', flush=True); import time; time.sleep(9)"], 5, "ready") == "ok" and one(py + ["pass"], 10, "ready") == "ended with 0"
    if sys.argv[1:] == ["--test"]:
        if os.name != "nt": one(["sh", "-c", "sleep 47.11 & echo ready; wait"], 5, "ready"); time.sleep(.3); assert subprocess.run(["pgrep", "-f", "sleep 47.11"], capture_output=True).returncode, "a game started through a script was left running"
        assert subprocess.run([sys.executable, __file__, "1", "--timeot", "5", "--"] + py + ["pass"], capture_output=True).returncode, "an unknown switch was passed over in silence"
        print("ok"); sys.exit()
    i = sys.argv.index("--") if "--" in sys.argv else 0; a, cmd = sys.argv[1:i], sys.argv[i + 1:]
    if not i or not cmd or not a or not a[0].isdigit() or any(x.startswith("--") and x not in ("--timeout", "--ok-text", "--json") and a[k - 1] != "--ok-text" for k, x in enumerate(a)): sys.exit(__doc__)
    if a[-1] in ("--timeout", "--ok-text"): sys.exit(f"{a[-1]} needs a value")
    if not shutil.which(cmd[0]): sys.exit(f"{cmd[0]}: there is no such program, or it may not be started")
    opt = lambda n, d: a[a.index(n) + 1] if n in a else d; n = int(a[0]); n > 0 or sys.exit("0 starts prove nothing"); R = [one(cmd, float(opt("--timeout", 60)), opt("--ok-text", None)) for _ in range(n)]; bad = [f"start {k + 1}: {r}" for k, r in enumerate(R) if r != "ok"]
    print(json.dumps({"starts.count": n, "starts.failed": len(bad)}) if "--json" in a else "\n".join(bad + [f"{n - len(bad)} of {n} starts were good." + (f" With 0 failures in {n}, the true rate can still be up to {100 * (1 - .05 ** (1 / n)):.0f} %." if not bad else "")])); sys.exit(bool(bad))
