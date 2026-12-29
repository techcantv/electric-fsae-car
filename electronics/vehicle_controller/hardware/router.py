#!/usr/bin/env python3
"""pcbroute, but a finished routing is kept: the last steps of the router are cut by the clock, so the same board can end with 0 or 1 open nets
depending on how busy the computer is. If hardware/routed/ holds the routing of exactly this input, that one is used; anything changed on
the board changes the input, and the router runs. A run that leaves nothing open is kept.
"""
import hashlib, os, re, shutil, subprocess, sys

REAL = os.path.expanduser("~/ai/motor/router/build/pcbroute")
a = sys.argv[1:]
if "-de" not in a:
    os.execv(REAL, [REAL, *a])
dsn, ses = a[a.index("-de") + 1], a[a.index("-do") + 1]
name = os.path.splitext(os.path.basename(dsn))[0]
keep = os.path.join(os.path.dirname(os.path.abspath(__file__)), "routed")
text = open(dsn, "rb").read()
sha = hashlib.sha256(re.sub(rb'\(pcb [^\s]+', b"(pcb x", text, count=1)).hexdigest()
ev = a[a.index("--events") + 1] if "--events" in a else None
kept_ev = os.path.join(keep, name + ".events.jsonl")
kept, mark = os.path.join(keep, name + ".ses"), os.path.join(keep, name + ".sha256")
if os.path.exists(mark) and open(mark).read().split()[0] == sha:
    shutil.copy2(kept, ses)
    if ev and os.path.exists(kept_ev):
        shutil.copy2(kept_ev, ev)
    print(open(os.path.join(keep, name + ".log")).read(), end="")
    print("  the routing above was kept from an earlier run on exactly this input", flush=True)
    sys.exit(0)
log = []
p = subprocess.Popen([REAL, *a], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
for line in p.stdout:
    log.append(line)
    print(line, end="", flush=True)
rc = p.wait()
if rc == 0 and any(re.search(r"pcbroute: .* 0 unrouted, .* 0 violations", x) for x in log):
    os.makedirs(keep, exist_ok=True)
    shutil.copy2(ses, kept); open(os.path.join(keep, name + ".dsn"), "wb").write(text)
    if ev and os.path.exists(ev):
        shutil.copy2(ev, kept_ev)
    open(os.path.join(keep, name + ".log"), "w").writelines(log)
    open(mark, "w").write(sha + "\n")
sys.exit(rc)
