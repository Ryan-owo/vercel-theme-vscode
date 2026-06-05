<div align="center">

# Vercel Theme

灵感来自 [Vercel](https://vercel.com) **Geist** 设计语言的极简高对比 VSCode 主题套件。

**5 种配色变体** · **配套文件图标主题** · **语义高亮** · **括号配对色**

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

---

## 🖼️ 预览

<table>
<tr><td align="center"><img src="./images/preview-dark.png" alt="Vercel Dark" width="100%"/><br/><sub><b>Vercel Dark</b></sub></td></tr>
<tr><td align="center"><img src="./images/preview-dimmed.png" alt="Vercel Dimmed" width="100%"/><br/><sub><b>Vercel Dimmed</b></sub></td></tr>
<tr><td align="center"><img src="./images/preview-light.png" alt="Vercel Light" width="100%"/><br/><sub><b>Vercel Light</b></sub></td></tr>
</table>

---

## ✨ 5 个变体

| 变体 | 背景 | 适用场景 |
|---|---|---|
| 🖤 **Vercel Dark** | `#000000` 纯黑 | 高对比、演示、录屏 |
| ⬜ **Vercel Light** | `#ffffff` 纯白 | 白天/强光环境 |
| 🌫️ **Vercel Dimmed** | `#171717` 中性灰 | 长时间编码，护眼 |
| 🕶️ **Vercel OLED** | `#000000` 真黑无渐变 | OLED 屏幕、省电 |
| ♿ **Vercel Contrast** | `hc-black` 高对比 | 无障碍 (WCAG AAA)、低视力 |

## 🎨 设计 Token（以 Dark 为基准）

| Token       | 取值      | 用途 |
| ----------- | --------- | ---- |
| 背景        | `#000000` | 编辑器主背景 |
| 前景        | `#ededed` | 主体文本 |
| 次级文本    | `#a1a1a1` | 辅助信息 |
| 边框        | `#1f1f1f` | 分隔线 |
| **蓝色**    | `#0070f3` | 函数、装饰器、强调 |
| **粉色**    | `#ff0080` | 关键字、语言保留字 |
| **紫色**    | `#7928ca` | 类型、类、接口 |
| **青色**    | `#50e3c2` | 字符串、正则 |
| **琥珀**    | `#f5a623` | 数字、常量、属性 |

## 🆕 v0.2 增强

- ✅ **语义高亮 Token 配色** — TS/Rust/Python 参数变成斜体灰、类型粗体、async/static 斜体
- ✅ **括号配对着色** — 6 种色相 + 当前对引导线高亮
- ✅ **Sticky Scroll、Inlay Hints、Ghost Text** 全部上色
- ✅ **小地图 & 概览标尺** — Git/error/warning 标记
- ✅ **Diff Editor** — 柔和的新增/删除行背景
- ✅ **2 个新变体** — OLED 与 Contrast
- ✅ **文件图标主题** — 43 种文件类型 + 87 种扩展名 + 58 种特殊文件名

## 🖼️ 文件图标主题

`Ctrl/Cmd + Shift + P` → **File Icon Theme** → 选择 **Vercel Icons**。

覆盖：JS/TS/Vue/Svelte/React、Python/Rust/Go/Ruby/Java/PHP/C 系列、JSON/YAML/TOML/XML、Markdown/CSV、shell/Docker/env/git/lock 文件、图片/视频/音频/字体/压缩包，以及框架配置（`next.config.*`、`vite.config.*`、`tailwind.config.*`、`tsconfig.*`…）。

## 🔤 推荐字体：Geist Mono

为获得最完整的 Vercel 体验，推荐配合 [**Geist Mono**](https://vercel.com/font)：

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

## 🔧 本地开发

```bash
git clone <仓库地址> && cd vercel-theme
code .
# 按 F5 启动扩展开发宿主
# 然后 Ctrl/Cmd+K Ctrl/Cmd+T 选择 Vercel 主题
```

从 Dark 派生 Light/Dimmed/OLED/Contrast：
```bash
python3 scripts/derive-themes.py
```

重新生成文件图标：
```bash
python3 scripts/build-file-icons.py
```

## 📦 打包

```bash
npm install -g @vscode/vsce
vsce package
```

本地安装：
```bash
code --install-extension vercel-theme-X.Y.Z.vsix
```

## 🚀 发布

修改 `package.json` 中的 `publisher` 字段，然后：

```bash
vsce login <publisher>
vsce publish
```

或推送 `vX.Y.Z` 标签到 GitHub，由 Actions 自动完成：JSON 校验 → 打包 → 创建 Release → 发布到 VS Marketplace 与 Open VSX。

## 📜 协议

MIT © Vercel Theme Contributors

> *本项目与 Vercel Inc. 无官方关联。"Geist" 是 Vercel 的商标，此处仅用于设计语言归属说明。*
