#!/usr/bin/env python3
"""Markdown to HTML Converter."""

import markdown
import os
import argparse
from pathlib import Path

DEFAULT_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body { max-width: 800px; margin: 0 auto; padding: 20px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; }
        pre { background: #f6f8fa; padding: 16px; border-radius: 6px; overflow-x: auto; }
        code { background: #f6f8fa; padding: 2px 6px; border-radius: 4px; }
        pre code { padding: 0; }
        img { max-width: 100%; }
        blockquote { border-left: 4px solid #dfe2e5; margin: 0; padding-left: 16px; color: #6a737d; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #dfe2e5; padding: 6px 13px; }
        tr:nth-child(2n) { background: #f6f8fa; }
    </style>
</head>
<body>
{content}
</body>
</html>
"""

GITHUB_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body { max-width: 800px; margin: 0 auto; padding: 20px; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; color: #24292e; }
        h1, h2, h3, h4, h5, h6 { margin-top: 24px; margin-bottom: 16px; font-weight: 600; line-height: 1.25; }
        h1 { font-size: 2em; padding-bottom: .3em; border-bottom: 1px solid #eaecef; }
        h2 { font-size: 1.5em; padding-bottom: .3em; border-bottom: 1px solid #eaecef; }
        a { color: #0366d6; text-decoration: none; }
        a:hover { text-decoration: underline; }
        pre { background: #f6f8fa; padding: 16px; overflow: auto; border-radius: 6px; }
        code { font-family: SFMono-Regular, Consolas, 'Liberation Mono', Menlo, monospace; font-size: 85%; padding: .2em .4em; margin: 0; background-color: rgba(27,31,35,.05); border-radius: 3px; }
        pre code { padding: 0; background: none; }
        blockquote { margin: 0; padding: 0 1em; color: #6a737d; border-left: .25em solid #dfe2e5; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #dfe2e5; padding: 6px 13px; }
        tr:nth-child(2n) { background: #f6f8fa; }
        img { max-width: 100%; box-sizing: content-box; background: #fff; }
        hr { height: .25em; padding: 0; margin: 24px 0; background: #e1e4e8; border: 0; }
    </style>
</head>
<body>
{content}
</body>
</html>
"""

def convert(md_content: str, template: str = None, github: bool = False, 
            highlight: bool = False, title: str = "Document") -> str:
    """Convert Markdown to HTML."""
    
    # Markdown extensions
    extensions = ["fenced_code", "tables", "strike", "footnotes"]
    if highlight:
        extensions.append("codehilite")
    
    html = markdown.markdown(md_content, extensions=extensions)
    
    # Choose template
    if github:
        tmpl = GITHUB_TEMPLATE
    elif template and os.path.exists(template):
        with open(template) as f:
            tmpl = f.read()
    else:
        tmpl = DEFAULT_TEMPLATE
    
    # Extract title from first H1
    if "{title}" in tmpl:
        if not title or title == "Document":
            import re
            h1 = re.search(r'^# (.+)$', md_content, re.MULTILINE)
            title = h1.group(1) if h1 else "Document"
        tmpl = tmpl.replace("{title}", title)
    
    return tmpl.replace("{content}", html)

def convert_file(input_path: str, output_path: str = None, **kwargs):
    """Convert Markdown file to HTML."""
    with open(input_path) as f:
        md_content = f.read()
    
    html = convert(md_content, **kwargs)
    
    if output_path:
        with open(output_path, 'w') as f:
            f.write(html)
        print(f"✅ Saved: {output_path}")
    else:
        print(html)

def batch_convert(input_dir: str, output_dir: str = None, **kwargs):
    """Batch convert all Markdown files."""
    Path(output_dir or input_dir).mkdir(parents=True, exist_ok=True)
    
    for md_file in Path(input_dir).glob("*.md"):
        output = str(Path(output_dir or input_dir) / f"{md_file.stem}.html")
        convert_file(str(md_file), output, **kwargs)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Markdown to HTML Converter")
    parser.add_argument("input", help="Input file or directory")
    parser.add_argument("--output", "-o", help="Output file or directory")
    parser.add_argument("--template", help="Custom HTML template")
    parser.add_argument("--github", action="store_true", help="GitHub-style output")
    parser.add_argument("--highlight", action="store_true", help="Syntax highlighting")
    parser.add_argument("--title", default="Document", help="Page title")
    
    args = parser.parse_args()
    
    if os.path.isdir(args.input):
        batch_convert(args.input, args.output, template=args.template,
                     github=args.github, highlight=args.highlight, title=args.title)
    else:
        convert_file(args.input, args.output, template=args.template,
                    github=args.github, highlight=args.highlight, title=args.title)
