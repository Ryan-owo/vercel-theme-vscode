#!/usr/bin/env python3
"""WCAG contrast ratio checker for Vercel Theme variants.

For each non-hc theme, asserts that critical (background, foreground) pairs
meet WCAG AA (>=4.5:1 for normal text, >=3:1 for large text/UI).

Exits with code 1 on failure.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = ROOT / "themes"


def hex_to_rgb(s: str):
    s = s.lstrip("#")[:6]
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def relative_luminance(rgb):
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(c1: str, c2: str) -> float:
    l1 = relative_luminance(hex_to_rgb(c1))
    l2 = relative_luminance(hex_to_rgb(c2))
    light, dark = max(l1, l2), min(l1, l2)
    return (light + 0.05) / (dark + 0.05)


# Pairs to check: (fg key, bg key, label, min_ratio)
CHECKS = [
    ("editor.foreground", "editor.background", "Editor body text", 4.5),
    ("editorLineNumber.activeForeground", "editor.background", "Active line number", 4.5),
    ("activityBar.foreground", "activityBar.background", "Activity bar icons", 3.0),
    ("statusBar.foreground", "statusBar.background", "Status bar text", 3.0),
    ("tab.activeForeground", "tab.activeBackground", "Active tab", 4.5),
    ("sideBar.foreground", "sideBar.background", "Sidebar text", 4.5),
]


def main():
    failures = []
    for path in sorted(THEMES.glob("*.json")):
        theme = json.loads(path.read_text())
        # Skip hc-black (it has its own contrast guarantees by spec)
        if theme.get("type") == "hc":
            print(f"[skip] {path.name} (hc theme)")
            continue
        colors = theme.get("colors", {})
        print(f"\n[{theme.get('name')}]")
        for fg_key, bg_key, label, threshold in CHECKS:
            fg = colors.get(fg_key)
            bg = colors.get(bg_key)
            if not fg or not bg:
                continue
            ratio = contrast(fg, bg)
            status = "OK " if ratio >= threshold else "FAIL"
            print(f"  [{status}] {label}: {fg} on {bg} = {ratio:.2f} (need {threshold})")
            if ratio < threshold:
                failures.append((path.name, label, ratio, threshold))

    if failures:
        print(f"\n{len(failures)} contrast failure(s):")
        for f in failures:
            print(f"  - {f[0]}: {f[1]} = {f[2]:.2f} < {f[3]}")
        sys.exit(1)
    print("\nAll contrast checks passed.")


if __name__ == "__main__":
    main()
