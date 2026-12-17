# Walkthrough v2

Real xfce4-terminal screen recording (JetBrains Mono 30, 78x20) on a 1920x1080 Xvfb display.
The run happens in a temporary copy of the repo, so the committed raw/ files and hashes.sha256 are untouched.

- real_run2.sh: shows the read-only eth_call lines of verify.py (nl -ba + pygmentize), then runs python3 verify.py and sha256sum -c hashes.sha256.
- pace.py: passes output through unchanged, holding the terminal briefly after key sections so each narrated beat stays readable.
- wrapstamp.py: wraps long lines at 78 columns, keeping ANSI colours.
- record2.py: records the terminal and logs pane contents with timestamps (caps.json).
- retime.py: speeds up only the two network-wait stretches (4x and 3x); all other footage is real time.
- compose.py: draws the Rayls-lime/purple highlight boxes and callout badges on the lines named by each spoken beat. Zoom is disabled because the terminal text spans the full frame width and any zoom would clip it.
- tts.py / mix2.py: plain-English voiceover (edge-tts, en-US-AndrewNeural), placed on the beat times, no sound effects.
