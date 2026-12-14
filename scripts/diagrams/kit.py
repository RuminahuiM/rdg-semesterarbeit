"""Small drawing kit for the diagrams of this documentation (story DOC-6).

Why our own kit instead of Mermaid: Mermaid draws grey boxes and arrows and
renders in a shadow DOM, so the page cannot style it. These SVGs use the brand
colours, product icons and work in light and dark mode, on the website, in
the PDF and as plain image files in the Markdown export.

How colours work: every colour is a CSS variable (--d-*) with a light
fallback. The website sets the variables for light and dark mode in
docs/stylesheets/visual.css (the hook hooks/diagrams.py inlines the SVG into
the page). Opened as a file, the fallbacks apply.

Run `python scripts/diagrams/build.py` after a change; it rewrites
docs/assets/diagrams/*.svg.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

ICONS = Path(__file__).parent / "icons"

# colour roles: (fill, stroke, title text, sub text)
ROLES = {
    "card":  ("var(--d-card,#ffffff)", "var(--d-line,#d9d5cb)", "var(--d-ink,#1f2328)", "var(--d-sub,#5b616b)"),
    "gold":  ("var(--d-gold-soft,#fdf3d6)", "var(--d-gold,#e3a400)", "var(--d-gold-ink,#5c4200)", "var(--d-gold-sub,#7a5a00)"),
    "plum":  ("var(--d-plum-soft,#f3e8fa)", "var(--d-plum,#6a2c91)", "var(--d-plum-ink,#3f1a57)", "var(--d-plum-sub,#6a3d85)"),
    "ok":    ("var(--d-ok-soft,#e3f0e6)", "var(--d-ok,#2f7a46)", "var(--d-ok-ink,#1d4d2c)", "var(--d-ok-sub,#2f6b40)"),
    "bad":   ("var(--d-bad-soft,#f9e1dd)", "var(--d-bad,#c8382f)", "var(--d-bad-ink,#6e1f19)", "var(--d-bad-sub,#8f2d26)"),
    "zone":  ("var(--d-zone,#f6f4ef)", "var(--d-line,#d9d5cb)", "var(--d-ink,#1f2328)", "var(--d-sub,#5b616b)"),
    "dark":  ("var(--d-dark,#23272e)", "var(--d-dark,#23272e)", "var(--d-dark-ink,#ffffff)", "var(--d-dark-sub,#c9ccd1)"),
    "ghost": ("none", "var(--d-line,#d9d5cb)", "var(--d-ink,#1f2328)", "var(--d-sub,#5b616b)"),
}

STYLE = """
.rgd text{font-family:var(--md-text-font-family,Roboto),"Segoe UI",Helvetica,Arial,sans-serif}
.rgd .t{font-size:14px;font-weight:600}
.rgd .s{font-size:12.5px}
.rgd .xs{font-size:11.5px}
.rgd .big{font-size:26px;font-weight:700}
.rgd .h{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.rgd .ink{fill:var(--d-ink,#1f2328)}
.rgd .sub{fill:var(--d-sub,#5b616b)}
.rgd .ln{stroke:var(--d-arrow,#8a8f98);stroke-width:1.6;fill:none}
.rgd .ln.dash{stroke-dasharray:5 5}
.rgd .ln.gold{stroke:var(--d-gold,#e3a400);stroke-width:2.4}
.rgd .ln.plum{stroke:var(--d-plum,#6a2c91)}
.rgd .ln.bad{stroke:var(--d-bad,#c8382f)}
.rgd .ln.ok{stroke:var(--d-ok,#2f7a46)}
.rgd .grid{stroke:var(--d-line,#d9d5cb);stroke-width:1}
.rgd [data-k]{cursor:pointer}
.rgd [data-k]:focus{outline:none}
.rgd [data-k]:focus-visible>rect:first-of-type,.rgd [data-k].on>rect:first-of-type{stroke:var(--d-plum,#6a2c91);stroke-width:2.5}
@media (prefers-reduced-motion:reduce){.rgd .anim{display:none}}
@media print{.rgd .anim{display:none}}
"""

# --- text measurement ----------------------------------------------------------

_NARROW = set("iljtfrI.,:;'|!()[] ")
_WIDE = set("mwMWÖÄÜ@%")


def text_width(s: str, size: float, bold: bool = False) -> float:
    w = 0.0
    for ch in s:
        if ch in _NARROW:
            w += 0.30
        elif ch in _WIDE:
            w += 0.86
        elif ch.isupper():
            w += 0.66
        elif ch.isdigit():
            w += 0.56
        else:
            w += 0.53
    return w * size * (1.07 if bold else 1.0)


def wrap(s: str, width: float, size: float, bold: bool = False) -> list[str]:
    lines, cur = [], ""
    for word in s.split():
        cand = f"{cur} {word}".strip()
        if cur and text_width(cand, size, bold) > width:
            lines.append(cur)
            cur = word
        else:
            cur = cand
    if cur:
        lines.append(cur)
    return lines


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# --- arrow heads (one per line colour, context-stroke is not supported everywhere) ---

_MARKER_COLORS = {"arrow": "var(--d-arrow,#8a8f98)", "arrow-gold": "var(--d-gold,#e3a400)",
                  "arrow-plum": "var(--d-plum,#6a2c91)", "arrow-bad": "var(--d-bad,#c8382f)",
                  "arrow-ok": "var(--d-ok,#2f7a46)"}
_MARKERS = "".join(
    f'<marker id="__ID__{k}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" '
    f'orient="auto-start-reverse"><path d="M1.5 1.5L8.5 5L1.5 8.5" fill="none" stroke="{c}" '
    f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></marker>'
    for k, c in _MARKER_COLORS.items())


def _marker(cls: str) -> str:
    for c in ("gold", "plum", "bad", "ok"):
        if c in cls.split():
            return f"arrow-{c}"
    return "arrow"


# --- icons ---------------------------------------------------------------------

_icon_count = 0


def icon(name: str, x: float, y: float, size: float, color: str | None = None) -> str:
    """Embed an icon file as nested <svg>. Ids inside the icon get a unique
    prefix so several icons (and several diagrams) can share one page."""
    global _icon_count
    _icon_count += 1
    src = (ICONS / f"{name}.svg").read_text(encoding="utf-8")
    src = re.sub(r"<\?xml[^>]*>", "", src).strip()
    vb = re.search(r'viewBox="([^"]+)"', src).group(1)
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", src.strip(), flags=re.S)
    pre = f"i{_icon_count}"
    inner = re.sub(r'id="([^"]+)"', lambda m: f'id="__ID__{pre}{m.group(1)}"', inner)
    inner = re.sub(r"url\(#([^)]+)\)", lambda m: f"url(#__ID__{pre}{m.group(1)})", inner)
    inner = re.sub(r'href="#([^"]+)"', lambda m: f'href="#__ID__{pre}{m.group(1)}"', inner)
    fill = f' fill="{color}"' if color else ""
    return (f'<svg x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" viewBox="{vb}"'
            f'{fill} aria-hidden="true">{inner}</svg>')


# --- diagram -------------------------------------------------------------------

class Diagram:
    def __init__(self, name: str, width: int, height: int, title: str, desc: str):
        self.name, self.w, self.h = name, width, height
        self.title, self.desc = title, desc
        self.parts: list[str] = []

    def add(self, s: str) -> None:
        self.parts.append(s)

    # primitives ------------------------------------------------------------
    def rect(self, x, y, w, h, role="card", r=10, sw=1.2, dash=False, extra=""):
        fill, stroke, _, _ = ROLES[role]
        d = ' stroke-dasharray="6 5"' if dash else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}{extra}/>')

    def text(self, x, y, s, cls="s", color=None, anchor="start", weight=None, size=None):
        fill = f' fill="{color}"' if color else ""
        if not color and "ink" not in cls and "sub" not in cls:
            cls += " ink"
        wt = f' font-weight="{weight}"' if weight else ""
        sz = f' font-size="{size}"' if size else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}" '
                 f'dominant-baseline="central"{fill}{wt}{sz}>{esc(s)}</text>')

    def lines(self, x, y, rows, cls="s", color=None, anchor="start", lh=16):
        for i, s in enumerate(rows):
            self.text(x, y + i * lh, s, cls, color, anchor)

    def line(self, pts, cls="", arrow=True, start_arrow=False):
        d = "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts)
        mk = _marker(cls)
        me = f' marker-end="url(#__ID__{mk})"' if arrow else ""
        ms = f' marker-start="url(#__ID__{mk})"' if start_arrow else ""
        self.add(f'<path d="{d}" class="ln {cls}"{me}{ms}/>')

    def curve(self, d, cls="", arrow=True):
        me = f' marker-end="url(#__ID__{_marker(cls)})"' if arrow else ""
        self.add(f'<path d="{d}" class="ln {cls}"{me}/>')

    def circle(self, cx, cy, r, role="gold", sw=1.5):
        fill, stroke, _, _ = ROLES[role]
        self.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def pill(self, x, y, s, role="gold", anchor="start", size=11.5, solid=False):
        fill, stroke, ink, _ = ROLES[role]
        w = text_width(s, size, True) + 16
        h = size + 9
        x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
        if solid:
            fill, ink = stroke, "var(--d-on-solid,#ffffff)" if role != "gold" else "#1a1a1a"
        self.add(f'<rect x="{x0:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        self.add(f'<text x="{x0 + w / 2:.1f}" y="{y:.1f}" class="xs" font-weight="700" text-anchor="middle" '
                 f'dominant-baseline="central" fill="{ink}">{esc(s)}</text>')
        return w

    def icon(self, name, x, y, size, color=None):
        self.add(icon(name, x, y, size, color))

    # components ------------------------------------------------------------
    def node(self, x, y, w, h, title, sub=None, role="card", key=None, ic=None, ic_color=None,
             tip=None, r=10, align="left", sw=1.2, dash=False, title_size=14):
        """Box with optional icon, bold title and wrapped sub text. With key the
        box is clickable on the website and maps to item `key` of the legend."""
        _, _, ink, subc = ROLES[role]
        attrs = ""
        if key is not None:
            attrs = f' data-k="{key}" tabindex="0" role="button" aria-label="{esc(title)}"'
        self.add(f"<g{attrs}>")
        self.rect(x, y, w, h, role, r, sw=sw, dash=dash)
        if tip or key is not None:
            self.add(f"<title>{esc(tip or title)}</title>")
        pad = 14
        if align == "left":
            tx = x + pad
            if ic:
                isz = min(30, h - 16)
                self.icon(ic, x + pad, y + (h - isz) / 2, isz, ic_color)
                tx = x + pad + isz + 10
            avail = x + w - pad - tx
            tl = wrap(title, avail, title_size, True)
            sl = wrap(sub, avail, 12.5) if sub else []
            total = len(tl) * 17 + (len(sl) * 15.5 + 3 if sl else 0)
            cy = y + h / 2 - total / 2 + 8.5
            for i, s in enumerate(tl):
                self.text(tx, cy + i * 17, s, "t", ink, size=title_size if title_size != 14 else None)
            cy += len(tl) * 17 + 3 - 1
            for i, s in enumerate(sl):
                self.text(tx, cy + i * 15.5, s, "s", subc)
        else:  # centered, icon on top
            cx = x + w / 2
            top = y + 12
            if ic:
                isz = 30
                self.icon(ic, cx - isz / 2, top, isz, ic_color)
                top += isz + 8
            avail = w - 2 * pad
            tl = wrap(title, avail, title_size, True)
            sl = wrap(sub, avail, 12.5) if sub else []
            block = len(tl) * 17 + (len(sl) * 15.5 + 3 if sl else 0)
            rest = y + h - top
            cy = top + max(0, (rest - block) / 2) + 8
            for i, s in enumerate(tl):
                self.text(cx, cy + i * 17, s, "t", ink, "middle", size=title_size if title_size != 14 else None)
            cy += len(tl) * 17 + 2
            for i, s in enumerate(sl):
                self.text(cx, cy + i * 15.5, s, "s", subc, "middle")
        self.add("</g>")

    def zone(self, x, y, w, h, label, ic=None, role="zone", dash=True, r=16):
        self.rect(x, y, w, h, role, r, sw=1.2, dash=dash)
        tx = x + 16
        if ic:
            self.icon(ic, x + 14, y + 10, 22)
            tx = x + 44
        self.text(tx, y + 21, label, "h", "var(--d-sub,#5b616b)")

    def token(self, path_d, dur=6, behind=True):
        """Small dot that travels along a path (website only, off for reduced motion and print).
        Drawn behind the boxes, so it shows only between the stations."""
        self._tok = (f'<circle r="6" class="anim" fill="var(--d-gold,#e3a400)" stroke="var(--d-card,#ffffff)" '
                 f'stroke-width="2"><animateMotion dur="{dur}s" repeatCount="indefinite" '
                 f'path="{path_d}"/></circle>')
        if behind:
            self.parts.insert(0, self._tok)
        else:
            self.add(self._tok)

    # output ----------------------------------------------------------------
    def svg(self) -> str:
        body = "\n".join(self.parts)
        out = (
            f'<svg xmlns="http://www.w3.org/2000/svg" class="rgd" viewBox="0 0 {self.w} {self.h}" '
            f'width="{self.w}" height="{self.h}" role="img" aria-labelledby="__ID__t __ID__d">\n'
            f'<title id="__ID__t">{esc(self.title)}</title>\n<desc id="__ID__d">{esc(self.desc)}</desc>\n'
            f"<style>{STYLE}</style>\n"
            f"<defs>{_MARKERS}</defs>\n"
            f"{body}\n</svg>\n"
        )
        return out.replace("__ID__", f"{self.name}__")
