#!/usr/bin/env python3
"""shell.py script.sh [more.sh ...] [--json] : finds four places where a shell script (sh, bash, zsh) hides a failed step or a changed text. Exit code 1 if it finds one.
  pipe    "set -e" without "pipefail": in  build | tail -3  only tail counts, a failed build goes on
  branch  question && step || other: "other" also runs when the step failed, so the failure looks like a "no". Use if, then, else. Fine: "other" stops the script, or the step is only echo or a plain assignment
  wait    a loop with sleep looks for words in a log, and the pattern has no ^ (and no -x): a sentence somebody writes about the words ends the waiting
  zsh     $name:a or $name[v] in a text: zsh takes the letter as an order (:a makes a full path, :t cuts the folder off) and [v] as a place in the text; mostly nothing is reported, and the text is wrong. "${name}:a" and "${name}[v]", in double quotes, are right in every shell. Fine: $0:A:h, $f:t, a real list, a first line that names another shell
A line that is right as it is gets a comment at its end:  # ok: why . These lines are counted.
Not seen: code inside quotes or a here-document (what ssh runs elsewhere), a function that asks a question, a pattern with ^ in only one of its halves, $name[v] when the script itself never gives name a value. shellcheck finds many other things, but does not read zsh."""
import json, os, re, sys
if __name__ == "__main__" and sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__); sys.exit()

FINE = re.compile(r"(echo|printf|print|:|true|test|\[\[?|\(\(|exit|return|break|continue|local|export|shift|set)(\s|$)|grep\s+-\w*q|command\s+-v|[A-Za-z_]\w*\+?=(?![^\s]*(\$\(|`))\S*\s*$")
ASKS = re.compile(r"(test|\[\[?|\(\(|command\s+-v|type|which|cmp|diff|pgrep)(\s|$|_)|grep\s+(-\w+\s+)*-\w*q")
STOP = r"\b(exit|return|break|continue)\b"
WORD = re.compile(r"&&|\|\||;;|[;\n(){}]|&(?![>&])|(?<![\w$./-])(?:if|then|elif|else|fi|while|until|do|done)(?![\w=./-])")

def mask(s, keep=False):
    """The same text, letter for letter in its place, with quoted text, comments and here-documents blanked. Code in $( ) stays, also inside double quotes. keep: what stands in double quotes stays too, since $names are filled in there."""
    out, st, i, here = list(s), ["code"], 0, []
    def blank(a, b):
        for k in range(a, min(b, len(s))): out[k] = "\n" if s[k] == "\n" else "_"
    while i < len(s):
        c, top = s[i], st[-1]
        if c == "\\": blank(i, i + 2); out[i:i + 2] = "  " if s[i + 1:i + 2] == "\n" else out[i:i + 2]; i += 2; continue
        if s.startswith("$(", i): st.append("("); i += 2; continue
        if s.startswith("${", i): st.append("${"); blank(i, i + 2); i += 2; continue
        if top == '"':
            if c == '"': st.pop()
            elif not keep: blank(i, i + 1)
        elif top == "${":
            if c == "}": st.pop()
            blank(i, i + 1)
        elif c == "'": e = s.find("'", i + 1); e = len(s) if e < 0 else e; blank(i + 1, e); i = e
        elif c == '"': st.append('"')
        elif c == "#" and (i == 0 or s[i - 1] in " \t\n;("): e = s.find("\n", i); e = len(s) if e < 0 else e; out[i:e] = " " * (e - i); i = e; continue
        elif c == "(": st.append("(")
        elif c == ")" and top == "(": st.pop()
        elif s.startswith("<<", i) and s[i:i + 3] != "<<<" and s[i - 1:i] != "<" and (m := re.match(r"<<-?\s*(['\"\\]?)([A-Za-z_]\w*)\1", s[i:])): here.append(m[2]); blank(i, i + m.end()); i += m.end(); continue
        elif c == "\n" and here:
            for h in here: m = re.compile(rf"^[ \t]*{h}[ \t]*$", re.M).search(s, i + 1); e = m.end() if m else len(s); blank(i + 1, e); i = e
            here = []; continue
        i += 1
    t = "".join(out)
    for p in (r"(\[\[\s)(.*?)(\s\]\])", r"(\(\()(.*?)(\)\))", r"()(\([^\s()]*\|[^\s()]*\))()", r"((?<=\sin)|(?<=;;)|(?<=\n))([ \t\n]*\(?[^\s()|;&]+(?:[ \t]*\|[ \t]*[^\s()|;&]+)+\))()"):      # conditions, name patterns of zsh, a|b) in case: no pipes
        t = re.sub(p, lambda m: m[1] + re.sub(r"[|&;()<>]", "_", m[2]) + m[3], t, flags=re.S)
    return t

def chains(t):
    """Every row of commands joined by && and ||, as [(sign before it, start, end), ...]; conditions of if and while are left out."""
    done, stack, cur, a, sign, cond = [], [], [], 0, "", False
    def close(e):
        if t[a:e].strip(): cur.append((sign, a, e))
        if len(cur) > 1 and not cond: done.append(cur)
    for m in WORD.finditer(t):
        w = m[0]
        if w in "({": stack.append((cur, a, sign, cond)); cur, a, sign, cond = [], m.end(), "", False
        elif w in ")}":
            close(m.start()); cur, a, sign, cond = stack.pop() if stack else ([], m.end(), "", False)
        elif w in ("&&", "||"): cur.append((sign, a, m.start())); a, sign = m.end(), w
        elif w == "\n" and sign and not t[a:m.start()].strip(): continue      # the row goes on in the next line
        elif w in ("if", "while", "until", "elif"): close(m.start()); cur, a, sign, cond = [], m.end(), "", True
        else: close(m.start()); cur, a, sign, cond = [], m.end(), "", cond and w in ";\n"
    close(len(t)); return done

def counts(t, p):
    """Would "set -e" stop for this pipe at all? Not inside $( ) in the text of a command (only x=$( ) reports a failure), and not before || true."""
    open_ = []
    for m in re.finditer(r"\$?\(|\)", t[:p]): open_.append(m) if m[0] != ")" else open_ and open_.pop()
    subs = [m for m in open_ if m[0] == "$("]
    return not (subs and not re.search(r"(^|[;\n({&|]|\bdo|\bthen|\belse)\s*\w+\+?=\"?$", t[:subs[0].start()])) and not re.match(r"[^;\n]*?\|\|\s*(true|:)(\s|;|$)", t[p + 1:])

def last(x):
    """The last command of a group { a; b; } decides what the group reports."""
    x = x.strip()
    while x[:1] in "{(" and x[:2] != "((" and x[-1:] in ")}": x = re.split(r"[;\n]", x[1:-1].strip().rstrip(";"))[-1].strip()
    return re.sub(r"^(!\s+)+", "", x)

def check(s):
    t = mask(s); line = lambda i: s.count("\n", 0, i) + 1; L = s.split("\n"); F, unread = [], 0
    stops = STOP + "".join(rf"|(?<![\w./-]){re.escape(m[1])}(?![\w./-])" for m in re.finditer(r"(?:^|[;\n])[ \t]*(?:function\s+)?([\w-]+)\s*(?:\(\))?\s*\{([^{}]*)\}", t) if re.search(r"\bexit\b", m[2]))
    opts = " ".join(m[0] for m in re.finditer(r"\b(set|setopt)\s[^;\n&|]*", t)).lower().replace("_", "")
    if (re.search(r"\bset\s+(-o\s+\w+\s+)*-[a-z]*e|errexit", opts) or re.match(r"#!.*sh\s+-\w*e", s)) and "pipefail" not in opts:
        P = [m.start() for m in re.finditer(r"(?<![|>])\|(?!\|)", t) if not re.search(r"(?:^|[;\n({|&`]|\bdo|\bthen|\belse)\s*(echo|printf|print)\s[^|;\n]*$", t[:m.start()])]
        P = [p for p in P if counts(t, p) and "# ok:" not in L[line(p) - 1]]
        if P: F.append((line(P[0]), "pipe", f"set -e does not see a failure on the left of | ({len(P)} in this file): add set -o pipefail"))
    for c in chains(t):
        for k, (sign, a, e) in enumerate(c):
            if sign != "||" or re.search(stops, t[a:e]): continue
            b = [c[j] for j in range(1, k) if c[j][0] == "&&" and not any(c[i][0] == "||" for i in range(j, k))]
            real = [x for x in b if not FINE.match(last(t[x[1]:x[2]])) and not re.search(STOP, last(t[x[1]:x[2]]))]
            if real and any(ASKS.match(last(t[x[1]:x[2]])) for x in c[:c.index(real[0])]):      # a row of steps with one message at its end is honest: the end means "one of them failed"
                _, x, y = real[0]; x += len(t[x:y]) - len(t[x:y].lstrip()); short = lambda q, n: " ".join(q.split())[:n]
                F.append((line(x), "branch", f"if \"{short(s[x:y], 50)}\" fails, \"{short(s[a:e], 40)}\" runs as if the answer had been no: use if, then, else"))
    for m in re.finditer(r"(?<![\w-])(while|until)(?![\w-])", t):
        d, e = 0, len(t)
        for w in re.finditer(r"(?<![\w$./-])(do|done)(?![\w=./-])", t[m.start():]):
            d += 1 if w[0] == "do" else -1
            if d == 0: e = m.start() + w.start(); break
        if not re.search(r"\bsleep\b", t[m.start():e]): continue
        for g in re.finditer(r"(?<![\w-])[ef]?grep\s", t[m.start():e]):
            a = m.start() + g.end(); q = re.match(r"((?:-[\w-]+(?:=\S+)?\s+)*)('[^']*'|\"[^\"]*\"|[^\s;|&)]+)\s*([^|;&\n)]*)", s[a:]); left = re.split(r"[;\n]|&&|\|\||\bdo\b|\bwhile\b|\buntil\b", t[m.start():a])[-1]
            if not q or re.search(r"-\w*[vx]", q[1]) or not (q[3].strip() or re.search(r"\b(tail|cat|head)\b", left)): continue      # -v throws lines away; without a file it reads a program, not a log
            p = q[2].strip("'\""); v = re.match(r"\$\{?(\w+)\}?", p); w = v and re.search(rf"(?:^|[;\s]){v[1]}=('[^']*'|\"[^\"]*\"|\S+)", s); p = w[1].strip("'\"") if w else p
            if v and not w: unread += 1; continue
            if "^" not in re.sub(r"\[\^", "", p) and not any(f[0] == line(a) and f[1] == "wait" for f in F): F.append((line(a), "wait", f"waits for \"{p[:40]}\" anywhere in a line: match the whole form of the line from ^ on, or wait for a file"))
    if not re.match(r"#!(?!.*zsh)", s):
        text = mask(s, True); has = lambda n, p: re.search(rf"(?<![\w$]){n}{p}", t)      # looked for in text, but given a value only in code
        for m in re.finditer(r"\$(\w+):([acehlqrstuAPQ])", text):
            n, c = m[1], m[2]; after = text[m.end():m.end() + 1]
            if re.match(r"[a-zA-Z0-9]", after) or (c == "a" and n != "0") or (after == "]" and re.search(r"(^|[^\w}\])])\[$", text[:m.start()])): F.append((line(m.start()), "zsh", f"zsh takes :{c} after ${n} as an order and changes the text: ${{{n}}}:{c} for the text, ${{{n}:{c}}} for the order"))
        for m in re.finditer(r"\$([A-Za-z_]\w*)\[(\d+:|[A-Za-z_]\w*)", text):
            n, i = m[1], m[2]; one = has(n, r"=(?!\()") or re.search(rf"\bfor\s+{n}\b", t); many = has(n, r"\+?=\(") or re.search(rf"\b(typeset|declare|local|set|read)\s+-\w*[aA]\w*\s[^;\n]*\b{n}\b", t)
            if one and not many and not has(i, r"\s*(\+\+|[-+]?=)"): F.append((line(m.start()), "zsh", f"zsh takes [{i}...] after ${n} as a place in the text and leaves the name out: write ${{{n}}}[{i}...] in double quotes"))
    ok = [f for f in F if "# ok:" in L[f[0] - 1]]
    return sorted(set(F) - set(ok)), len(ok), unread

def test():
    kinds = lambda s: [f[1] for f in check(s)[0]]
    red = {"set -e\nmake | tail -1": "pipe", "#!/bin/sh -e\nmake 2>&1 | tail": "pipe", "setopt ERR_EXIT\nx=\"$(make | tail -1)\"": "pipe", "set -o errexit\nmake |\n tail": "pipe", "set -e\nmake | tail || exit 1": "pipe",
        "[ -d a ] && cp a b || echo none": "branch", "[[ -d a ]] && step x ||\n  echo none": "branch", "x=$([ -f f ] && sum f || echo new)": "branch", "[ -f f ] && x=$(sum f) || x=none": "branch", "test -d a && { cd a; make; } || echo none": "branch", "[ -d a ] && make || true": "branch", "f() { [ -d a ] && make || echo none; }": "branch",
        "x=\"[$k:a]volume=1[a]\"": "zsh", "play -map $k:a": "zsh", "#!/bin/zsh\nplay \"$k:a\"": "zsh", "scp a $pc:tmp/": "zsh", "echo \"$who:round 2\"": "zsh", "x=\"[$k:r]\"": "zsh", "for f in *.png; do cp $f \"$f[small].png\"; done": "zsh", "n=1\nx=\"$n[v]scale=2\"": "zsh", "n=1\nx=\"$n[0:v]\"": "zsh", "n=1\nx=\"$n[v] concat=v=1:a=1\"": "zsh",
        "until grep -q 'round is through' log.md; do sleep 5; done": "wait", "while true; do tail -5 log.md | grep -E 'is (done|through)' && break; sleep 5; done": "wait", "T='is through'\nuntil grep -q \"$T\" log; do sleep 5; done": "wait", "until grep -q '[^a]done' log; do sleep 1; done": "wait", "while (( n < 9 )); do tail -n +$((n + 1)) log | grep -v no | grep -i 'is through' && exit 0; sleep 9; done": "wait"}
    for s, k in red.items(): assert kinds(s) == [k], (s, k, kinds(s))
    for s in ("set -eo pipefail\nmake | tail", "set -e\nset -o pipefail\nmake | tail", "make | tail", "set -e\necho a | tr a b", "set -e\na || b", "set -e\nssh pc 'make | tail'  # a | b", "set -e\ncase $1 in a|b) x;; c | d) y;; esac", "set -e\n[[ $1 == (a|b) ]] || exit 1", "set -e\ncat <<'X' > f\na | b\nX\nmake", "set -e\nx=${y#*|}", "set -e\na || bad \"$(tail -1 log | cut -c1-9)\"", "set -e\nx=$(a | b) || true",
        "[ -d a ] && cp a b || exit 1", "make && test_it || { echo FAILED; exit 1; }", "bad() { echo \"$1\"; exit 1; }\n[ -d a ] && make || bad 'no a'", "[ -d a ] && echo yes || echo no", "[ -d a ] && n=1 || n=2", "[ -d a ] && { make || exit 1; } || echo none", "make && echo ok || echo FAILED", "cd a &&\n make || echo 'could not make a'", "if [ -d a ] && make || [ -d b ]; then x; fi", "a && b\nc || d", "echo 'a && b || c'", "(( a && b || c ))",
        "x=\"[${k}:a]\"", "#!/bin/bash\nx=\"[$k:a]\"", "#!/usr/bin/env sh\nx=$k:a", "x='[$k:a]'", "x=\"\\$env:temp\"", "cat <<'X'\n$env:temp\nX", "cd $0:a:h", "cd $0:A:h/..; x=$f:t:r; y=\"$f:r.png\"; z=\"$f:r_small.png\"", "x=$B[$f:t]", "[[ $f:e == wav ]]", "echo $h:$m http://$pc:80/ $pc:dir/", "x=${k:a}", "typeset -A F; F=(a 1); x=$F[a]", "F=(a b); x=$F[1]", "s=abc; for (( i = 1; i < 3; i++ )); do echo $s[i] $s[1] $s[1,2]; done", "x=$commands[git]", "n=1; x=\"${n}[v]\"",
        "until grep -qE '^== end' log; do sleep 5; done", "until grep -qx 'end' log; do sleep 5; done", "until [ -e done.txt ]; do sleep 5; done", "while read -r l; do echo $l | grep x f; done", "T='^end'\nuntil grep -q \"$T\" log; do sleep 5; done", "while pgrep -f game; do sleep 5; done", "until curl -s host | grep -q ok; do sleep 5; done"):
        assert kinds(s) == [], (s, check(s))
    assert check("[ -d a ] && make || echo none  # ok: tried by hand") == ([], 1, 0) and check("until grep -q \"$1\" log; do sleep 5; done") == ([], 0, 1) and check("a\n\nset -e\nb\nc | d")[0][0][0] == 5
    import subprocess, tempfile; run = lambda *a: subprocess.run([sys.executable, __file__, *a], capture_output=True, text=True); f = os.path.join(tempfile.mkdtemp(), "a.sh"); open(f, "w").write("set -e\nmake | tail\n")
    assert run(f).returncode == 1 and run(f, "--jsn").returncode and run().returncode and run(f + "x").returncode, "a red script, an unknown switch, no file or a missing file passed"
    print("ok")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if a == ["--test"]: test(); sys.exit()
    files = [x for x in a if x != "--json"]
    if not files or any(x.startswith("--") for x in files): sys.exit(__doc__)
    N = {"shell.files": 0, "shell.pipe": 0, "shell.branch": 0, "shell.wait": 0, "shell.zsh": 0, "shell.marked_ok": 0, "shell.not_readable": 0}; out = []
    for f in files:
        if not os.path.isfile(f): sys.exit(f"{f}: there is no such file")
        F, ok, unread = check(open(f, encoding="utf-8", errors="replace").read()); N["shell.files"] += 1; N["shell.marked_ok"] += ok; N["shell.not_readable"] += unread
        for l, k, why in F: N["shell." + k] += 1; out.append(f"{f}:{l}: {k}: {why}")
    bad = N["shell.pipe"] + N["shell.branch"] + N["shell.wait"] + N["shell.zsh"]
    print(json.dumps(N) if "--json" in a else "\n".join(out + [f"{'FAIL' if bad else 'PASS'}: {bad} places in {N['shell.files']} scripts, {N['shell.marked_ok']} marked as ok, {N['shell.not_readable']} waiting patterns could not be read (NOT CHECKED)"])); sys.exit(bool(bad))
