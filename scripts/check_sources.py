#!/usr/bin/env python3
"""Check that every platform source URL still responds.

Exit code 1 if any URL is unreachable or returns an error status,
so the weekly GitHub Actions run fails loudly and prompts a re-check.
Some sites block bots with 403; those are reported as warnings, not failures.
"""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "platforms.json").read_text(encoding="utf-8"))


def check(url):
    req = urllib.request.Request(url, headers={"User-Agent": "free-compute-atlas-linkcheck/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:  # DNS, timeout, TLS, ...
        return str(e)


def main():
    failures = []
    for p in DATA["platforms"]:
        status = check(p["url"])
        if status == 200:
            print(f"OK    {p['name']}: {p['url']}")
        elif status in (401, 403, 429):
            print(f"WARN  {p['name']}: HTTP {status} (likely bot protection) {p['url']}")
        else:
            print(f"FAIL  {p['name']}: {status} {p['url']}")
            failures.append(p["name"])
    if failures:
        print(f"\n{len(failures)} source(s) need re-checking: {', '.join(failures)}")
        return 1
    print("\nAll sources reachable.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
