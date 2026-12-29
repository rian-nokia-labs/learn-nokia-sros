#!/usr/bin/env python3
"""Check lesson front matter, CLI fences, relative links, and lab topologies."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
STATUSES = {"draft", "reviewed", "lab-verified"}
FENCE = re.compile(r"^```([A-Za-z0-9_-]+)\s*$", re.M)
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
REQUIRED = ("title", "slug", "phase", "release", "status", "docs")


def lesson_files() -> list[pathlib.Path]:
    files = list((ROOT / "docs").rglob("*.md"))
    files += list((ROOT / "labs").rglob("README.md"))
    return sorted(files)


def front_matter(text: str) -> tuple[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        return None
    return text[4:end], text[end + 5 :]


def field(block: str, name: str) -> str | None:
    match = re.search(rf"^{name}:\s*(.*)$", block, re.M)
    return match.group(1).strip() if match else None


def check_file(path: pathlib.Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    parsed = front_matter(text)
    rel = path.relative_to(ROOT)
    if parsed is None:
        errors.append(f"{rel}: missing front matter")
        return
    block, body = parsed
    for name in REQUIRED:
        if field(block, name) is None:
            errors.append(f"{rel}: missing {name}")
    status = field(block, "status")
    if status not in STATUSES:
        errors.append(f"{rel}: status must be one of {sorted(STATUSES)}")
    if status == "lab-verified" and field(block, "verified") is None:
        errors.append(f"{rel}: lab-verified requires a verified date")
    if "docs:" in block and not re.search(r"title:", block.split("docs:", 1)[1]):
        errors.append(f"{rel}: docs needs at least one entry")
    tags = FENCE.findall(text)
    if ("md-cli" in tags) != ("classic" in tags):
        errors.append(f"{rel}: configuration lessons need both md-cli and classic fences")
    for target in LINK.findall(body):
        target = target.split()[0].strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if not target or not target.endswith(".md"):
            continue
        if not (path.parent / target).resolve().is_file():
            errors.append(f"{rel}: broken link {target}")


def check_topologies(errors: list[str]) -> None:
    for path in (ROOT / "labs").rglob("*.clab.yml"):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        if "nokia_srsim" not in text:
            errors.append(f"{rel}: kind must be nokia_srsim")
        if not re.search(r"type:\s*sr-1\b", text):
            errors.append(f"{rel}: type must be sr-1")
        if re.search(r"(?i)password\s*:", text):
            errors.append(f"{rel}: do not store a password in the topology")


def check_secrets(errors: list[str]) -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix == ".lic" or path.name == "SR_SIM_license.txt":
            errors.append(f"{path.relative_to(ROOT)}: license file must not be committed")
        if path.suffix in {".md", ".yml", ".yaml", ".py"}:
            text = path.read_text(encoding="utf-8", errors="ignore")
            header = "-----BEGIN " + "PRIVATE KEY-----"
            openssh = "-----BEGIN " + "OPENSSH PRIVATE KEY-----"
            if header in text or openssh in text:
                errors.append(f"{path.relative_to(ROOT)}: private key material")


def main() -> int:
    errors: list[str] = []
    for path in lesson_files():
        check_file(path, errors)
    check_topologies(errors)
    check_secrets(errors)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"checked {len(lesson_files())} lessons")
    return 0


if __name__ == "__main__":
    sys.exit(main())
