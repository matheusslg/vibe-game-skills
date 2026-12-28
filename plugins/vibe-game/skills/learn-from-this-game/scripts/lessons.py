#!/usr/bin/env python3
"""lessons.py : the lesson book. One file for all your games: ~/.game-lessons/lessons.jsonl (another place: GAME_LESSONS=/path/file.jsonl; the list of private words stays at home).
  find WORDS...                                    what do we already know about this? Do this BEFORE a new kind of work
  add --rule R --why W --check C --scope S,S --from measured|seen|source [--auto "command that finds it"] [--game G]
  again ID "what happened" [--game G]              the mistake came back
  auto ID "command that finds it"                  a check now catches it
  tested ID "with it 3 of 3, without it 1 of 3"    an agent did better with the lesson than without; every other lesson is "untested"
  retire ID "why it is no longer true"
  report                                           how well does the learning work, in numbers
  export FILE.md [ID ...]                          lessons for a public library; refuses private things (words to refuse: ~/.game-lessons/private.txt, one a line)
A lesson has a number in WHY or CHECK, or says --from seen."""
import json, os, re, sys, time
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()
BOOK = os.path.abspath(os.path.expanduser(os.environ.get("GAME_LESSONS", "~/.game-lessons/lessons.jsonl"))); KEEP = os.path.expanduser("~/.game-lessons/private.txt")      # never beside a book inside a project: it would be committed
PRIVATE = [(r"[\w.+-]+@[\w-]+\.\w+", "e-mail address"), (r"(/Users/|/home/|/Volumes/|~/|\b[A-Za-z]:[\\/])\S+", "path on a computer"), (r"(?i)\b(password|passwd|secret|token)\s*=\s*\S+", "password"), (r"\b\d{1,3}(\.\d{1,3}){3}\b", "network address"), (r"\b[\w-]+\.(local|internal|ts\.net)\b", "computer name"), (r"\b(gh[pousr]_|github_pat_|sk-|AKIA|AIza|xox[a-z]-)[\w-]{8,}|-----BEGIN [A-Z ]*PRIVATE KEY-----", "key")]
words = lambda s, n=4: {w[:6] for w in re.findall(r"[a-z0-9]{%d,}" % n, s.lower())} - {*"a an the is are was be been do does did of to in on at by as or and no not if so it its we you he she they i me my our your for from can has had have but out off up all any how why who what one two per than then".split(), "with", "that", "this", "from", "when", "never", "always", "before", "after", "every", "must", "than", "have", "into"}

def load(): return [json.loads(l) for l in open(BOOK, encoding="utf-8")] if os.path.exists(BOOK) else []
def save(B):
    os.makedirs(os.path.dirname(BOOK), exist_ok=True); t = BOOK + ".new"
    with open(t, "w", encoding="utf-8") as f: f.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in B)
    os.replace(t, BOOK)
def near(B, text, scope=()):
    w = words(text, 2) | words(" ".join(scope), 2); s = [(len(w & words(" ".join([x["rule"], x["why"], x["check"], *x["scope"]]), 2)) / max(len(w), 1), x) for x in B if not x.get("retired")]
    return sorted((p for p in s if p[0] > 0), key=lambda p: (-p[0], -len(p[1]["again"])))
def show(x): return f"{x['id']}  {x['rule']}\n      why: {x['why']}\n      check: {x['check']}{'  | found by: ' + x['auto'] if x.get('auto') else ''}\n      {', '.join(x['scope'])} | {x['from']} | {'tested: ' + x['tested'] if x.get('tested') else 'untested'}" + (f" | CAME BACK {len(x['again'])} times" if x["again"] else "")

def add(B, o):
    for k in ("rule", "why", "check", "scope", "from"):
        if not o.get(k): raise SystemExit(f"--{k} is missing")
    if o["from"] not in ("measured", "seen", "source"): raise SystemExit("--from is measured, seen or source")
    if o["from"] != "seen" and not re.search(r"\d", o["why"] + o["check"]): raise SystemExit("no number in why or check. Measure it, or say --from seen")
    w = words(o["rule"]); same = lambda x: len(w & words(x["rule"])); twin = sorted((x for x in B if w and not x.get("retired") and same(x) >= max(.6 * len(w), min(3, len(w)))), key=lambda x: -same(x))      # rules only: why and check share too many words with everything
    if twin and not o.get("force"): raise SystemExit("this looks known already. If the mistake came back use: again " + twin[0]["id"] + "  (new lesson after all: --force 1)\n" + show(twin[0]))
    x = {"id": "L%03d" % (max((int(y["id"][1:]) for y in B), default=0) + 1), "rule": o["rule"], "why": o["why"], "check": o["check"], "scope": [s.strip() for s in o["scope"].split(",")], "from": o["from"], "auto": o.get("auto", ""), "game": o.get("game", ""), "date": time.strftime("%Y-%m-%d"), "again": []}
    B.append(x); return x

def tested(x, how):
    n = [int(a) / max(int(b), 1) for a, b in re.findall(r"(\d+) of (\d+)", how)]
    if len(n) != 2: raise SystemExit('say it like this: "with it 3 of 3, without it 1 of 3"')
    if n[0] <= n[1]: raise SystemExit("not better with the lesson than without: it stays untested. Write it anew or retire it")
    x["tested"] = how

def report(B):
    live = [x for x in B if not x.get("retired")]; back = [x for x in live if x["again"]]; n = sum(len(x["again"]) for x in live); late = [(x, a) for x in live for a in x["again"] if a.get("auto")]
    out = [f"{len(live)} lessons in use, {len(B) - len(live)} retired, {sum(bool(x['auto']) for x in live)} of them are found by a command, {sum(bool(x.get('tested')) for x in live)} are tested on an agent", f"known mistakes that came back: {n} (repeat rate {100 * n / max(len(live) + n, 1):.0f} % of all entries; it should fall from game to game)"]
    if late: out.append(f"{len(late)} came back although a check existed: the check is not run, or it is wrong")
    out += [f"  {x['id']} came back {len(x['again'])} times{'' if x['auto'] else ', still only a sentence -> make it a check'}: {x['rule'][:90]}" for x in sorted(back, key=lambda x: -len(x["again"]))[:10]]
    return out

def private(text):
    own = [w.strip() for w in open(KEEP, encoding="utf-8") if w.strip()] if os.path.exists(KEEP) else []
    return [f"{what}: {m[0]}" for r, what in PRIVATE for m in re.finditer(r, text)] + [f"private word: {w}" for w in own if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", text, re.I)]

def export(B, path, ids):
    L = [x for x in B if not x.get("retired") and (not ids or x["id"] in ids)]; text = "\n".join(f"- **{x['rule']}** {x['why']} *Check:* {x['check']} *({', '.join(x['scope'])}; {x['from']}, {'tested' if x.get('tested') else 'untested'}{', came back ' + str(len(x['again'])) + ' times' if x['again'] else ''})*" for x in L) + "\n"
    p = private(text)
    if not os.path.exists(KEEP): p.append(f"{KEEP} does not exist: write the names of your games, people, firms and computers in it first, one a line")
    if p: raise SystemExit("NOT WRITTEN, private things inside:\n  " + "\n  ".join(p))
    open(path, "w", encoding="utf-8").write(text); return f"{len(L)} lessons in {path}. Read them once more yourself: a list of words does not know everything."

def main(a):
    B = load(); o, rest = {}, []; i = 1
    while i < len(a):
        if a[i].startswith("--"): i + 1 < len(a) or sys.exit(f"{a[i]} needs a value"); o[a[i][2:]] = a[i + 1]; i += 2
        else: rest.append(a[i]); i += 1
    if bad := set(o) - {"add": {"rule", "why", "check", "scope", "from", "auto", "game", "force"}, "again": {"game"}}.get(a[0], set()): sys.exit(f"{a[0]} does not know --" + ", --".join(sorted(bad)))
    c = a[0]; one = lambda: next((x for x in B if rest and x["id"] == rest[0]), None) or sys.exit("no such lesson")
    if c == "find": r = near(B, " ".join(rest)); print("\n".join(show(x) for _, x in r[:8]) or "nothing known about this yet")
    elif c == "add": x = add(B, o); save(B); print("added " + show(x))
    elif c == "again":
        x = one(); " ".join(rest[1:]).strip() or sys.exit('say what happened: again L001 "what came back"'); x["again"].append({"date": time.strftime("%Y-%m-%d"), "what": " ".join(rest[1:]), "game": o.get("game", ""), "auto": bool(x["auto"])}); save(B); print(show(x) + ("\n-> a sentence was not enough. Make it a check that fails by itself, then: auto " + x["id"] + ' "command"' if not x["auto"] else "\n-> a check exists and it still came back: run it in every round, or correct it"))
    elif c == "auto": x = one(); x["auto"] = " ".join(rest[1:]); save(B); print(show(x))
    elif c == "tested": x = one(); tested(x, " ".join(rest[1:])); save(B); print(show(x))
    elif c == "retire": x = one(); x["retired"] = " ".join(rest[1:]) or "no reason given"; save(B); print("retired " + x["id"])
    elif c == "report": print("\n".join(report(B)))
    elif c == "export" and rest: print(export(B, rest[0], rest[1:]))
    else: sys.exit(__doc__)

def test():
    global BOOK, KEEP
    import tempfile; d = tempfile.mkdtemp(); BOOK, KEEP = d + "/l.jsonl", d + "/private.txt"; main(["add", "--rule", "Count twenty starts of the game, not one", "--why", "it crashed in 4 of 10 starts", "--check", "20 starts, 0 crashes", "--scope", "any game", "--from", "measured"])
    for bad in (["add", "--rule", "Make things nicer", "--why", "ugly", "--check", "look", "--scope", "any", "--from", "measured"], ["add", "--rule", "Count twenty starts of a game", "--why", "3", "--check", "3", "--scope", "any", "--from", "measured"], ["export", d + "/x.md"], ["again", "L001", "--what", "lost text"], ["again", "L001", "short", "--what", "lost text"], ["find", "door", "--game"]):
        try: main(bad); raise AssertionError(bad)
        except SystemExit: pass
    main(["again", "L001", "crashed again"]); open(KEEP, "w").write("Secret Game\n"); main(["export", d + "/x.md"]); assert "4 of 10" in open(d + "/x.md").read() and private("in secret game, /Users/bob/x, a@b.co") and len(near(load(), "game crashes at the start")) == 1 and "came back: 1" in "\n".join(report(load()))
    new = lambda rule, why="1", check="1": main(["add", "--rule", rule, "--why", why, "--check", check, "--scope", "any game", "--from", "measured"])
    new("Measure loudness in a recording of the game, never in the files", "voices were 1 dB louder, mono sounds 6 dB lower", "record each important moment you see"); new("Measure what each tool really does, as a number, and call the highest amount ever seen 100 %", "28 s changed 1 %", "log before and after, read by a script")
    new("Fit the sound to the moment you see"); new("Read the odd number in a tool's log")                    # both were refused as "known already", wrongly
    for known in ("Measure what each tool really does, and call the highest amount 100 %", "Fit the sound to the moment you see"):      # real repeats, the second with two usable words only
        try: new(known); raise AssertionError(known)
        except SystemExit as e: assert "known already" in str(e), e
    n = len(load()); main(["add", "--rule", known, "--why", "1", "--check", "1", "--scope", "any game", "--from", "measured", "--force", "1"]); assert len(load()) == n + 1      # refused just above without --force
    for bad in ("it helped", "with it 1 of 3, without it 1 of 3"):
        try: main(["tested", "L001", bad]); raise AssertionError(bad)
        except SystemExit: assert not load()[0].get("tested")
    main(["tested", "L001", "with it 3 of 3, without it 1 of 3"]); assert "1 are tested" in report(load())[0]
    for key in ("sk-ant-api03-abcdefgh1234", "sk-proj-abcdefgh1234", "github_pat_11ABCDEFG0abcdefgh", "AIza" + "x" * 35, "-----BEGIN RSA PRIVATE KEY-----", "D:\\Games\\mine", "D:/Games/mine", "/Volumes/disk/x", "~/games/x", "password=abc"): assert private("see " + key), key
    assert not private("see https://example.com/a: 3 of 4, ratio 16:9 or 3:/4"), "a link was taken for a path"
    new("A car needs a gun rack for the AI", "2 of 3"); assert near(load(), "car") and near(load(), "gun ai") and not near(load(), "is it the")
    os.chdir(d); BOOK = os.path.abspath("bare.jsonl"); save([]); print("ok")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")      # an arrow in a text must not stop the tool on a computer with an older character set
    if sys.argv[1:] == ["--test"]: test()
    elif len(sys.argv) > 1: main(sys.argv[1:])
    else: sys.exit(__doc__)
