#!/usr/bin/env python3
"""Check every skill: SKILL.md header, Python syntax, JSON files, and links to local files.
usage: python3 tests/check_skills.py        (no extra packages needed)"""
import ast
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
errors = []


def fail(path, text):
    errors.append(f"{path.relative_to(ROOT)}: {text}")


def check_header(skill):
    f = skill / "SKILL.md"
    if not f.exists():
        errors.append(f"skills/{skill.name}: SKILL.md is missing")
        return
    m = re.match(r"---\r?\n(.*?)\r?\n---", f.read_text(encoding="utf-8"), re.S)
    if not m:
        fail(f, "no header between --- lines")
        return
    fields = dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))
    if fields.get("name", "").strip("\"'") != skill.name:
        fail(f, "name must match the folder name")
    if not 1 <= len(fields.get("description", "").strip("\"'")) <= 1100:
        fail(f, "description is missing or too long")


def check_files(skill):
    for f in skill.rglob("*.py"):
        try:
            ast.parse(f.read_text(encoding="utf-8"))
        except SyntaxError as e:
            fail(f, f"line {e.lineno}: {e.msg}")
    for f in skill.rglob("*.json"):
        try:
            json.loads(f.read_text(encoding="utf-8"))
        except ValueError as e:
            fail(f, f"not valid JSON: {e}")
    for f in skill.rglob("*.md"):
        for link in re.findall(r"\]\(([^)#\s]+)", f.read_text(encoding="utf-8")):
            if "://" not in link and not link.startswith("mailto:") and not (f.parent / link).exists():
                fail(f, f"link to a missing file: {link}")


def main():
    skills = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    for s in skills:
        check_header(s)
        check_files(s)
    print("\n".join(errors) if errors else f"{len(skills)} skills checked, no problem found")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
