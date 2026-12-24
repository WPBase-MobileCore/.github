#!/usr/bin/env python3
"""Validate organization YAML syntax and local Markdown links."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
PLACEHOLDER = re.compile(r"\{\{[A-Z0-9_-]+\}\}")


def local_target(path: Path, target: str) -> Path | None:
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or target.startswith(("#", "mailto:")):
        return None
    if PLACEHOLDER.search(target):
        return None
    clean = unquote(parsed.path)
    if not clean:
        return None
    return path.parent / clean


def main() -> int:
    errors: list[str] = []
    yaml_files = sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file() and path.suffix.lower() in {".yml", ".yaml"}
    )
    for path in yaml_files:
        try:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            errors.append(f"YAML: {path.relative_to(ROOT)}: {exc}")

    markdown_files = sorted(ROOT.rglob("*.md"))
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            resolved = local_target(path, target.strip().split(" ", 1)[0])
            if resolved is None:
                continue
            candidate = resolved.resolve()
            if not candidate.exists():
                errors.append(
                    f"Markdown: {path.relative_to(ROOT)}: missing local target {target}"
                )

    required = [
        ROOT / "profile" / "README.md",
        ROOT / "AGENTS.md",
        ROOT / "docs" / "README.md",
    ]
    for path in required:
        if not path.is_file():
            errors.append(f"Missing required file: {path.relative_to(ROOT)}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(yaml_files)} YAML files and {len(markdown_files)} Markdown files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
