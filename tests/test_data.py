#!/usr/bin/env python3
"""Validate data/platforms.json structure. Run: python3 tests/test_data.py"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "platforms.json").read_text(encoding="utf-8"))

REQUIRED = ["id", "name", "url", "category", "quota", "requirements",
            "best_for", "caveats", "tags", "verification"]
LEVELS = {"tested", "official", "unverified", "pitfall"}
TAGS = {"nocard", "china", "agent", "student", "gpu"}

errors = []
ids = set()
for p in DATA["platforms"]:
    for field in REQUIRED:
        if field not in p or p[field] in ("", None):
            errors.append(f"{p.get('id', '?')}: missing {field}")
    if p["id"] in ids:
        errors.append(f"duplicate id: {p['id']}")
    ids.add(p["id"])
    if not p["url"].startswith("https://"):
        errors.append(f"{p['id']}: url must be https")
    bad = set(p["tags"]) - TAGS
    if bad:
        errors.append(f"{p['id']}: unknown tags {bad}")
    v = p["verification"]
    if v.get("level") not in LEVELS:
        errors.append(f"{p['id']}: bad verification level {v.get('level')}")
    if len(v.get("date", "")) != 10:
        errors.append(f"{p['id']}: verification date must be YYYY-MM-DD")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(DATA['platforms'])} platforms, updated {DATA['updated_at']}")
