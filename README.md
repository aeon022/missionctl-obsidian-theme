# missionctl — an eye-friendly terminal theme for Obsidian

![missionctl dark and light](preview.png)

*Preview graphic (dark „Graphite“ left, light „Fog“ right).*

A calm, terminal-inspired theme based on the palette of [missionctl.sh](https://missionctl.sh) — toned down for long writing sessions.

- **Easy on the eyes:** no pure black, no pure white. Text contrast ~10:1 (dark) and ~11:1 (light) instead of the usual 16–17:1, still well above WCAG AA/AAA for body text. All accent colours ≥ 5:1.
- **Desaturated accents:** mint instead of neon green, muted red/amber/indigo/violet/pink — calm syntax highlighting and tags.
- **Typography:** your system UI font (SF Pro on macOS) for text, JetBrains Mono for headings, code, tabs and the status bar. No web fonts are loaded.
- **Terminal touches:** `>` before H1, `#` before H2, accent cursor, terminal-style callouts (`$ note`, `[ ] todo`, `! warning`), images slightly dimmed at night.

## Palette

| Role | Dark „Graphite“ | Light „Fog“ |
|---|---|---|
| Background | `#1a1b20` | `#f0f1f3` |
| Surfaces / sidebars | `#202227` | `#e6e8eb` |
| Code background | `#1e1f24` | `#e8eaed` |
| Borders | `#2c2f36` | `#d5d8dd` |
| Text | `#c5c9d0` | `#2f3238` |
| Muted text | `#8b929c` | `#575d68` |
| Faint text | `#6e747e` | `#7a7f88` |
| Accent | `#62b896` | `#2a6c5a` |
| Red · Orange · Amber | `#d98080` · `#d6956a` · `#d4a35e` | `#a23c3f` · `#924d1f` · `#835515` |
| Indigo · Violet · Pink | `#8f93db` · `#ab9fd8` · `#d38fb2` | `#4b50a6` · `#62509d` · `#94406a` |

## Install

- **Community themes** (once listed): *Settings → Appearance → Themes → Manage → „missionctl“*.
- **Manually:** copy `theme.css` and `manifest.json` into `<vault>/.obsidian/themes/missionctl/`, then choose it under *Settings → Appearance → Themes*.

Recommended: install **JetBrains Mono** (free) for headings and code; otherwise Menlo/monospace is used.

## Pairs well with

The [missionctl](https://missionctl.sh) command-line suite (tasks, calendar, mail, notes, posts …) and the companion plugin *missionctl for Obsidian* (in preparation).

---

## Deutsch

Ruhiges Terminal-Theme nach der Palette von missionctl.sh, für lange Schreibsitzungen gedämpft: kein Reinschwarz, kein Reinweiß, Textkontrast ~10:1 bzw. ~11:1, entsättigte Akzente, Systemschrift + JetBrains Mono, Callouts im Terminal-Stil. Installation: Ordner `missionctl` mit `theme.css` und `manifest.json` nach `<Vault>/.obsidian/themes/` kopieren.

## License

MIT © 2026 Gerwin Weiher
