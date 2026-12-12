#!/usr/bin/env python3
"""Validate every skill and the marketplace file before publishing.

Checks: YAML frontmatter parses, name == folder, description length,
every skill listed in marketplace.json and README.md, JSON validity.
Run from the repo root: python tools/validate_skills.py
"""
import json
import re
import sys
from pathlib import Path

import yaml

root = Path(__file__).resolve().parent.parent
errors = []
skills = sorted(p.name for p in (root / "skills").iterdir() if p.is_dir())

for name in skills:
    md = root / "skills" / name / "SKILL.md"
    if not md.exists():
        errors.append(f"{name}: missing SKILL.md")
        continue
    text = md.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{name}: no frontmatter")
        continue
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        errors.append(f"{name}: YAML error: {e}")
        continue
    if fm.get("name") != name:
        errors.append(f"{name}: frontmatter name {fm.get('name')!r} != folder")
    desc = fm.get("description") or ""
    if not 50 <= len(desc) <= 1024:
        errors.append(f"{name}: description length {len(desc)} (want 50-1024)")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append(f"{name}: folder name not lowercase-hyphenated")

mp = json.loads((root / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
listed = {p["name"] for p in mp["plugins"]}
readme = (root / "README.md").read_text(encoding="utf-8")
for name in skills:
    if name not in listed:
        errors.append(f"{name}: not in marketplace.json")
    if f"(skills/{name})" not in readme:
        errors.append(f"{name}: not linked in README.md")

print(f"{len(skills)} skills checked")
if errors:
    print("\n".join("ERROR " + e for e in errors))
    sys.exit(1)
print("all good")
