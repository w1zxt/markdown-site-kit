"""Build a small static website from Markdown files."""
import argparse
import html
import re
from pathlib import Path

import markdown

CSS = """
:root { color-scheme: light; font-family: system-ui, sans-serif; color: #202938; background: #f5f7fb; }
body { margin: 0; line-height: 1.65; }
header, main, footer { max-width: 860px; margin: auto; padding: 1.2rem; }
header { border-bottom: 1px solid #dce2ea; }
nav { display: flex; flex-wrap: wrap; gap: 1rem; }
a { color: #2457a7; }
main { background: white; margin-top: 1.5rem; border-radius: 14px; padding: 2rem; }
pre { overflow-x: auto; padding: 1rem; background: #172033; color: #f3f5f8; border-radius: 8px; }
code { font-family: ui-monospace, monospace; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #dce2ea; padding: .5rem; text-align: left; }
img { max-width: 100%; height: auto; }
"""


def slugify(value: str) -> str:
    slug = re.sub(r"[^\w]+", "-", value.lower(), flags=re.UNICODE)
    slug = re.sub(r"[_-]+", "-", slug).strip("-")
    if not slug:
        raise ValueError("Markdown filename must contain letters or numbers")
    return slug


def extract_title(source: str, fallback: str) -> tuple[str, str]:
    lines = source.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            del lines[index]
            return title or fallback, "\n".join(lines)
    return fallback.replace("-", " ").title(), source


def render_page(title: str, body_html: str, navigation: str) -> str:
    safe_title = html.escape(title)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{safe_title}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header><nav>{navigation}</nav></header>
  <main><h1>{safe_title}</h1>{body_html}</main>
  <footer><small>Generated with markdown-site-kit</small></footer>
</body>
</html>
"""


def build_site(source_dir: str | Path, output_dir: str | Path) -> list[Path]:
    source = Path(source_dir)
    output = Path(output_dir)
    if not source.is_dir():
        raise FileNotFoundError(f"Source directory not found: {source}")
    markdown_files = sorted(source.glob("*.md"))
    if not markdown_files:
        raise ValueError("No Markdown files found in source directory")

    pages = []
    used_slugs = set()
    for path in markdown_files:
        slug = slugify(path.stem)
        if slug in used_slugs:
            raise ValueError(f"Duplicate page slug: {slug}")
        used_slugs.add(slug)
        title, body = extract_title(path.read_text(encoding="utf-8"), path.stem)
        body_html = markdown.markdown(body, extensions=["fenced_code", "tables"])
        pages.append((slug, title, body_html))

    output.mkdir(parents=True, exist_ok=True)
    navigation = " ".join(
        f'<a href="{html.escape(slug)}.html">{html.escape(title)}</a>'
        for slug, title, _ in pages
    )
    written = []
    for slug, title, body_html in pages:
        target = output / f"{slug}.html"
        target.write_text(render_page(title, body_html, navigation), encoding="utf-8")
        written.append(target)

    index_links = "".join(
        f'<li><a href="{html.escape(slug)}.html">{html.escape(title)}</a></li>'
        for slug, title, _ in pages
    )
    index_body = f"<p>Choose a page:</p><ul>{index_links}</ul>"
    index = output / "index.html"
    index.write_text(render_page("Home", index_body, navigation), encoding="utf-8")
    (output / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    return [index, *written]


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a static site from Markdown")
    parser.add_argument("--source", default="content")
    parser.add_argument("--output", default="dist")
    args = parser.parse_args()
    pages = build_site(args.source, args.output)
    print(f"Generated {len(pages)} pages in {args.output}")


if __name__ == "__main__":
    main()
