#!/usr/bin/env python3
"""Validate skill pack structure and SKILL.md frontmatter."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
EXPECTED_COUNT = 5
AUTO_INVOKE_ALLOWED = {"note-single-lecture"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DESC_MAX = 1024


def parse_frontmatter(text: str) -> dict[str, object]:
    if not text.startswith("---"):
        raise ValueError("missing YAML frontmatter opening ---")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("missing YAML frontmatter closing ---")
    block = text[3:end].strip("\n")
    data: dict[str, object] = {}
    current_key: str | None = None
    folded_lines: list[str] = []
    in_fold = False
    metadata: dict[str, str] = {}
    in_metadata = False

    def flush_fold() -> None:
        nonlocal current_key, folded_lines, in_fold
        if current_key is not None and in_fold:
            data[current_key] = " ".join(part.strip() for part in folded_lines if part.strip())
        folded_lines = []
        in_fold = False
        current_key = None

    for raw in block.splitlines():
        line = raw.rstrip()
        if in_metadata:
            if line.startswith("  ") and ":" in line:
                key, _, value = line.strip().partition(":")
                metadata[key.strip()] = value.strip()
                continue
            in_metadata = False
            data["metadata"] = metadata
            metadata = {}

        if in_fold:
            if line.startswith(" ") or line.startswith("\t"):
                folded_lines.append(line)
                continue
            flush_fold()

        if not line.strip():
            continue

        if line.startswith("metadata:"):
            in_metadata = True
            metadata = {}
            continue

        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")

        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if value in (">-", "|", ">", "|-"):
            current_key = key
            in_fold = True
            folded_lines = []
            continue
        if value.lower() in ("true", "false"):
            data[key] = value.lower() == "true"
        else:
            data[key] = value.strip("\"'")

    if in_fold:
        flush_fold()
    if in_metadata:
        data["metadata"] = metadata
    return data


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]

    text = skill_md.read_text(encoding="utf-8")
    try:
        meta = parse_frontmatter(text)
    except ValueError as exc:
        return [f"{skill_dir.name}: {exc}"]

    name = meta.get("name")
    if not isinstance(name, str) or not name:
        errors.append(f"{skill_dir.name}: missing name")
    else:
        if name != skill_dir.name:
            errors.append(f"{skill_dir.name}: name {name!r} != directory name")
        if not NAME_RE.fullmatch(name):
            errors.append(f"{skill_dir.name}: invalid name {name!r}")

    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{skill_dir.name}: missing description")
    elif len(description) > DESC_MAX:
        errors.append(f"{skill_dir.name}: description length {len(description)} > {DESC_MAX}")

    disable = meta.get("disable-model-invocation")
    if skill_dir.name not in AUTO_INVOKE_ALLOWED:
        if disable is not True:
            errors.append(f"{skill_dir.name}: extension skills must set disable-model-invocation: true")

    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills directory not found: {SKILLS_DIR}", file=sys.stderr)
        return 1

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith("."))
    errors: list[str] = []

    if len(skill_dirs) != EXPECTED_COUNT:
        errors.append(f"expected {EXPECTED_COUNT} skills, found {len(skill_dirs)}")

    for skill_dir in skill_dirs:
        errors.extend(validate_skill(skill_dir))

    if errors:
        print("Skill validation failed:")
        for err in errors:
            print(f"  - {err}")
        return 1

    names = ", ".join(p.name for p in skill_dirs)
    print(f"OK: {len(skill_dirs)} skills validated ({names})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
