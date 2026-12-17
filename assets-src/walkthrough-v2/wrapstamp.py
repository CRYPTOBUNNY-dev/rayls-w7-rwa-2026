#!/usr/bin/env python3
"""Display filter for the walkthrough recording: wraps long output lines at spaces so the
large-font terminal never breaks a word, keeps ANSI colours, and stamps each line's arrival
time to /tmp/w7_marks.json. Content is otherwise passed through unchanged."""
import sys, time, re, json, os
W = int(os.environ.get("WRAP", "78"))
ANSI = re.compile(r"\x1b\[[0-9;]*m")
def vlen(s): return len(ANSI.sub("", s))
def wrap(line):
    if vlen(line) <= W: return [line]
    # tokens: words with their leading spaces, carrying ANSI codes
    toks = re.findall(r"(?:\x1b\[[0-9;]*m|\s+|\S)+?(?=(?:\s|$))", line)
    toks = re.findall(r" *(?:\x1b\[[0-9;]*m)*\S*(?:\x1b\[[0-9;]*m)*", line)
    toks = [t for t in toks if t]
    out, cur = [], ""
    for t in toks:
        if cur and vlen(cur) + vlen(t) > W:
            out.append(cur.rstrip()); cur = "    " + t.lstrip()
        else:
            cur += t
    if cur.strip(): out.append(cur.rstrip())
    return out
t0 = time.time(); marks = []
for raw in sys.stdin:
    line = raw.rstrip("\n")
    for piece in wrap(line):
        sys.stdout.write(piece + "\n"); sys.stdout.flush()
    marks.append([round(time.time() - t0, 2), line[:200]])
json.dump(marks, open("/tmp/w7_marks.json", "w"))
