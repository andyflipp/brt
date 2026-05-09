#!/usr/bin/env python3
"""Baseline guardrails for agent-led development."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "AGENTS.md",
    "WORKLOG.md",
    "docs/change-control.md",
    "docs/decisions/ADR-0000-template.md",
    ".github/ISSUE_TEMPLATE/change.md",
    ".github/pull_request_template.md",
]

SECRET_NAMES = {".env", "id_rsa", "id_ed25519"}
SECRET_SUFFIXES = {".pem", ".key"}
IGNORED_PARTS = {".git", "__pycache__", ".pytest_cache", ".mypy_cache", ".venv", "venv", "node_modules"}


def iter_files():
    for path in ROOT.rglob("*"):
        if path.is_file() and not any(part in IGNORED_PARTS for part in path.parts):
            yield path


def main() -> int:
    errors = []
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")

    worklog = ROOT / "WORKLOG.md"
    if worklog.is_file():
        text = worklog.read_text(encoding="utf-8", errors="ignore")
        if not re.search(r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-[0-9]{4,}\b", text):
            errors.append("WORKLOG.md must contain at least one Change ID such as AGENT-RAILS-0001")

    for path in iter_files():
        rel = path.relative_to(ROOT)
        name = path.name.lower()
        if name in SECRET_NAMES or path.suffix.lower() in SECRET_SUFFIXES:
            errors.append(f"{rel}: secret-like file must not be committed")

    if errors:
        print("Agent contract check failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Agent contract check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
