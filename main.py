"""One-Line Excuse-Off entry: writes the chosen excuse to /output/entry.txt."""

import os

ENTRY = "We rolled back successfully, then the rollback script helpfully restored the bug from backup."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
