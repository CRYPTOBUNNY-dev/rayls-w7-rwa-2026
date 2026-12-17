#!/bin/bash
# Real terminal session for the walkthrough: shows the read-only transfer check in verify.py, then runs it live.
cd /workspace/w7-video2/run
printf '\033[?25l'
PYG=/workspace/w7-video2/.venv/bin/pygmentize
printf '\033[1;38;2;236;251;62m$ nl -ba verify.py | sed -n "1,4p;57,61p"\033[0m\n'
sleep 0.5
nl -ba verify.py | sed -n '1,4p;57,61p' | sed 's/\t/  /' | $PYG -l python -f terminal | WRAP=78 python3 /workspace/w7-video2/wrapstamp.py
touch /tmp/w7v2_snip_shown
sleep 4.6
clear
printf '\033[1;38;2;236;251;62m$ python3 verify.py\033[0m\n'
sleep 1.0
touch /tmp/w7v2_verify_start
python3 -u verify.py | python3 -u /workspace/w7-video2/pace.py | WRAP=78 python3 -u /workspace/w7-video2/wrapstamp.py
sleep 1.0
printf '\n\033[1;38;2;236;251;62m$ sha256sum -c hashes.sha256\033[0m\n'
sleep 0.6
sha256sum -c hashes.sha256
touch /tmp/w7v2_done
sleep 40
