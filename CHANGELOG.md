# Changelog

All notable changes to the **Vercel Theme** extension will be documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0](https://github.com/Ryan-owo/vercel-theme-vscode/compare/v0.2.0...v0.3.0) (2026-06-05)


### ✨ Features

* initial release of Vercel Theme (dark/light/dimmed) ([501f5e2](https://github.com/Ryan-owo/vercel-theme-vscode/commit/501f5e204283507d1dc10b31bbe04268dd75a9a6))
* v0.2.0 - icon theme, OLED/Contrast variants, semantic tokens, CI ([93dd209](https://github.com/Ryan-owo/vercel-theme-vscode/commit/93dd2099f4ca409797b5b737985b76690aa5304c))

## [0.2.0] - 2026-06-05

### Added
- 🆕 **Vercel OLED** variant — true black (`#000000`) with no near-black gradients, optimized for OLED displays.
- 🆕 **Vercel Contrast** variant — `hc-black` based, WCAG AAA leaning, accessibility-focused.
- 🆕 **Vercel Icons** file icon theme — 43 file types, 87 extensions, 58 special filenames covering JS/TS/Vue/Svelte/Python/Rust/Go/Java/C-family, JSON/YAML/TOML, Docker/git/lock files, framework configs (Next.js/Vite/Tailwind/tsconfig), and media/font/archive types.
- **Semantic token colors** — italic gray parameters, bold purple types, italic async/static modifiers, struck-through deprecated symbols.
- **Bracket pair colorization** — 6 distinct hues plus active-pair guides.
- **Sticky scroll, inlay hints, ghost text** — fully themed.
- **Minimap, overview ruler, git gutter** — markers for added / modified / deleted / errors / warnings.
- **Diff editor** — soft inserted/removed line backgrounds.
- **English + Simplified Chinese READMEs** with inline preview SVGs.
- **Live preview website** under `docs/` powered by Shiki + theme JSON.
- **Build scripts** under `scripts/` for deriving themes, generating file icons, building previews, and WCAG contrast verification.
- **CI workflow** validates JSON syntax, contrast ratios, icon presence, SVG well-formedness, and dry-runs `vsce package` on every PR.
- **release-please workflow** for conventional-commits-driven version bumps and changelog generation.
- **GitHub Pages workflow** auto-deploys the live preview site.

### Changed
- Refined dark/light/dimmed palettes for better readability (line numbers, comments).
- Reorganized token colors with explicit interface, decorator, parameter, modifier scopes.
- Tab/active-line/bracket-match colors aligned across all variants.

## [0.1.0] - 2026-06-05

### Added
- Initial release with three theme variants: **Vercel Dark**, **Vercel Light**, **Vercel Dimmed**.
- Full UI workbench coloring and 16 ANSI terminal colors per variant.
- Token colors covering JS/TS, JSON, HTML, CSS/SCSS, Markdown, Git decorations, decorators, regex.
- Semantic highlighting enabled.
- VSCode launch configuration for one-key (F5) Extension Development Host preview.
