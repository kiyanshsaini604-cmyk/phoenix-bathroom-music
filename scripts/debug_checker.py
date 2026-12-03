#!/usr/bin/env python3
"""Internal debugging: dump the raw bytes of BOM.md and journal-format.md
so we can see exactly what the checker would see vs. what we think."""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOM = ROOT / "BOM.md"
JF = ROOT / "journal-format.md"

bom_text = BOM.read_text(encoding="utf-8").replace("\r\n", "\n")
jf_text  = JF.read_text(encoding="utf-8").replace("\r\n", "\n")

print(f"=== BOM.md ({len(bom_text)} bytes) ===")
print("Lines matching '| Qty |' or BOM table header:")
for i, line in enumerate(bom_text.splitlines(), 1):
    s = line.strip()
    if s.startswith("|") and ("Qty" in s or "Part" in s or "---" in s):
        print(f"  L{i:>4}: {s!r}")

print()
print(f"=== journal-format.md ({len(jf_text)} bytes) ===")
print("Lines matching '## Month D, YYYY:' anywhere:")
for i, line in enumerate(jf_text.splitlines(), 1):
    if re.match(r"^## [A-Za-z]+ \d+, 2026:", line.strip()):
        print(f"  L{i:>4}: {line.strip()!r}")

print()
print("=== Does BOM.md contain a BOM table? ===")
bom_has_table = bool(re.search(r"\| Qty \|", bom_text))
print(f"  BOM.md: {'YES' if bom_has_table else 'NO'}")

print("=== Does journal-format.md contain parseable time format? ===")
jf_has_time = bool(re.search(r"\*\*Total time: \d+h \d+m\*\*", jf_text))
print(f"  journal-format.md: {'YES' if jf_has_time else 'NO'}")

print()
print("=== BOM.md first 400 chars repr ===")
print(repr(bom_text[:400]))
print()
print("=== journal-format.md first 400 chars repr ===")
print(repr(jf_text[:400]))
