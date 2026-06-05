<div align="center">

# Vercel Theme

A minimal, high-contrast VSCode theme suite inspired by [Vercel](https://vercel.com)'s **Geist** design language.

**5 color variants** · **Matching file icon theme** · **Semantic highlighting** · **Bracket pair colors**

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

---

## 🖼️ Preview

<table>
  <tr>
    <td align="center"><img src="./images/preview-dark.png" alt="Vercel Dark" width="100%"/><br/><sub><b>Vercel Dark</b></sub></td>
  </tr>
  <tr>
    <td align="center"><img src="./images/preview-dimmed.png" alt="Vercel Dimmed" width="100%"/><br/><sub><b>Vercel Dimmed</b></sub></td>
  </tr>
  <tr>
    <td align="center"><img src="./images/preview-light.png" alt="Vercel Light" width="100%"/><br/><sub><b>Vercel Light</b></sub></td>
  </tr>
</table>

---

## ✨ Variants

| Variant | Background | Best for |
|---|---|---|
| 🖤 **Vercel Dark** | `#000000` pure black | High contrast, demos, screen recording |
| ⬜ **Vercel Light** | `#ffffff` pure white | Daytime, bright environments |
| 🌫️ **Vercel Dimmed** | `#171717` neutral gray | Long coding sessions, lower eye strain |
| 🕶️ **Vercel OLED** | `#000000` true black, no gradient | OLED displays, power saving |
| ♿ **Vercel Contrast** | `hc-black` accessible | WCAG AAA leaning, low-vision |

## 🎨 Design tokens (Dark baseline)

| Token       | Value     | Usage |
| ----------- | --------- | ----- |
| Background  | `#000000` | Editor surface |
| Foreground  | `#ededed` | Body text |
| Muted       | `#a1a1a1` | Secondary text |
| Border      | `#1f1f1f` | Separators |
| **Blue**    | `#0070f3` | Functions, decorators, accent |
| **Pink**    | `#ff0080` | Keywords, language tokens |
| **Purple**  | `#7928ca` | Types, classes, interfaces |
| **Cyan**    | `#50e3c2` | Strings, regex |
| **Amber**   | `#f5a623` | Numbers, constants, attributes |

## 🆕 What's enhanced (v0.2)

- ✅ **Semantic Token Colors** — TS/Rust/Python parameters become italic gray, types bold, async/static italic
- ✅ **Bracket Pair Colorization** — 6 distinct hues + active-pair guides
- ✅ **Sticky Scroll, Inlay Hints, Ghost Text** — fully themed
- ✅ **Minimap & Overview Ruler** — git/error/warning markers
- ✅ **Diff Editor** — soft inserted/removed line backgrounds
- ✅ **2 new variants** — OLED & Contrast
- ✅ **File Icon Theme** — 43 file types + 87 extensions + 58 special filenames

## 🖼️ File Icon Theme

Activate via `Ctrl/Cmd + Shift + P` → **File Icon Theme** → select **Vercel Icons**.

Covers JS/TS/Vue/Svelte/React, Python/Rust/Go/Ruby/Java/PHP/C-family, JSON/YAML/TOML/XML, Markdown/CSV, shell/Docker/env/git/lock files, images/video/audio/fonts/archives, plus framework configs (`next.config.*`, `vite.config.*`, `tailwind.config.*`, `tsconfig.*`…).

## 🔤 Recommended pairing: Geist Mono

For the most authentic experience, use [**Geist Mono**](https://vercel.com/font) by Vercel:

```jsonc
// settings.json
{
  "editor.fontFamily": "'Geist Mono', 'JetBrains Mono', 'SF Mono', Menlo, monospace",
  "editor.fontLigatures": true,
  "editor.fontSize": 14,
  "editor.lineHeight": 1.6,
  "editor.fontWeight": "450",
  "editor.cursorSmoothCaretAnimation": "on",
  "editor.smoothScrolling": true,
  "editor.stickyScroll.enabled": true,
  "editor.guides.bracketPairs": "active",
  "editor.bracketPairColorization.enabled": true,
  "editor.inlayHints.enabled": "onUnlessPressed",
  "workbench.colorTheme": "Vercel Dark",
  "workbench.iconTheme": "vercel-icons"
}
```

## 🔧 Local development

```bash
git clone <repo> && cd vercel-theme
code .
# Press F5 to launch Extension Development Host
# Then Ctrl/Cmd+K Ctrl/Cmd+T → choose a Vercel theme
```

To regenerate derived themes (Light/Dimmed/OLED/Contrast) from the canonical Dark:
```bash
python3 scripts/derive-themes.py
```

To regenerate file icons:
```bash
python3 scripts/build-file-icons.py
```

## 📦 Packaging

```bash
npm install -g @vscode/vsce
vsce package
# → vercel-theme-X.Y.Z.vsix
```

Install locally:
```bash
code --install-extension vercel-theme-X.Y.Z.vsix
```

## 🚀 Publishing

Update `publisher` in `package.json`, then:

```bash
vsce login <publisher>
vsce publish
```

Or use the GitHub Actions workflow — push a tag `vX.Y.Z` and it will automatically:
1. Validate JSON
2. Package VSIX
3. Create GitHub Release
4. Publish to VS Marketplace (if `VSCE_PAT` secret is set)
5. Publish to Open VSX (if `OVSX_PAT` secret is set)

## 📜 License

MIT © Vercel Theme Contributors

> *Not affiliated with Vercel Inc. "Geist" is a trademark of Vercel, used here for design-language attribution only.*