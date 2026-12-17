import sys, time, json
t0 = time.time(); marks = []
for line in sys.stdin:
    sys.stdout.write(line); sys.stdout.flush()
    marks.append([round(time.time() - t0, 2), line.rstrip()[:160]])
json.dump(marks, open("/tmp/w7_marks.json", "w"))
