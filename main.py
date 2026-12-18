"""Houseplant complaint, custody rebuild.

Gate: one line, 1-160 UTF-8 chars.
Apologies prep won only 38, too thin.
New mechanism: roots filing for custody,
neglect escalated to a legal separation.
38 chars, bench 39, week dry named.
The roots are the part that suffered first.
Custody implies a better home exists nearby.
"""
import os

LINE = "Day 7 dry. My roots filed for custody."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
