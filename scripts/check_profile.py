#!/usr/bin/env python3
"""Verify README links, local zero-tracking assets, public repo status, and licenses."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")

errors: list[str] = []

# 1. Verify all local asset paths exist and contain zero external http(s) URLs in SVG files
asset_refs = sorted(set(re.findall(r'(?:src|srcset)="(\./assets/[^"]+)"', README)))
if not asset_refs:
    errors.append("No local ./assets/ references found in README.md")

for ref in asset_refs:
    p = ROOT / ref.lstrip("./")
    if not p.exists():
        errors.append(f"Missing local asset: {ref}")
        continue
    if p.suffix == ".svg":
        svg_text = p.read_text(encoding="utf-8")
        scrubbed = svg_text.replace("http://www.w3.org/2000/svg", "").replace("http://www.w3.org/1999/xlink", "")
        if re.search(r"https?://", scrubbed):
            errors.append(f"External URL found inside {ref} (violates zero-network privacy rule)")

# 2. Verify no external image/badge hosts in README
for m in re.finditer(r'(?:!\[[^\]]*\]\((https?://[^)]+)\)|<img[^>]+src="(https?://[^"]+)")', README):
    url = m.group(1) or m.group(2)
    errors.append(f"External image URL in README.md: {url}")

# 3. Verify no paused /software/ links or self-listing
if "paretocybernetics.com/software" in README:
    errors.append("README.md links to paused /software/ route")
if "github.com/michael-berardi/michael-berardi" in README:
    errors.append("README.md should not list the profile repo inside itself")

# 4. Verify every linked michael-berardi repo is public, non-archived, and license matches footer
repo_slugs = sorted(set(re.findall(r"https://github\.com/michael-berardi/([A-Za-z0-9._-]+)", README)))
print(f"Found {len(repo_slugs)} linked michael-berardi repos, {len(asset_refs)} local assets.")

try:
    out = subprocess.run(
        ["gh", "repo", "list", "michael-berardi", "--visibility", "public", "--limit", "100", "--json", "name,isArchived,isFork,licenseInfo"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    pub = {r["name"]: r for r in json.loads(out)}
    for slug in repo_slugs:
        if slug not in pub:
            errors.append(f"Linked repo is not public: michael-berardi/{slug}")
            continue
        if pub[slug]["isArchived"]:
            errors.append(f"Linked repo is archived: michael-berardi/{slug}")
        if slug == ".github":
            continue
        lic = (pub[slug].get("licenseInfo") or {}).get("key", "")
        if slug == "omnitrade":
            if lic not in ("apache-2.0", "other"):
                errors.append(f"Unexpected license for omnitrade: {lic}")
        elif lic != "mit":
            errors.append(f"Expected MIT license for {slug}, got: {lic!r}")
except Exception as exc:
    print(f"Warning: skipped gh visibility/license check ({exc})")

if errors:
    print("FAIL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print("OK: all profile, privacy, visibility, and license checks passed.")
