#!/usr/bin/env python3
"""Render code-preview SVGs for the README and Marketplace gallery.

Outputs to images/preview-<variant>.svg
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

# Color palettes per variant: (bg, fg, muted, kw, fn, str, num, type, comment, panel, border)
PALETTES = {
    "dark": {
        "bg": "#000000", "panel": "#0a0a0a", "border": "#1f1f1f",
        "fg": "#ededed", "muted": "#666666", "comment": "#666666",
        "kw": "#ff0080", "fn": "#52a8ff", "str": "#50e3c2",
        "num": "#f5a623", "type": "#7928ca", "param": "#a1a1a1",
        "tab": "#ffffff",
    },
    "light": {
        "bg": "#ffffff", "panel": "#fafafa", "border": "#ededed",
        "fg": "#171717", "muted": "#8f8f8f", "comment": "#a1a1a1",
        "kw": "#bd2864", "fn": "#0070f3", "str": "#067a6e",
        "num": "#b25e09", "type": "#7928ca", "param": "#666666",
        "tab": "#000000",
    },
    "dimmed": {
        "bg": "#171717", "panel": "#1f1f1f", "border": "#262626",
        "fg": "#e4e4e4", "muted": "#7a7a7a", "comment": "#7a7a7a",
        "kw": "#ff4ecd", "fn": "#52a8ff", "str": "#50e3c2",
        "num": "#f5a623", "type": "#a78bfa", "param": "#9a9a9a",
        "tab": "#ffffff",
    },
}

# Code sample with span tagging (token, text)
CODE = [
    [("kw", "import"), ("fg", " { "), ("type", "NextRequest"), ("fg", ", "), ("type", "NextResponse"), ("fg", " } "), ("kw", "from"), ("str", " 'next/server'")],
    [],
    [("comment", "// Edge runtime - low-latency at the edge")],
    [("kw", "export"), ("kw", " const"), ("fg", " "), ("fn", "config"), ("fg", " = { "), ("fn", "runtime"), ("fg", ": "), ("str", "'edge'"), ("fg", " }")],
    [],
    [("kw", "export"), ("kw", " async"), ("kw", " function"), ("fg", " "), ("fn", "GET"), ("fg", "("), ("param", "req"), ("fg", ": "), ("type", "NextRequest"), ("fg", ") {")],
    [("fg", "    "), ("kw", "const"), ("fg", " "), ("fn", "url"), ("fg", " = "), ("kw", "new"), ("fg", " "), ("type", "URL"), ("fg", "("), ("param", "req"), ("fg", "."), ("fn", "url"), ("fg", ")")],
    [("fg", "    "), ("kw", "const"), ("fg", " "), ("fn", "name"), ("fg", " = "), ("param", "url"), ("fg", "."), ("fn", "searchParams"), ("fg", "."), ("fn", "get"), ("fg", "("), ("str", "'name'"), ("fg", ") "), ("kw", "??"), ("str", " 'world'")],
    [],
    [("fg", "    "), ("kw", "return"), ("fg", " "), ("type", "NextResponse"), ("fg", "."), ("fn", "json"), ("fg", "({")],
    [("fg", "        "), ("fn", "greeting"), ("fg", ": "), ("str", "`Hello, ${"), ("param", "name"), ("str", "}!`"), ("fg", ",")],
    [("fg", "        "), ("fn", "timestamp"), ("fg", ": "), ("type", "Date"), ("fg", "."), ("fn", "now"), ("fg", "()"), ("fg", ",")],
    [("fg", "        "), ("fn", "status"), ("fg", ": "), ("num", "200")],
    [("fg", "    })")],
    [("fg", "}")],
]


def render(variant: str) -> str:
    p = PALETTES[variant]
    width, height = 880, 520
    line_height = 22
    base_x = 64
    base_y = 110
    title = f"Vercel {variant.capitalize()}"

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="\'Geist Mono\', ui-monospace, SF Mono, Menlo, monospace">',
        f'<rect width="{width}" height="{height}" fill="{p["bg"]}"/>',
        # title bar
        f'<rect x="0" y="0" width="{width}" height="40" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1"/>',
        # window dots
        '<circle cx="20" cy="20" r="6" fill="#ff5f56"/>',
        '<circle cx="40" cy="20" r="6" fill="#ffbd2e"/>',
        '<circle cx="60" cy="20" r="6" fill="#27c93f"/>',
        f'<text x="{width//2}" y="25" font-size="12" fill="{p["muted"]}" text-anchor="middle">api/hello/route.ts — {title}</text>',
        # tab strip
        f'<rect x="0" y="40" width="{width}" height="32" fill="{p["panel"]}"/>',
        f'<rect x="20" y="42" width="180" height="30" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1"/>',
        f'<rect x="20" y="42" width="180" height="2" fill="{p["tab"]}"/>',
        f'<text x="40" y="62" font-size="12" fill="{p["fg"]}">route.ts</text>',
        # gutter line numbers
    ]

    # Lines
    for i, line in enumerate(CODE):
        y = base_y + i * line_height
        # line number
        parts.append(f'<text x="36" y="{y}" font-size="13" fill="{p["muted"]}" text-anchor="end">{i + 1}</text>')
        x = base_x
        for token, text in line:
            color = p.get(token, p["fg"])
            italic = ' font-style="italic"' if token in ("comment", "param") else ""
            bold = ' font-weight="700"' if token == "type" else ""
            # XML-escape
            esc = (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
            parts.append(f'<text x="{x}" y="{y}" font-size="13" fill="{color}"{italic}{bold} xml:space="preserve">{esc}</text>')
            x += len(text) * 7.6  # approx monospace advance

    # status bar
    parts.append(f'<rect x="0" y="{height - 24}" width="{width}" height="24" fill="{p["bg"]}" stroke="{p["border"]}" stroke-width="1"/>')
    parts.append(f'<text x="20" y="{height - 8}" font-size="11" fill="{p["muted"]}">main ✓</text>')
    parts.append(f'<text x="120" y="{height - 8}" font-size="11" fill="{p["muted"]}">TypeScript</text>')
    parts.append(f'<text x="220" y="{height - 8}" font-size="11" fill="{p["muted"]}">UTF-8</text>')
    parts.append(f'<text x="{width - 120}" y="{height - 8}" font-size="11" fill="{p["fn"]}">⚡ {title}</text>')

    parts.append('</svg>')
    return "\n".join(parts)


def main():
    for variant in PALETTES:
        svg = render(variant)
        out = OUT / f"preview-{variant}.svg"
        out.write_text(svg)
        print(f"  wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
