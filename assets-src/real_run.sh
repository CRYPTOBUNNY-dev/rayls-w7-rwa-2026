#!/bin/bash
cd /workspace/rayls-w7-rwa-2026
printf '\033[1;38;2;236;251;62m$ python3 verify.py\033[0m\n'
sleep 1.2
python3 -u verify.py | python3 -u stamp.py
sleep 1.0
printf '\n\033[1;38;2;236;251;62m$ sha256sum -c hashes.sha256\033[0m\n'
sleep 0.6
sha256sum -c hashes.sha256
touch /tmp/w7_run_done
sleep 30
