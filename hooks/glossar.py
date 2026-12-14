"""MkDocs hook: Fachbegriffe aus dem Glossar als Tooltip auf allen Seiten (Story DOC-6).

Liest die Tabelle in docs/anhang/glossar.md und hängt an jede Seite Definitionen der
Markdown-Erweiterung abbr an (*[Begriff]: Erklärung). Material zeigt sie beim Darüberfahren
als Tooltip (Feature content.tooltips).

Nicht auf der Glossar-Seite selbst und nicht im Gesamtdokument, dort steht das Glossar als
Anhang. Der Markdown-Download des Gesamtdokuments liest die Quelldateien und bleibt unberührt.
"""

from __future__ import annotations

import os
import re

GLOSSARY = "anhang/glossar.md"
SKIP_PAGES = {GLOSSARY, "gesamtdokument.md"}
# Wörter, die so oft vorkommen, dass ein Tooltip mehr stört als hilft
SKIP_TERMS = {"Sprint", "RDG", "Increment"}
# Begriffe mit Klammer oder Aufzählung: unter welchen Schreibweisen sie im Text vorkommen
ALIASES = {
    "Agent (KI-Agent)": ["KI-Agent"],
    "OIDC (OpenID Connect)": ["OIDC", "OpenID Connect"],
    "Definition of Done (DoD)": ["Definition of Done", "DoD"],
    "Definition of Ready (DoR)": ["Definition of Ready", "DoR"],
    "GitHub-Umgebung (Environment)": ["GitHub-Umgebung"],
    "OAuth-Token (Claude)": ["OAuth-Token"],
    "State (OpenTofu)": ["State"],
    "MVP, MLP, MMP": ["MVP", "MLP", "MMP"],
}

ROW = re.compile(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$")
_definitions: str | None = None


def _plain(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("`", "").replace("**", "").replace("*", "").strip()


def _load(docs_dir: str) -> str:
    path = os.path.join(docs_dir, GLOSSARY)
    lines = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = ROW.match(line)
            if not m or m.group(1) in ("Begriff", "---"):
                continue
            term, text = m.group(1), _plain(m.group(2))
            keys = ALIASES.get(term) or [re.sub(r"\s*\(.*\)$", "", term)]
            for key in keys:
                if key not in SKIP_TERMS:
                    lines.append(f"*[{key}]: {text}")
    return "\n".join(lines)


def on_config(config, **kwargs):
    global _definitions
    _definitions = _load(config.docs_dir)
    return config


def on_page_markdown(markdown, page, config, files, **kwargs):
    if not _definitions or page.file.src_uri in SKIP_PAGES:
        return markdown
    return markdown.rstrip("\n") + "\n\n" + _definitions + "\n"
