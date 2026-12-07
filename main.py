#!/usr/bin/env python3
"""The Thermostat Voted — the one-line late-for-work excuse."""

import os

LINE = "Sorry I'm late — my smart thermostat told my smart lock it was too cold to go outside, and the two of them voted without me."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
