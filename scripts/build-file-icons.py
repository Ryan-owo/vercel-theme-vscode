#!/usr/bin/env python3
"""Generate Vercel File Icon Theme: SVG icons + mapping JSON.

Design language:
  - 24x24 viewbox, geometric, monochrome accent on neutral base
  - Two variants: light surface (#f5f5f5 paper) and dark surface (#1f1f1f paper)
  - Accent color encodes the file type "family" (web/cfg/data/doc/lang)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS_DIR = ROOT / "fileicons" / "icons"
MAP_FILE = ROOT / "fileicons" / "vercel-icon-theme.json"

# accent color per family (Geist palette)
FAM = {
    "lang_js":   "#f5a623",   # JS family - amber
    "lang_ts":   "#52a8ff",   # TS family - blue
    "lang_py":   "#0070f3",   # Python - blue
    "lang_rs":   "#ff6166",   # Rust - red-orange
    "lang_go":   "#50e3c2",   # Go - cyan
    "lang_rb":   "#ff4d4f",
    "lang_java": "#ff8589",
    "lang_php":  "#a78bfa",
    "lang_c":    "#a78bfa",
    "web_html":  "#ff4ecd",
    "web_css":   "#52a8ff",
    "web_vue":   "#62c073",
    "web_react": "#52a8ff",
    "web_svelte":"#ff6166",
    "data_json": "#f5a623",
    "data_yaml": "#a1a1a1",
    "data_xml":  "#a78bfa",
    "data_md":   "#50e3c2",
    "data_csv":  "#62c073",
    "img":       "#ff4ecd",
    "video":     "#ff0080",
    "audio":     "#7928ca",
    "font":      "#a78bfa",
    "archive":   "#a1a1a1",
    "binary":    "#7a7a7a",
    "shell":     "#62c073",
    "git":       "#ff4d4f",
    "lock":      "#a1a1a1",
    "config":    "#a1a1a1",
    "docker":    "#52a8ff",
    "node":      "#62c073",
    "default":   "#ededed",
    "folder":    "#7a7a7a",
}

# Generic "document" SVG with a colored corner fold + label letters
def make_doc_svg(label: str, accent: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none">
  <path d="M5 2h9l5 5v13a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2z" fill="#1f1f1f" stroke="#3a3a3a" stroke-width="0.6"/>
  <path d="M14 2v5h5" fill="{accent}" opacity="0.85"/>
  <text x="12" y="17" font-family="Inter, system-ui, sans-serif" font-size="6.5" font-weight="700" text-anchor="middle" fill="{accent}">{label}</text>
</svg>'''

# Folder SVG
def make_folder_svg(open_state: bool, accent: str) -> str:
    if open_state:
        body = '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v1H3V7z" fill="{0}"/><path d="M3 9h18l-2 9a2 2 0 0 1-2 1.7H5a2 2 0 0 1-2-1.7L3 9z" fill="#1f1f1f" stroke="{0}" stroke-width="0.5"/>'.format(accent)
    else:
        body = f'<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7z" fill="#1f1f1f" stroke="{accent}" stroke-width="0.8"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none">{body}</svg>'

# (icon_id, label, family)
FILES = [
    # JS family
    ("javascript", "JS",  "lang_js"),
    ("jsx",        "JSX", "lang_js"),
    ("typescript", "TS",  "lang_ts"),
    ("tsx",        "TSX", "lang_ts"),
    # Web
    ("html",       "<>",  "web_html"),
    ("css",        "CSS", "web_css"),
    ("scss",       "SCSS","web_css"),
    ("less",       "LESS","web_css"),
    ("vue",        "V",   "web_vue"),
    ("svelte",     "S",   "web_svelte"),
    ("react",      "R",   "web_react"),
    # Backend langs
    ("python",     "PY",  "lang_py"),
    ("rust",       "RS",  "lang_rs"),
    ("go",         "GO",  "lang_go"),
    ("ruby",       "RB",  "lang_rb"),
    ("java",       "JV",  "lang_java"),
    ("kotlin",     "KT",  "lang_java"),
    ("php",        "PHP", "lang_php"),
    ("c",          "C",   "lang_c"),
    ("cpp",        "C++", "lang_c"),
    ("csharp",     "C#",  "lang_c"),
    ("swift",      "SW",  "lang_rs"),
    # Data / docs
    ("json",       "{}",  "data_json"),
    ("yaml",       "YML", "data_yaml"),
    ("toml",       "TML", "data_yaml"),
    ("xml",        "XML", "data_xml"),
    ("markdown",   "MD",  "data_md"),
    ("csv",        "CSV", "data_csv"),
    # Shell/config
    ("shell",      "SH",  "shell"),
    ("dockerfile", "DKR", "docker"),
    ("env",        "ENV", "config"),
    ("ini",        "INI", "config"),
    ("config",     "CFG", "config"),
    ("git",        "GIT", "git"),
    ("lock",       "LCK", "lock"),
    ("nodejs",     "NPM", "node"),
    # Misc
    ("image",      "IMG", "img"),
    ("video",      "VID", "video"),
    ("audio",      "AUD", "audio"),
    ("font",       "FNT", "font"),
    ("archive",    "ZIP", "archive"),
    ("binary",     "BIN", "binary"),
    ("default",    "•",   "default"),
]

# Mapping: extension -> icon_id
EXT = {
    "js": "javascript", "mjs": "javascript", "cjs": "javascript",
    "jsx": "jsx",
    "ts": "typescript", "mts": "typescript", "cts": "typescript",
    "tsx": "tsx",
    "html": "html", "htm": "html",
    "css": "css", "scss": "scss", "sass": "scss", "less": "less", "stylus": "less", "styl": "less",
    "vue": "vue", "svelte": "svelte",
    "py": "python", "pyi": "python", "ipynb": "python",
    "rs": "rust",
    "go": "go", "mod": "go", "sum": "go",
    "rb": "ruby", "gemspec": "ruby",
    "java": "java", "kt": "kotlin", "kts": "kotlin",
    "php": "php",
    "c": "c", "h": "c",
    "cpp": "cpp", "cc": "cpp", "cxx": "cpp", "hpp": "cpp",
    "cs": "csharp",
    "swift": "swift",
    "json": "json", "json5": "json", "jsonc": "json",
    "yaml": "yaml", "yml": "yaml",
    "toml": "toml",
    "xml": "xml", "svg": "xml",
    "md": "markdown", "mdx": "markdown",
    "csv": "csv", "tsv": "csv",
    "sh": "shell", "bash": "shell", "zsh": "shell", "fish": "shell",
    "env": "env",
    "ini": "ini", "cfg": "ini", "conf": "config",
    "png": "image", "jpg": "image", "jpeg": "image", "gif": "image", "webp": "image", "ico": "image", "bmp": "image",
    "mp4": "video", "mov": "video", "webm": "video", "mkv": "video",
    "mp3": "audio", "wav": "audio", "flac": "audio", "ogg": "audio",
    "ttf": "font", "otf": "font", "woff": "font", "woff2": "font",
    "zip": "archive", "tar": "archive", "gz": "archive", "rar": "archive", "7z": "archive",
    "exe": "binary", "dll": "binary", "so": "binary", "dylib": "binary",
}

# Mapping: filename -> icon_id
FILENAMES = {
    "package.json": "nodejs",
    "package-lock.json": "lock",
    "yarn.lock": "lock",
    "pnpm-lock.yaml": "lock",
    "bun.lockb": "lock",
    "tsconfig.json": "typescript",
    "tsconfig.base.json": "typescript",
    "tsconfig.build.json": "typescript",
    "jsconfig.json": "javascript",
    "next.config.js": "javascript",
    "next.config.mjs": "javascript",
    "next.config.ts": "typescript",
    "vite.config.js": "javascript",
    "vite.config.ts": "typescript",
    "vue.config.js": "javascript",
    "svelte.config.js": "javascript",
    "tailwind.config.js": "javascript",
    "tailwind.config.ts": "typescript",
    "postcss.config.js": "javascript",
    "babel.config.js": "javascript",
    "rollup.config.js": "javascript",
    "webpack.config.js": "javascript",
    "esbuild.config.js": "javascript",
    "jest.config.js": "javascript",
    "vitest.config.ts": "typescript",
    "playwright.config.ts": "typescript",
    "eslint.config.js": "javascript",
    ".eslintrc": "config",
    ".eslintrc.json": "config",
    ".eslintrc.js": "javascript",
    ".prettierrc": "config",
    ".prettierrc.json": "config",
    ".editorconfig": "config",
    ".gitignore": "git",
    ".gitattributes": "git",
    ".gitmodules": "git",
    ".env": "env",
    ".env.local": "env",
    ".env.production": "env",
    ".env.development": "env",
    "Dockerfile": "dockerfile",
    "docker-compose.yml": "dockerfile",
    "docker-compose.yaml": "dockerfile",
    ".dockerignore": "dockerfile",
    "Makefile": "config",
    "Cargo.toml": "rust",
    "Cargo.lock": "lock",
    "go.mod": "go",
    "go.sum": "go",
    "Gemfile": "ruby",
    "Gemfile.lock": "lock",
    "requirements.txt": "python",
    "Pipfile": "python",
    "pyproject.toml": "python",
    "setup.py": "python",
    "README.md": "markdown",
    "CHANGELOG.md": "markdown",
    "LICENSE": "default",
}


def main():
    ICONS_DIR.mkdir(parents=True, exist_ok=True)

    # write SVG files
    for icon_id, label, family in FILES:
        svg = make_doc_svg(label, FAM[family])
        (ICONS_DIR / f"{icon_id}.svg").write_text(svg)

    # folder icons (light + dark variants)
    (ICONS_DIR / "folder.svg").write_text(make_folder_svg(False, FAM["folder"]))
    (ICONS_DIR / "folder-open.svg").write_text(make_folder_svg(True, FAM["folder"]))
    (ICONS_DIR / "root-folder.svg").write_text(make_folder_svg(False, "#ededed"))
    (ICONS_DIR / "root-folder-open.svg").write_text(make_folder_svg(True, "#ededed"))

    # build mapping JSON
    icon_defs = {}
    for icon_id, _label, _fam in FILES:
        icon_defs[icon_id] = {"iconPath": f"./icons/{icon_id}.svg"}
    icon_defs["folder"] = {"iconPath": "./icons/folder.svg"}
    icon_defs["folder-open"] = {"iconPath": "./icons/folder-open.svg"}
    icon_defs["root-folder"] = {"iconPath": "./icons/root-folder.svg"}
    icon_defs["root-folder-open"] = {"iconPath": "./icons/root-folder-open.svg"}

    theme = {
        "iconDefinitions": icon_defs,
        "folder": "folder",
        "folderExpanded": "folder-open",
        "rootFolder": "root-folder",
        "rootFolderExpanded": "root-folder-open",
        "file": "default",
        "fileExtensions": EXT,
        "fileNames": FILENAMES,
        "languageIds": {
            "javascript": "javascript",
            "javascriptreact": "jsx",
            "typescript": "typescript",
            "typescriptreact": "tsx",
            "html": "html",
            "css": "css",
            "scss": "scss",
            "less": "less",
            "vue": "vue",
            "svelte": "svelte",
            "python": "python",
            "rust": "rust",
            "go": "go",
            "ruby": "ruby",
            "java": "java",
            "kotlin": "kotlin",
            "php": "php",
            "c": "c",
            "cpp": "cpp",
            "csharp": "csharp",
            "swift": "swift",
            "json": "json",
            "jsonc": "json",
            "yaml": "yaml",
            "toml": "toml",
            "xml": "xml",
            "markdown": "markdown",
            "shellscript": "shell",
            "dockerfile": "dockerfile",
            "ini": "ini",
        },
        "hidesExplorerArrows": False
    }

    MAP_FILE.write_text(json.dumps(theme, indent=4, ensure_ascii=False) + "\n")
    print(f"  generated {len(FILES)} icons + {len(EXT)} ext + {len(FILENAMES)} filenames")
    print(f"  wrote {MAP_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
