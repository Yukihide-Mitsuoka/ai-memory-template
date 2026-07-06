#!/usr/bin/env python3
"""Vault integrity checks (stdlib only).

Checks:
1. 30_memory/**/*.md: frontmatter has name/description/metadata.type/updated;
   type matches its parent folder; name matches the filename; updated is YYYY-MM-DD.
2. All [[wikilinks]] (outside fenced code blocks) resolve to a note's filename or
   frontmatter id/name.
3. Every 30_memory file is listed in MEMORY.md (index completeness).

Exit 0 = clean, 1 = findings (printed one per line).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".obsidian", "90_templates", "scripts"}
TYPES = {"user", "feedback", "project", "reference"}
findings: list[str] = []


def md_files():
    for p in ROOT.rglob("*.md"):
        if not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            yield p


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def parse_frontmatter(text: str) -> dict:
    m = re.match(r"\A---\n(.*?)\n---\n", text, flags=re.S)
    fm: dict[str, str] = {}
    if m:
        for line in m.group(1).splitlines():
            kv = re.match(r"\s*([A-Za-z_-]+):\s*(.*)$", line)
            if kv:
                fm[kv.group(1)] = kv.group(2).strip()
    return fm


notes = list(md_files())
targets: set[str] = set()
for p in notes:
    targets.add(p.stem)
    fm = parse_frontmatter(p.read_text(encoding="utf-8"))
    for key in ("id", "name"):
        if fm.get(key):
            targets.add(fm[key])
# Template names are legitimate link targets from AGENTS.md etc.
for p in (ROOT / "90_templates").glob("*.md"):
    targets.add(p.stem)

mem_index = (ROOT / "MEMORY.md").read_text(encoding="utf-8")

for p in notes:
    rel = p.relative_to(ROOT).as_posix()
    text = p.read_text(encoding="utf-8")

    for link in re.findall(r"\[\[([^\]|#]+)", strip_code(text)):
        if link.strip() not in targets:
            findings.append(f"{rel}: broken wikilink [[{link.strip()}]]")

    if rel.startswith("30_memory/"):
        fm = parse_frontmatter(text)
        for key in ("name", "description", "type", "updated"):
            if not fm.get(key):
                findings.append(f"{rel}: frontmatter missing '{key}'")
        if fm.get("name") and fm["name"] != p.stem:
            findings.append(f"{rel}: name '{fm['name']}' != filename '{p.stem}'")
        if fm.get("type") and fm["type"] not in TYPES:
            findings.append(f"{rel}: invalid type '{fm['type']}'")
        folder = p.relative_to(ROOT / "30_memory").parts[0]
        if fm.get("type") and fm["type"] != folder:
            findings.append(f"{rel}: type '{fm['type']}' but stored under '{folder}/'")
        if fm.get("updated") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm["updated"]):
            findings.append(f"{rel}: updated '{fm['updated']}' is not YYYY-MM-DD")
        if rel not in mem_index:
            findings.append(f"{rel}: not listed in MEMORY.md index")

print("\n".join(findings) if findings else "vault OK "
      f"({len(notes)} notes checked)")
sys.exit(1 if findings else 0)
