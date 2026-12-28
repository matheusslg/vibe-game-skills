#!/usr/bin/env python3
"""check.py : one check over all tools of this library. Exit code 1 if a tool fails.
Each tool: --help and -h print its first lines and end with 0, also where numpy is missing. No argument prints the same and ends with 1, because a script that passes an empty list must not turn green. --test passes."""
import glob, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()

def faults(f):
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    first = lambda text: text.startswith(os.path.basename(f) + " "); out = []
    for a in ("--help", "-h"):
        r = run("-S", f, a)                                      # -S: without installed packages
        if r.returncode or not first(r.stdout): out.append(f"{a} ends with {r.returncode}: {(r.stderr or r.stdout).strip()[-90:]!r}")
    r = run(f)
    if r.returncode != 1 or not first(r.stderr): out.append(f"no argument ends with {r.returncode}: {(r.stderr or r.stdout).strip()[-90:]!r}")
    r = run(f, "--test")
    if r.returncode or r.stdout.split()[-1:] != ["ok"]: out.append(f"--test ends with {r.returncode}: {(r.stderr or r.stdout).strip()[-90:]!r}")
    return out

if __name__ == "__main__":
    if sys.argv[1:]: sys.exit(__doc__)
    T = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "plugins/*/skills/*/scripts/*.py")))
    with ThreadPoolExecutor(4) as pool: R = list(pool.map(faults, T))
    bad = sum(map(bool, R)); [print(f"{os.path.basename(f):12}", "; ".join(F) or "ok") for f, F in zip(T, R)]
    print(f"{'FAIL' if bad or not T else 'PASS'}: {len(T) - bad} of {len(T)} tools"); sys.exit(bool(bad or not T))
