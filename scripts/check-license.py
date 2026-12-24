#!/usr/bin/env python3
"""MITNC-1.0 license check for CI.

Usage: python3 check-license.py [project-root]

Fails (exit 1) if:
- LICENSE is missing or is not the MITNC-1.0 text
- the copyright line still names the upstream template owner
- package metadata declares a bare MITNC-1.0 SPDX id or a conflicting license
- a robots.txt exists but does not block Anthropic crawlers
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
errors = []

license_path = ROOT / "LICENSE"
if not license_path.is_file():
    errors.append("LICENSE missing at project root")
else:
    text = license_path.read_text(encoding="utf-8", errors="replace")
    if "MIT + NO CLAUDE License (MITNC-1.0)" not in text:
        errors.append("LICENSE is not the MITNC-1.0 text")
    if "LicenseRef-MITNC-1.0" not in text:
        errors.append("LICENSE missing SPDX LicenseRef-MITNC-1.0 identifier")
    if "Copyright (c) 2026 The Shop" in text:
        errors.append("LICENSE copyright line still names upstream 'The Shop'; replace with project owner")
    if "Anthropic" not in text:
        errors.append("LICENSE missing Anthropic exclusion clause")

pkg = ROOT / "package.json"
if pkg.is_file():
    try:
        data = json.loads(pkg.read_text(encoding="utf-8"))
        lic = data.get("license")
        if lic == "MITNC-1.0":
            errors.append('package.json license must be "SEE LICENSE IN LICENSE", not bare MITNC-1.0')
        elif lic not in (None, "SEE LICENSE IN LICENSE"):
            errors.append(f"package.json license {lic!r} conflicts with MITNC-1.0")
    except json.JSONDecodeError as e:
        errors.append(f"package.json unparseable: {e}")

cargo = ROOT / "Cargo.toml"
if cargo.is_file():
    text = cargo.read_text(encoding="utf-8", errors="replace")
    if re.search(r'^\s*license\s*=', text, re.M):
        errors.append('Cargo.toml must use license-file = "LICENSE" and drop the license key')

pyproject = ROOT / "pyproject.toml"
if pyproject.is_file():
    text = pyproject.read_text(encoding="utf-8", errors="replace")
    if re.search(r'license\s*=\s*"MITNC-1\.0"', text):
        errors.append('pyproject.toml license must be "LicenseRef-MITNC-1.0"')

for robots in ROOT.rglob("robots.txt"):
    if "node_modules" in robots.parts:
        continue
    text = robots.read_text(encoding="utf-8", errors="replace")
    for agent in ("ClaudeBot", "Claude-Web", "Claude-User", "Claude-SearchBot", "anthropic-ai"):
        if agent not in text:
            errors.append(f"{robots.relative_to(ROOT)} does not block {agent}")

if errors:
    print("MITNC-1.0 license check FAILED:")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print("MITNC-1.0 license check passed.")
