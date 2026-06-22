# md-toc

A tiny, zero-dependency command-line tool that generates a Markdown table of
contents from the headings in a `.md` file, with GitHub-style anchor links.
Pure Python standard library — no install needed.

## Usage

```bash
python mdtoc.py README.md
```

## Example

Headings `# Intro` and `## Setup` produce:

```
- [Intro](#intro)
  - [Setup](#setup)
```

Fenced code blocks are skipped, so `#` lines inside ``` blocks are not mistaken
for headings.

## License

MIT
