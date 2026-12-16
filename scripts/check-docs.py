#!/usr/bin/env python3
"""Check the generated portal's routes and bilingual artifact coverage."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / "docs/index.html").read_text(encoding="utf-8")
match = re.search(r'<script id="field-data" type="application/json">(.*?)</script>', text, re.S)
if not match:
    raise SystemExit("Missing portal data")
data = json.loads(match.group(1))
pages = data["pages"]
errors = []
for lang in ("en", "es"):
    for stage in data["stages"]:
        if f"{lang}/stages/{stage['id']}" not in pages:
            errors.append(f"Missing stage: {lang}/{stage['id']}")
    for artifact in data["artifacts"]:
        if f"{lang}/artifacts/{artifact['id']}" not in pages:
            errors.append(f"Missing artifact: {lang}/{artifact['id']}")
for route, page in pages.items():
    other = page.get("other")
    if other and not other.endswith("/home") and other not in pages:
        errors.append(f"Broken language link: {route} -> {other}")
    for target in re.findall(r'href="#/([^"]+)"', page.get("html", "")):
        destination = target.split("?", 1)[0]
        if destination not in pages and not destination.endswith("/home"):
            errors.append(f"Broken route: {route} -> {destination}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Portal routes valid: {len(pages)} pages, {len(data['artifacts'])} artifacts per language.")
