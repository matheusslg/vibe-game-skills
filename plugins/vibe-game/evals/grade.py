#!/usr/bin/env python3
"""grade.py result.json ... : what the runs of `claude plugin eval ... --keep-temp --json result.json` achieved.
Shows the marks of the graders in graders/ and, for tasks with a script in grade/, what that script measures in the finished project. The scripts are never copied into the project, so the agent does not see them."""
import glob, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def outside(case, run):
    s = glob.glob(f"{HERE}/{case}/grade/grade.*"); d = run["tracePath"].rsplit("/out/", 1)[0]
    if not s: return None
    if not os.path.isdir(d): return "project folder is gone: run with --keep-temp"
    subprocess.run(["chmod", "u+rwx", d, d + "/sealed"]); p = subprocess.run([*([sys.executable, "-B"] if s[0].endswith(".py") else ["node"]), s[0], d + "/sealed/home/cwd"], capture_output=True, text=True)
    try: return json.loads(p.stdout)
    except ValueError: return "the script failed: " + (p.stderr or p.stdout).strip()[-200:]

for f in sys.argv[1:] or sys.exit(__doc__):
    D = json.load(open(f)); print(f"{f}: {D['costUsd']:.2f} dollars")
    for c in D["cases"]:
        for arm, runs in c["arms"].items():
            print(f"  {c['name']}, {arm + ' the library' if len(c['arms']) > 1 else 'as given'}:")
            G = {}
            for r in runs:
                for g in r.get("graders") or []: G.setdefault(g["name"], []).append(g.get("passed"))
            for name, v in G.items():
                print(f"      {name:26} {sum(x is True for x in v)} of {len(v)}")
            for r in runs:
                o = outside(c["name"], r)
                if o is not None: print("      measured from outside       " + (o if isinstance(o, str) else ("pass" if o.get("pass") else "FAIL" if "pass" in o else "") + "  " + json.dumps({k: v for k, v in o.items() if k not in ("pass", "numbers", "details")})[:200]))
