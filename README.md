# 📝 Markdown to HTML Converter

Convert Markdown files to HTML.

## Features

- Single file conversion
- Batch conversion
- Custom templates
- Syntax highlighting
- GitHub-style output

## Installation

```bash
git clone https://github.com/username/md2html.git
cd md2html
pip install -r requirements.txt
```

## Usage

```bash
# Convert single file
python md2html.py readme.md

# Convert with custom template
python md2html.py readme.md --template custom.html

# Batch convert directory
python md2html.py ./docs/ --output ./html/

# GitHub style
python md2html.py readme.md --github

# With syntax highlighting
python md2html.py readme.md --highlight
```

## Options

```
--output     Output directory
--template   Custom HTML template
--github     GitHub-style output
--highlight  Syntax highlighting
--css        Custom CSS file
--title      Page title
```

## Python API

```python
from md2html import convert

# Simple conversion
html = convert("# Hello\n\nThis is **bold** text.")

# From file
html = convert_file("readme.md")

# With options
html = convert("# Title", template="custom.html", github=True)
```
