# Vercel Theme

A minimal, high-contrast VSCode color theme inspired by [Vercel](https://vercel.com)'s Geist design language.

## Variants

- **Vercel Dark** — Pure black (`#000`) background, white foreground, Geist gray scale, with Vercel brand accent gradient hues (`#ff0080` magenta, `#7928ca` purple, `#0070f3` blue, `#50e3c2` cyan).
- **Vercel Light** — Pure white (`#fff`) background with neutral grays and muted brand accents tuned for readability on light surfaces.
- **Vercel Dimmed** — Neutral gray (`#171717`) background, softer on the eyes for long coding sessions while keeping the same accent palette.

## Design tokens

| Token       | Dark      | Light     |
| ----------- | --------- | --------- |
| Background  | `#000000` | `#ffffff` |
| Foreground  | `#ededed` | `#171717` |
| Muted       | `#a1a1a1` | `#666666` |
| Border      | `#1f1f1f` | `#ededed` |
| Accent Blue | `#0070f3` | `#0070f3` |
| Pink        | `#ff0080` | `#bd2864` |
| Purple      | `#7928ca` | `#7928ca` |
| Cyan        | `#50e3c2` | `#067a6e` |

## Local development

1. Open this folder in VSCode.
2. Press `F5` to launch an Extension Development Host.
3. In the new window: `Ctrl/Cmd + K` then `Ctrl/Cmd + T` → choose **Vercel Dark** or **Vercel Light**.

## Packaging

```bash
npm install -g @vscode/vsce
vsce package
```

The generated `.vsix` can be installed via **Extensions → … → Install from VSIX**.

## Publishing

Update the `publisher` field in `package.json`, then:

```bash
vsce login <publisher>
vsce publish
```

## License

MIT