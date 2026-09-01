#!/usr/bin/env python3
"""Lightweight integrity check for Sheetbase agent design guidance."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

required_files = [
    ROOT / "design.md",
    ROOT / "AGENTS.md",
    ROOT / "skills/product-design/SKILL.md",
]

required_design_sections = [
    "# 1. Operating contract",
    "# 2. The Sheetbase north star",
    "# 8. Sheets",
    "# 9. Notebook",
    "# 25. Named generated-design failures",
    "# 28. Agent workflow",
    "# 30. Hard constraints",
    "# 31. Review rubric",
]

for path in required_files:
    if not path.exists():
        print(f"ERROR: missing {path.relative_to(ROOT)}")
        sys.exit(1)

design = (ROOT / "design.md").read_text(encoding="utf-8")
skill = (ROOT / "skills/product-design/SKILL.md").read_text(encoding="utf-8")

errors = []

for section in required_design_sections:
    if section not in design:
        errors.append(f"design.md missing required section: {section}")

for term in ("Shape", "Implement", "Review", "Copy", "Harden"):
    if term not in skill:
        errors.append(f"SKILL.md missing mode: {term}")

for anti_pattern in ("SaaS Card Quilt", "Fake Spreadsheet", "Document Tiles"):
    if anti_pattern not in design:
        errors.append(f"design.md missing anti-pattern: {anti_pattern}")

if len(design.splitlines()) < 500:
    errors.append("design.md unexpectedly short; possible accidental truncation")

if errors:
    for error in errors:
        print(f"ERROR: {error}")
    sys.exit(1)

print("Sheetbase design guidance: OK")
