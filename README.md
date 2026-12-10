# missionctl — an eye-friendly terminal theme for Obsidian

![missionctl dark and light](preview.png)

*Preview graphic (dark „Graphite“ left, light „Fog“ right).*

A calm, terminal-inspired theme based on the palette of [missionctl.sh](https://missionctl.sh) — toned down for long writing sessions.

- **Easy on the eyes:** no pure black, no pure white. Text contrast ~10:1 (dark) and ~11:1 (light) instead of the usual 16–17:1, still well above WCAG AA/AAA for body text. All accent colours ≥ 5:1.
- **Desaturated accents:** mint instead of neon green, muted red/amber/indigo/violet/pink — calm syntax highlighting and tags.
- **Typography:** your system UI font (SF Pro on macOS) for text, JetBrains Mono for headings, code, tabs and the status bar. No web fonts are loaded.
- **Terminal touches:** `>` before H1, `#` before H2, accent cursor, terminal-style callouts (`$ note`, `[ ] todo`, `! warning`), images slightly dimmed at night.

## Colour schemes

25 schemes, each light and dark, so automatic light/dark keeps your choice. Pick one with the *Style Settings* (or *Style Manager*) plugin under *missionctl → Colour scheme*; without it you get Graphite. The same schemes exist in the missionctl terminal apps (key **T**; Graphite is Obsidian only).

**Writing**

| Scheme | Character | Good for |
|---|---|---|
| Washi | warm paper, ink, indigo | long-form writing, thesis |
| Matcha | pale tea green, moss | long evenings, tired eyes |
| Sakura | rose grey, warm | journal, personal notes |
| Graphite | default: soft grey, mint | everyday all-rounder |
| Everforest | soft forest green | long reading and writing |
| Rosé Pine | plum and rose | calm evening writing |
| Zen | wabi-sabi earth tones: kinari, persimmon, moss | calm, warm focus |
| Zen · Haru / Natsu / Fuyu | Zen with seasonal accents: plum blossom, weathered teal, indigo grey | `missionctl theme zen-season` follows the year |

**Work and reading**

| Scheme | Character | Good for |
|---|---|---|
| Blueprint | white lines on drafting blue | planning, diagrams, structure |
| Redshift | warm tones only, no blue | late-night writing |
| Abyss | deep sea with bioluminescent accents | long dark sessions |
| Phosphor | green CRT monitor | terminal mood, code |
| Ai | indigo, cool white | study, research, structure |
| Signal | anthracite and signal yellow, technical mono face | focused work, dashboard |
| Space | calm night blue (Orbiter) | planning, dashboard |
| GitHub | crisp, high contrast | docs, code, bright office |
| Paper | pure black and white | print preview, projector, sunlight |
| Solarized | beige or teal, low contrast | relaxed reading |
| Gruvbox | warm, earthy | evening work, code |
| Nord | cool blue grey | matter-of-fact work |

**Code and terminal**

| Scheme | Character | Good for |
|---|---|---|
| Catppuccin | pastels | code, colourful yet soft syntax |
| Tokyo Night | deep blue, violet | coding at night |
| One Dark | the Atom classic | coding |
| Dracula | bold violet and pink | code, clear distinction |
| Kanagawa | Japanese woodblock | mixed code and prose |
| Ayu | very dark or very light | code, clear accents |
| Amber | amber terminal | at night, retro feel |

**Show-off**

| Scheme | Character | Good for |
|---|---|---|
| Neon | cyan and magenta on black | demos, short sessions |
| Synthwave | 80s violet, pink, teal | fun, presentations |
| Hologram | icy spaceship HUD | dashboard, monitoring |

For many hours of text, prefer the first group.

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

### Welches Schema wofür

Auswahl im Plugin *Style Settings* oder *Style Manager* unter *missionctl → Farbschema*. Jedes Schema gibt es hell und dunkel.

**Zum Schreiben**

| Schema | Charakter | Gut für |
|---|---|---|
| Washi | warmes Papier, Tusche, Indigo | lange Texte, Masterarbeit |
| Matcha | blasses Teegrün, Moos | lange Abende, müde Augen |
| Sakura | Rosé-Grau, warm | Tagebuch, persönliche Notizen |
| Graphite | Standard: gedämpftes Grau, Mint | Alltag, Allrounder |
| Everforest | Waldgrün, weich | lange Lese- und Schreibphasen |
| Rosé Pine | Pflaume und Rosé | ruhiges Schreiben am Abend |
| Zen | Wabi-Sabi-Erdtöne: Kinari, Kakishibu, Moos | ruhig und warm arbeiten |
| Zen · Haru / Natsu / Fuyu | Zen mit Akzenten der Jahreszeit: Pflaumenblüte, verwittertes Blaugrün, Indigo-Grau | `missionctl theme zen-season` wechselt mit dem Jahr |

**Arbeiten und Lesen**

| Schema | Charakter | Gut für |
|---|---|---|
| Blueprint | weiße Linien auf Blaupausenblau | Planung, Skizzen, Struktur |
| Redshift | nur warme Töne, kein Blau | Schreiben spät am Abend |
| Abyss | Tiefsee mit Leuchtfarben | lange Abende im Dunkelmodus |
| Phosphor | grüner Röhrenmonitor | Terminal-Gefühl, Code |
| Ai | Indigo, kühles Weiß | Studium, Recherche, Struktur |
| Signal | Anthrazit und Signalgelb, technische Monoschrift | konzentriertes Arbeiten, Dashboard |
| Space | ruhiges Nachtblau (Orbiter) | Planung, Dashboard |
| GitHub | klar, hoher Kontrast | Doku, Code, helles Büro |
| Paper | reines Schwarz-Weiß | Druckansicht, Beamer, Sonnenlicht |
| Solarized | Beige bzw. Petrol, wenig Kontrast | entspanntes Lesen |
| Gruvbox | warm, erdig | Abendarbeit, Code |
| Nord | kühles Blaugrau | nüchterne Arbeit |

**Code und Terminal**

| Schema | Charakter | Gut für |
|---|---|---|
| Catppuccin | Pastell | Code, bunte aber weiche Syntax |
| Tokyo Night | tiefes Blau, Violett | Programmieren am Abend |
| One Dark | Atom-Klassiker | Programmieren |
| Dracula | Violett und Pink, kräftig | Code, gute Unterscheidbarkeit |
| Kanagawa | japanischer Holzschnitt | Code und Text gemischt |
| Ayu | sehr dunkel bzw. sehr hell | Code, klare Akzente |
| Amber | Bernstein-Terminal | nachts, Retro-Gefühl |

**Zum Angeben**

| Schema | Charakter | Gut für |
|---|---|---|
| Neon | Cyan und Magenta auf Schwarz | Demos, kurze Sessions |
| Synthwave | 80er: Violett, Pink, Türkis | Spaß, Präsentationen |
| Hologram | Raumschiff-Anzeige in Eisblau | Dashboard, Monitoring |

## License

MIT © 2026 Gerwin Weiher
