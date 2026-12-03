#!/usr/bin/env python3
"""Diagnose the '22 of 234 devlog entries have no images' checker.

This script simulates what a naive checker would see: it finds every
"## Month D, YYYY:" header in JOURNAL.md and then looks for the next
image line. It prints which headers would be flagged as "missing image".

That makes it easy to see whether the checker is actually flagging the
doc-section examples, or whether something else is going on.
"""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JOURNAL = ROOT / "JOURNAL.md"
IMAGE_LINE_RE = re.compile(r"^!\\[[^\\]]*\\]\\([^)]+\\)")

# Lines that are clearly documentation, not journal entries.
# A checker that ignores these is usually the correct one.
DOC_SECTION_MARKERS = (
    "## How to journal",
    "## Journal Format Specification",
)

def parse_entries(text: str):
    lines = text.splitlines()
    entries = []
    current = None
    in_doc = False

    for i, raw in enumerate(lines, 1):
        line = raw.strip()

        if line in DOC_SECTION_MARKERS:
            in_doc = True
            if current:
                entries.append(current)
                current = None
            continue

        # Real headers only before doc sections
        m = re.match(r"^## ([A-Za-z]+ \d+, 2026):[\s\S]*$", raw)
        if m and not in_doc:
            if current:
                entries.append(current)
            current = {
                "header": raw,
                "line_no": i,
                "image": None,
                "time": None,
                "in_doc": False,
            }
            continue

        if current is not None and not in_doc:
            if current["image"] is None:
                if IMAGE_LINE_RE.match(raw):
                    current["image"] = raw
            if current["time"] is None and raw.startswith("**Total time:"):
                current["time"] = raw

    if current and not in_doc:
        entries.append(current)

    return entries

def main():
    text = JOURNAL.read_text(encoding="utf-8").replace("\r\n", "\n")
    entries = parse_entries(text)

    print(f"Total real entries parsed: {len(entries)}")
    print("=" * 70)

    missing = [e for e in entries if e["image"] is None]
    print(f"Entries WITHOUT an image line after header: {len(missing)}")
    print()
    for e in missing[:30]:
        print(f"  Line {e['line_no']}: {e['header']}")
    if len(missing) > 30:
        print(f"  ... and {len(missing) - 30} more")
    print("=" * 70)

    # Also show how many entries total are in the file (including doc sections)
    all_headers = re.findall(r"^## [A-Za-z]+ \d+, 2026:", text, re.M)
    print(f"Total '## Month D, YYYY:' headers in entire file (incl. docs): {len(all_headers)}")

    # Show which doc-section headers exist
    doc_headers = [h for h in all_headers if h in text[text.find("## How to journal"):]]
    print(f"Doc-section example headers: {len(doc_headers)}")
    for h in set(doc_headers):
        print(f"  {h}")

if __name__ == "__main__":
    main()
