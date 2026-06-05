#!/usr/bin/env python3
"""Derive Vercel Dimmed and Light themes from the canonical Dark theme.

Run from project root:
    python3 scripts/derive-themes.py
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DARK = ROOT / "themes" / "vercel-dark-color-theme.json"

# -----------------------------------------------------------------------------
# Color mapping: Dark hex -> Dimmed hex
# Dimmed = neutral gray surface (#171717) instead of pure black, slightly lifted.
# -----------------------------------------------------------------------------
DIMMED_MAP = {
    "#000000": "#171717",
    "#0a0a0a": "#1f1f1f",
    "#161616": "#242424",
    "#171717": "#1f1f1f",
    "#1a1a1a": "#262626",
    "#1f1f1f": "#262626",
    "#262626": "#333333",
    "#2e2e2e": "#3a3a3a",
    "#525252": "#6a6a6a",
    "#666666": "#7a7a7a",
    "#7a7a7a": "#8a8a8a",
    "#a1a1a1": "#9a9a9a",
    "#ededed": "#e4e4e4",
}

# -----------------------------------------------------------------------------
# Color mapping: Dark hex -> Light hex
# Light surface uses white background, dark text, muted brand accents.
# -----------------------------------------------------------------------------
LIGHT_MAP = {
    # surfaces
    "#000000": "#ffffff",
    "#0a0a0a": "#fafafa",
    "#161616": "#f5f5f5",
    "#171717": "#fafafa",
    "#1a1a1a": "#ededed",
    "#1f1f1f": "#ededed",
    "#262626": "#e5e5e5",
    "#2e2e2e": "#d4d4d4",
    # text/grays (invert luminance)
    "#525252": "#a1a1a1",
    "#666666": "#8f8f8f",
    "#7a7a7a": "#8f8f8f",
    "#a1a1a1": "#666666",
    "#ededed": "#171717",
    "#ffffff": "#000000",
    # brand accent overrides for light surfaces (better contrast)
    "#ff0080": "#bd2864",
    "#ff4ecd": "#bd2864",
    "#ff4d4f": "#e00000",
    "#ff6166": "#e00000",
    "#ff8589": "#e00000",
    "#f5a623": "#b25e09",
    "#52a8ff": "#0070f3",
    "#7cc1ff": "#0070f3",
    "#50e3c2": "#067a6e",
    "#79f1d6": "#067a6e",
    "#0cce6b": "#0a7d3a",
    "#62c073": "#0a7d3a",
    "#7ed98a": "#0a7d3a",
    "#7928ca": "#7928ca",
    "#a78bfa": "#7928ca",
    "#ff79e1": "#bd2864",
    "#ffc266": "#b25e09",
    "#ffffff_button": "#000000",  # placeholder; handled separately
}


def remap_string(s: str, mapping: dict) -> str:
    """Replace any color hex (including those with alpha suffix) using mapping."""
    if not isinstance(s, str) or not s.startswith("#"):
        return s
    base = s[:7].lower()
    suffix = s[7:]
    if base in mapping:
        return mapping[base] + suffix
    return s


def remap(obj, mapping):
    if isinstance(obj, dict):
        return {k: remap(v, mapping) for k, v in obj.items()}
    if isinstance(obj, list):
        return [remap(v, mapping) for v in obj]
    if isinstance(obj, str):
        return remap_string(obj, mapping)
    return obj


def derive(name: str, ui_theme: str, mapping: dict, overrides: dict = None) -> dict:
    with DARK.open() as f:
        theme = json.load(f)
    theme = remap(theme, mapping)
    theme["name"] = name
    theme["type"] = "light" if ui_theme == "vs" else "dark"
    if overrides:
        for section, kv in overrides.items():
            theme.setdefault(section, {}).update(kv)
    return theme


# OLED: collapse all near-black surface variations to pure #000000.
OLED_MAP = {
    "#0a0a0a": "#000000",
    "#161616": "#000000",
    "#171717": "#000000",
    "#1a1a1a": "#000000",
    "#1f1f1f": "#0a0a0a",
    "#262626": "#0f0f0f",
}

# Contrast (hc-black): boost text/borders to pure white, accent saturation up.
CONTRAST_MAP = {
    "#0a0a0a": "#000000",
    "#171717": "#000000",
    "#1a1a1a": "#000000",
    "#1f1f1f": "#1a1a1a",
    "#262626": "#262626",
    "#525252": "#a1a1a1",
    "#666666": "#cccccc",
    "#7a7a7a": "#cccccc",
    "#a1a1a1": "#ffffff",
    "#ededed": "#ffffff",
    "#a78bfa": "#c4b5fd",
}


def main():
    # Dimmed: just the surface mapping
    dimmed = derive("Vercel Dimmed", "vs-dark", DIMMED_MAP)
    # Tweak: button stays white-on-black for accent
    dimmed["colors"]["button.background"] = "#ffffff"
    dimmed["colors"]["button.foreground"] = "#000000"

    # OLED: pure black everywhere, no near-black gradients
    oled = derive("Vercel OLED", "vs-dark", OLED_MAP)
    oled["colors"]["editor.lineHighlightBackground"] = "#0a0a0a"
    oled["colors"]["editor.lineHighlightBorder"] = "#0a0a0a"

    # Contrast: high-contrast variant for accessibility (WCAG AAA leaning)
    contrast = derive("Vercel Contrast", "hc-black", CONTRAST_MAP, overrides={
        "colors": {
            "contrastBorder": "#6fc3df",
            "contrastActiveBorder": "#f38518",
            "focusBorder": "#f38518",
            "editor.foreground": "#ffffff",
            "editor.background": "#000000",
            "editor.selectionBackground": "#3a3a3a",
            "editorCursor.foreground": "#ffffff",
            "editorLineNumber.foreground": "#cccccc",
            "editorLineNumber.activeForeground": "#ffffff",
            "tab.activeForeground": "#ffffff",
            "tab.inactiveForeground": "#cccccc",
            "list.activeSelectionForeground": "#ffffff",
            "list.hoverForeground": "#ffffff",
            "menu.selectionForeground": "#ffffff",
        }
    })
    contrast["type"] = "hc"

    # Light: invert + accent recolor + button override (black on white)
    light = derive("Vercel Light", "vs", LIGHT_MAP, overrides={
        "colors": {
            "button.background": "#000000",
            "button.foreground": "#ffffff",
            "button.hoverBackground": "#171717",
            "editorCursor.foreground": "#000000",
            "tab.activeBorderTop": "#000000",
            "activityBar.activeBorder": "#000000",
            "panelTitle.activeBorder": "#000000",
            "tab.activeForeground": "#000000",
            "list.activeSelectionForeground": "#000000",
            "list.hoverForeground": "#000000",
            "list.focusForeground": "#000000",
            "menu.selectionForeground": "#000000",
            "breadcrumb.activeSelectionForeground": "#000000",
            "widget.shadow": "#0000001a",
            "scrollbar.shadow": "#00000000",
        }
    })

    out = {
        "vercel-dimmed-color-theme.json": dimmed,
        "vercel-light-color-theme.json": light,
        "vercel-oled-color-theme.json": oled,
        "vercel-contrast-color-theme.json": contrast,
    }
    for fn, data in out.items():
        path = ROOT / "themes" / fn
        with path.open("w") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            f.write("\n")
        print(f"  wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()