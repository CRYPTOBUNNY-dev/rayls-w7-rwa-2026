# Pass verify.py output through unchanged, but hold the live terminal briefly after key
# sections so each narrated beat stays on screen long enough to read. Content is not altered.
import sys, time, re
ANSI=re.compile(r"\x1b\[[0-9;]*m")
HOLDS=[  # (substring that ends a section, seconds to hold after that line)
 ("ethereum.finality_gap", 1.5),
 ("NF01.5.pause", 4.2),
 ("NF02.5.pause", 3.2),
 ("NF03.5.pause", 1.5),
 ("BUIDL-ETH.5.pause", 2.2),
 ("BUIDL-AVAX.5.pause", 2.2),
 ("TokenOne.reconcile", 3.0),
 ("BENJI.multisig", 3.0),
]
pending=None
for raw in sys.stdin:
    if pending: time.sleep(pending); pending=None
    sys.stdout.write(raw); sys.stdout.flush()
    plain=ANSI.sub("", raw)
    for key,sec in HOLDS:
        if key in plain: pending=sec
