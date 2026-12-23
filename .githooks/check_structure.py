#!/usr/bin/env python3
"""Structural rules that ADR-0004, ADR-0008 and ADR-0017 depend on, checked at push time.

A rule nothing checks gets contradicted -- which is how ``docs/`` reached 97
files before ADR-0004. Invoked by ``.githooks/pre-push``; exits non-zero with
one line per violation.
"""
import re
import sys
from pathlib import Path

# ADR-0004: docs/ holds decisions, terms, roadmap, research, agent conventions.
DOCS_ALLOWED_DIRS = {"adr", "agents", "research"}
DOCS_ALLOWED_FILES = {"index.md", "story-map.md"}

# ADR-0008: pyproject is the sole dependency source.
FORBIDDEN_DEP_FILES = re.compile(r"^(requirements.*\.txt|setup\.py)$")

README_MAX_LINES = 150

# ADR-0017: AGENTS.md only routes, and every route resolves.
AGENTS_MAX_LINES = 60
ENTRY_FILES = ("AGENTS.md", "CLAUDE.md", "CONTEXT.md", "README.md")
CHANGE_MAP = "docs/agents/change-map.md"
FENCE = re.compile(r"^```.*?^```", re.M | re.S)
LINK = re.compile(r"\]\(([^)\s]+)\)")
TICKED = re.compile(r"`([^`\s]+)`")


def check_docs_frozen(root: Path) -> list[str]:
    """Nothing in docs/ outside the allowlist."""
    docs = root / "docs"
    if not docs.is_dir():
        return []
    errors = []
    for entry in sorted(docs.iterdir()):
        if entry.is_dir():
            if entry.name not in DOCS_ALLOWED_DIRS:
                errors.append(f"docs/{entry.name}/ is not an allowed docs directory")
        elif entry.name not in DOCS_ALLOWED_FILES:
            errors.append(f"docs/{entry.name} is not an allowed docs file")
    return errors


def check_no_dep_files(root: Path) -> list[str]:
    """No requirements*.txt or setup.py may reappear."""
    return [
        f"{entry.name} is forbidden -- dependencies live in pyproject.toml"
        for entry in sorted(root.iterdir())
        if entry.is_file() and FORBIDDEN_DEP_FILES.match(entry.name)
    ]


def check_readme_cap(root: Path) -> list[str]:
    """README is the only user-facing doc, and it stays short."""
    readme = root / "README.md"
    if not readme.is_file():
        return ["README.md is missing"]
    n = len(readme.read_text(encoding="utf-8").splitlines())
    if n > README_MAX_LINES:
        return [f"README.md is {n} lines, cap is {README_MAX_LINES}"]
    return []


def check_agents_cap(root: Path) -> list[str]:
    """AGENTS.md is a router, so it stays short."""
    agents = root / "AGENTS.md"
    if not agents.is_file():
        return ["AGENTS.md is missing"]
    n = len(agents.read_text(encoding="utf-8").splitlines())
    if n > AGENTS_MAX_LINES:
        return [f"AGENTS.md is {n} lines, cap is {AGENTS_MAX_LINES} -- move content to docs/agents/"]
    return []


def check_links(root: Path) -> list[str]:
    """Relative links in the entry files and docs/ resolve, and so does each path in the change map."""
    pages = [root / name for name in ENTRY_FILES] + sorted((root / "docs").rglob("*.md"))
    errors = []
    for page in pages:
        if not page.is_file():
            continue
        text = FENCE.sub("", page.read_text(encoding="utf-8"))
        for target in LINK.findall(text):
            if re.match(r"[a-z]+:|#", target):
                continue
            if not (page.parent / target.split("#")[0]).exists():
                errors.append(f"{page.relative_to(root).as_posix()}: broken link {target}")
    change_map = root / CHANGE_MAP
    if not change_map.is_file():
        return [*errors, f"{CHANGE_MAP} is missing"]
    for path in TICKED.findall(change_map.read_text(encoding="utf-8")):
        if ("/" in path or "." in path) and not (root / path).exists():
            errors.append(f"{CHANGE_MAP}: {path} does not exist")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = (
        check_docs_frozen(root)
        + check_no_dep_files(root)
        + check_readme_cap(root)
        + check_agents_cap(root)
        + check_links(root)
    )
    for e in errors:
        print(f"  - {e}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
