#!/usr/bin/env python3
"""Validate category layout, provider records, skill metadata, links, and scripts."""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "catalog"
CATEGORIES = ("skills", "plugins", "mcps", "mods", "commands", "prompts", "providers", "notebooks")
REQUIRED_CATEGORIES = ("prompts", "skills", "commands", "mcps", "plugins", "providers", "notebooks")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
errors = []


def rel(path):
    return path.relative_to(ROOT).as_posix()


def check_categories():
    for name in CATEGORIES:
        directory = CATALOG / name
        if not directory.is_dir():
            if name in REQUIRED_CATEGORIES:
                errors.append(f"catalog/{name}/: missing category directory")
            continue
        entries = sorted(p.name for p in directory.iterdir())
        others = [e for e in entries if e != ".gitkeep"]
        if ".gitkeep" in entries and others:
            errors.append(f"catalog/{name}/: remove .gitkeep now that it has: {', '.join(others)}")
        if ".gitkeep" not in entries and not others:
            errors.append(f"catalog/{name}/: empty category without .gitkeep")


def check_catalog_counts():
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "repo" / "catalog_counts.py"), "--check"],
        capture_output=True,
        text=True,
    )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        errors.append(detail)


def notebook_entry_errors(notebooks, root):
    found = []
    if not notebooks.is_dir():
        return found

    required_files = ("notebook.ipynb", "README.md", "index.html")
    for entry in sorted(notebooks.iterdir()):
        if entry.name == ".gitkeep":
            continue
        if not entry.is_dir():
            found.append(
                f"{entry.relative_to(root).as_posix()}: notebook entries must be directories"
            )
            continue
        for name in required_files:
            path = entry / name
            if not path.is_file():
                found.append(f"{path.relative_to(root).as_posix()}: missing required file")
    return found


def check_notebooks():
    errors.extend(notebook_entry_errors(CATALOG / "notebooks", ROOT))


def check_skills():
    skills = CATALOG / "skills"
    if not skills.is_dir():
        return
    for directory in sorted(p for p in skills.iterdir() if p.is_dir()):
        skill = directory / "SKILL.md"
        if not skill.is_file():
            errors.append(f"{rel(skill)}: missing")
            continue
        text = skill.read_text(encoding="utf-8")
        parts = text.split("---\n", 2)
        if len(parts) != 3 or parts[0] != "":
            errors.append(f"{rel(skill)}: missing or unterminated YAML frontmatter")
            continue
        for key in ("name", "description"):
            if not re.search(rf"^{key}:\s*\S", parts[1], re.M):
                errors.append(f"{rel(skill)}: frontmatter missing {key}")


def check_providers():
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "providers" / "providers.py"), "check"],
        capture_output=True,
        text=True,
    )
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip()
        errors.append(f"catalog/providers/: provider validation failed: {detail}")


def check_links():
    for md in sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts):
        text = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).resolve().exists():
                errors.append(f"{rel(md)}: broken link {target}")


def check_scripts():
    for path in sorted(ROOT.rglob("*.py")):
        if ".git" in path.parts:
            continue
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except SyntaxError as exc:
            errors.append(f"{rel(path)}: python syntax error: {exc}")
    for path in sorted(ROOT.rglob("*.sh")):
        if ".git" in path.parts:
            continue
        result = subprocess.run(["sh", "-n", str(path)], capture_output=True, text=True)
        if result.returncode:
            errors.append(f"{rel(path)}: shell syntax error: {result.stderr.strip()}")


DOCS = ("CONVENTIONS.md", "COMMIT.md", "VALIDATION.md")

def check_docs():
    docs = ROOT / "docs"
    if not docs.is_dir():
        return
    for name in DOCS:
        path = docs / name
        if not path.is_file():
            errors.append(f"{rel(path)}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        if not re.match(r"^# \S", text):
            errors.append(f"{rel(path)}: missing H1")
        if not text.endswith("\n"):
            errors.append(f"{rel(path)}: missing trailing newline")

def main():
    check_docs()
    check_categories()
    check_catalog_counts()
    check_notebooks()
    check_skills()
    check_providers()
    check_links()
    check_scripts()
    if errors:
        for error in errors:
            print(f"error: {error}", file=sys.stderr)
        return 1
    print("extensions: checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
