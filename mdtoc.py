"""md-toc: generate a Markdown table of contents from heading lines.

A tiny, zero-dependency CLI. Scans a Markdown file for ATX headings (`#`..`######`),
skips fenced code blocks, and prints a nested bullet TOC with GitHub-style anchors.

Usage:
    python mdtoc.py README.md
"""
import re
import sys


def slugify(text: str) -> str:
    s = text.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"\s+", "-", s)


def make_toc(markdown: str) -> str:
    out = []
    in_code = False
    for line in markdown.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if not m:
            continue
        level = len(m.group(1))
        title = m.group(2).strip()
        out.append(f"{'  ' * (level - 1)}- [{title}](#{slugify(title)})")
    return "\n".join(out)


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("usage: python mdtoc.py <file.md>")
    with open(sys.argv[1], encoding="utf-8") as f:
        print(make_toc(f.read()))


if __name__ == "__main__":
    main()
