"""MkDocs hook: put the diagrams of this documentation inline into the page.

Why: the diagrams (docs/assets/diagrams/*.svg, built by
scripts/diagrams/build.py) take their colours from CSS variables of the page,
so they follow light and dark mode, and their boxes can be clicked. That only
works when the SVG is part of the page, not when it is loaded as <img>.

In the Markdown sources a diagram stays a normal image:

    ![Architektur von RDG](assets/diagrams/architektur.svg)

so the Markdown export and any other viewer still show the file (with the
light fallback colours). The hook swaps <p><img ...></p> for
<div class="rg-fig">...svg...</div> and makes the ids inside each copy unique,
because one page (the combined document) can show the same diagram twice.
"""

from __future__ import annotations

import os
import re

IMG = re.compile(
    r'<p>\s*<img\s+alt="([^"]*)"\s+src="[^"]*?assets/diagrams/([a-z0-9-]+)\.svg"\s*/?>\s*</p>'
)
_docs_dir = ""


def on_config(config, **kwargs):
    global _docs_dir
    _docs_dir = config["docs_dir"]
    return config


def on_page_content(html, page, config, files, **kwargs):
    count = {}

    def inline(m):
        alt, name = m.group(1), m.group(2)
        path = os.path.join(_docs_dir, "assets", "diagrams", f"{name}.svg")
        if not os.path.exists(path):
            return m.group(0)
        with open(path, encoding="utf-8") as f:
            svg = f.read()
        count[name] = count.get(name, 0) + 1
        svg = svg.replace(f"{name}__", f"{name}-{count[name]}__")
        return f'<div class="rg-fig" data-name="{name}">{svg}</div>'

    return IMG.sub(inline, html)
