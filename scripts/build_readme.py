#!/usr/bin/env python3
"""Rebuild README.md with topic links, TIL count badge, and alphabetical index.

Uses only the Python standard library. Scans all non-hidden topic directories
in the repository root (excluding `scripts/`), extracts the first `# H1` title
from each Markdown file inside them, and updates the marked sections in README.md.
"""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"

IGNORED_DIRS: set[str] = {
    "scripts",
    "__pycache__",
}

TOPIC_LABELS: dict[str, str] = {
    "devops": "DevOps",
    "fastapi": "FastAPI",
    "langgraph": "LangGraph",
    "nextjs": "Next.js",
    "postgresql": "PostgreSQL",
}

BADGE_START = "<!-- TIL:BADGE:START -->"
BADGE_END = "<!-- TIL:BADGE:END -->"
TOPICS_START = "<!-- TIL:TOPICS:START -->"
TOPICS_END = "<!-- TIL:TOPICS:END -->"
INDEX_START = "<!-- TIL:INDEX:START -->"
INDEX_END = "<!-- TIL:INDEX:END -->"

H1_PATTERN = re.compile(r"^#\s+(.+?)\s*#*$")
FENCE_PATTERN = re.compile(r"^\s*(`{3,}|~{3,})")

DEFAULT_README = f"""# Today I Learned

> Concise, practical engineering notes on Full-Stack Web & Agentic AI systems.

{BADGE_START}
{BADGE_END}
![Next.js](https://img.shields.io/badge/Next.js-7dcfff?style=flat-square&logo=nextdotjs&logoColor=c0caf5&labelColor=1a1b26)
![FastAPI](https://img.shields.io/badge/FastAPI-9ece6a?style=flat-square&logo=fastapi&logoColor=1a1b26&labelColor=1a1b26)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-7aa2f7?style=flat-square&logo=postgresql&logoColor=1a1b26&labelColor=1a1b26)
![LangGraph](https://img.shields.io/badge/LangGraph-bb9af7?style=flat-square&logo=langchain&logoColor=1a1b26&labelColor=1a1b26)
![DevOps](https://img.shields.io/badge/DevOps-e0af68?style=flat-square&logo=docker&logoColor=1a1b26&labelColor=1a1b26)

A living knowledge base of bite-sized fixes, architecture patterns, debugging takeaways, and production lessons across **Next.js**, **FastAPI**, **PostgreSQL**, **LangGraph**, and **DevOps**.

---

## Topics

{TOPICS_START}
{TOPICS_END}

---

## Index

{INDEX_START}
{INDEX_END}

---

## Usage

1. Copy [`_template.md`](_template.md) into the appropriate topic folder.
2. Write a short, focused note with an `# H1` title.
3. Run `python scripts/build_readme.py` (or push to `main` to let GitHub Actions update the index automatically).
"""


def format_topic_label(folder_name: str) -> str:
    """Return a clean display label for a topic folder."""
    key = folder_name.lower()
    if key in TOPIC_LABELS:
        return TOPIC_LABELS[key]
    return folder_name.replace("-", " ").replace("_", " ").title()


def github_anchor(heading: str) -> str:
    """Convert a Markdown heading into its GitHub anchor slug."""
    cleaned = re.sub(r"[^\w\s-]", "", heading.strip().lower())
    return re.sub(r"\s+", "-", cleaned)


def extract_h1_title(md_path: Path) -> str:
    """Extract the first top-level `# H1` heading from a Markdown file.

    Skips optional YAML frontmatter and fenced code blocks. Falls back to a
    title-cased filename if no H1 heading is found.
    """
    lines = md_path.read_text(encoding="utf-8", errors="replace").splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    idx = 0

    # Skip leading YAML frontmatter if present
    if lines and lines[0].strip() == "---":
        for end_idx in range(1, len(lines)):
            if lines[end_idx].strip() in ("---", "..."):
                idx = end_idx + 1
                break

    for line in lines[idx:]:
        fence_match = FENCE_PATTERN.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue

        if in_fence:
            continue

        h1_match = H1_PATTERN.match(line)
        if h1_match:
            title = h1_match.group(1).strip()
            if title:
                return title

    return md_path.stem.replace("-", " ").replace("_", " ").title()


def is_ignored_relative_path(rel_path: Path) -> bool:
    """Ignore hidden path segments or underscore-prefixed helper files."""
    for part in rel_path.parts:
        if part.startswith(".") or part.startswith("_"):
            return True
    return False


def collect_topics(root: Path) -> list[tuple[str, str, list[tuple[str, str]]]]:
    """Scan topic folders and collect sorted `(title, rel_posix_path)` entries."""
    topic_dirs = [
        path
        for path in root.iterdir()
        if path.is_dir()
        and not path.name.startswith(".")
        and path.name not in IGNORED_DIRS
    ]
    topic_dirs.sort(key=lambda p: format_topic_label(p.name).lower())

    topics: list[tuple[str, str, list[tuple[str, str]]]] = []
    for topic_dir in topic_dirs:
        label = format_topic_label(topic_dir.name)
        entries: list[tuple[str, str]] = []

        for md_file in topic_dir.rglob("*.md"):
            rel_inside_topic = md_file.relative_to(topic_dir)
            if is_ignored_relative_path(rel_inside_topic):
                continue
            title = extract_h1_title(md_file)
            rel_posix = md_file.relative_to(root).as_posix()
            entries.append((title, rel_posix))

        entries.sort(key=lambda item: (item[0].lower(), item[1].lower()))
        topics.append((topic_dir.name, label, entries))

    return topics


def render_badge(total_count: int) -> str:
    """Render the Tokyo Night-styled shields.io TIL count badge."""
    return (
        f"![TIL Count](https://img.shields.io/badge/TILs-{total_count}-7aa2f7"
        "?style=flat-square&labelColor=1a1b26)"
    )


def render_topics_table(topics: list[tuple[str, str, list[tuple[str, str]]]]) -> str:
    """Render the Markdown topic navigation table."""
    if not topics:
        return "_No topics found._"

    lines = [
        "| Topic | Folder | Entries |",
        "| :--- | :--- | :---: |",
    ]
    for folder_name, label, entries in topics:
        anchor = github_anchor(label)
        folder_url = quote(f"{folder_name}/", safe="/")
        lines.append(
            f"| [{label}](#{anchor}) | [`{folder_name}/`]({folder_url}) | {len(entries)} |"
        )
    return "\n".join(lines)


def render_index(topics: list[tuple[str, str, list[tuple[str, str]]]]) -> str:
    """Render the alphabetical index grouped under each topic heading."""
    if not topics:
        return "_No TILs yet._"

    sections: list[str] = []
    for _, label, entries in topics:
        section_lines = [f"### {label}", ""]
        if entries:
            for title, rel_posix in entries:
                escaped_title = title.replace("[", r"\[").replace("]", r"\]")
                link_target = quote(rel_posix, safe="/")
                section_lines.append(f"- [{escaped_title}]({link_target})")
        else:
            section_lines.append("_No TILs yet._")
        sections.append("\n".join(section_lines))

    return "\n\n".join(sections)


def replace_section(content: str, start_marker: str, end_marker: str, body: str) -> str:
    """Replace content between start_marker and end_marker."""
    pattern = re.compile(
        rf"({re.escape(start_marker)}\n?).*?(\n?{re.escape(end_marker)})",
        flags=re.DOTALL,
    )
    replacement = f"{start_marker}\n{body}\n{end_marker}"
    updated, count = pattern.subn(lambda _: replacement, content, count=1)
    if count != 1:
        raise ValueError(f"Missing or malformed marker pair: {start_marker} / {end_marker}")
    return updated


def build_readme(root: Path = REPO_ROOT, readme_path: Path = README_PATH) -> tuple[int, bool]:
    """Rebuild README.md and return `(total_tils, changed)`."""
    topics = collect_topics(root)
    total_count = sum(len(entries) for _, _, entries in topics)

    if readme_path.exists():
        original = readme_path.read_text(encoding="utf-8")
        markers = (
            BADGE_START,
            BADGE_END,
            TOPICS_START,
            TOPICS_END,
            INDEX_START,
            INDEX_END,
        )
        base_content = original if all(m in original for m in markers) else DEFAULT_README
    else:
        original = ""
        base_content = DEFAULT_README

    updated = replace_section(base_content, BADGE_START, BADGE_END, render_badge(total_count))
    updated = replace_section(
        updated, TOPICS_START, TOPICS_END, render_topics_table(topics)
    )
    updated = replace_section(updated, INDEX_START, INDEX_END, render_index(topics))
    if not updated.endswith("\n"):
        updated += "\n"

    changed = updated != original
    if changed:
        readme_path.write_text(updated, encoding="utf-8", newline="\n")

    return total_count, changed


def main() -> None:
    total_count, changed = build_readme()
    status = "updated" if changed else "already up to date"
    print(f"README.md {status} ({total_count} TIL{'s' if total_count != 1 else ''} indexed).")


if __name__ == "__main__":
    main()
