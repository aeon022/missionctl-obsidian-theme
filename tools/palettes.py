#!/usr/bin/env python3
"""Rebuilds the colour schemes in theme.css from the missionctl terminal presets.

Accents come from missionctl-core/theme/presets/*.yaml so Obsidian and the
terminal match; backgrounds and text are the schemes' own published colours.
An accent that is too faint on its background is mixed towards the text colour.
"""
import colorsys, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent.parent
PRESETS = HERE.parent.parent / "missionctl/missionctl-core/theme/presets"
START = "\n/* ---------- Farbschemen (generiert: tools/palettes.py) ---------- */\n"
# (mode, name): background, surface, code background, border, text, muted, dim, violet, pink, orange
BASE = {
    ("dark", "catppuccin"): "1e1e2e 262637 232334 363649 cdd6f4 7f849c a6adc8 cba6f7 f5c2e7 fab387",
    ("dark", "dracula"): "282a36 2f3140 2c2e3b 44475a e6e6e0 8289ad a7abc4 bd93f9 ff79c6 ffb86c",
    ("dark", "gruvbox"): "282828 32302f 2e2c2b 45403d ddc7a1 928374 b0a08c d3869b d3869b fe8019",
    ("dark", "nord"): "2e3440 353c4a 323846 434c5e d8dee9 8892a6 a9b3c6 b48ead b48ead d08770",
    ("dark", "one-dark"): "282c34 2f343e 2c313a 3e4451 c2c8d4 7d8595 9da5b4 c678dd c678dd d19a66",
    ("dark", "solarized"): "002b36 073642 052f3a 134552 b3bfbf 6c8289 93a1a1 8a8ee0 e0609f e0702f",
    ("dark", "tokyo-night"): "1a1b26 222433 1f2130 2f334d c0caf5 6f78a6 9aa5ce bb9af7 ff9ecf ff9e64",
    ("light", "catppuccin"): "eff1f5 e6e9ef e9ebf1 ccd0da 4c4f69 8c8fa1 5c5f77 8839ef ea76cb fe640b",
    ("light", "gruvbox"): "fbf1c7 f2e5bc f4e8ba d5c4a1 3c3836 8a7c6f 665c54 8f3f71 8f3f71 af3a03",
    ("light", "solarized"): "fdf6e3 eee8d5 f3edda ddd6c1 465a61 839496 586e75 6c71c4 d33682 cb4b16",
}


def rgb(h):
    return [int(h[i:i + 2], 16) for i in (1, 3, 5)]


def lum(h):
    c = [x / 255 for x in rgb(h)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def readable(colour, bg, text, want=4.5):
    for step in range(21):
        mixed = "#" + "".join(f"{round(a + (b - a) * step / 20):02x}" for a, b in zip(rgb(colour), rgb(text)))
        if contrast(mixed, bg) >= want:
            return mixed
    return text


def preset(name, mode):
    src = (PRESETS / f"{name}.yaml").read_text()
    return {k: re.search(rf'^{k}:\n(?:  .*\n)*?  {mode}: *"(#\w{{6}})"', src, re.M).group(1)
            for k in ("blue", "green", "red", "amber")}


def block(mode, name, base):
    bg, surface, code, border, text, muted, dim, violet, pink, orange = ("#" + x for x in base.split())
    p = preset(name, mode)
    c = {k: readable(v, bg, text) for k, v in {**p, "violet": violet, "pink": pink, "orange": orange}.items()}
    assert contrast(text, bg) >= 4.5, (mode, name)
    h, l, s = colorsys.rgb_to_hls(*(x / 255 for x in rgb(c["blue"])))
    v = {
        "mc-bg": bg, "mc-surface": surface, "mc-code-bg": code, "mc-border": border, "mc-text": text,
        "mc-code-text": text, "mc-muted": muted, "mc-dim": dim, "mc-green": c["green"],
        "mc-amber": c["amber"], "mc-red": c["red"], "mc-indigo": c["blue"], "mc-violet": c["violet"],
        "mc-pink": c["pink"], "mc-orange": c["orange"],
        "accent-h": round(h * 360), "accent-s": f"{round(s * 100)}%", "accent-l": f"{round(l * 100)}%",
        "text-accent": c["blue"], "text-accent-hover": f"color-mix(in srgb, {c['blue']} 80%, {text})",
        "interactive-accent": c["blue"], "interactive-accent-hover": f"color-mix(in srgb, {c['blue']} 80%, {text})",
        "background-modifier-border-focus": c["blue"],
        "background-modifier-border-hover": f"color-mix(in srgb, {border} 80%, {text})",
        "background-modifier-active-hover": f"color-mix(in srgb, {c['blue']} 12%, transparent)",
        "text-selection": f"color-mix(in srgb, {c['blue']} 22%, transparent)",
        "text-on-accent": bg, "text-on-accent-inverted": bg,
        "color-red": c["red"], "color-orange": c["orange"], "color-yellow": c["amber"], "color-green": c["green"],
        "color-blue": c["blue"], "color-purple": c["violet"], "color-pink": c["pink"],
        "code-keyword": c["violet"], "code-function": c["blue"], "code-string": c["green"],
        "code-value": c["orange"], "code-property": c["amber"], "code-tag": c["red"],
    }
    if mode == "light":
        v["background-modifier-form-field"] = f"color-mix(in srgb, {bg} 60%, white)"
    return f".theme-{mode}.mc-{name} {{\n" + "".join(f"  --{k}: {x};\n" for k, x in v.items()) + "}\n"


css = (HERE / "theme.css").read_text()
cut = min(i for i in (css.find(START), css.find("\n/* ---------- Farbschemen (dunkel)")) if i >= 0)
css = css[:cut].rstrip() + "\n" + START + "".join(block(m, n, b) for (m, n), b in BASE.items())
names = ["Graphite"] + sorted({n for _, n in BASE})
options = "".join(f"      - label: {n.replace('-', ' ').title()}\n        value: mc-{n.lower()}\n" for n in names)
css = re.sub(r"(    options:\n)(?:      .*\n|        .*\n)+(\*/)", lambda m: m[1] + options + m[2], css)
css = css.replace("title: Farbschema (dunkel)", "title: Farbschema").replace("title.en: Colour scheme (dark)", "title.en: Colour scheme")
(HERE / "theme.css").write_text(css)
print(len(BASE), "schemes written")
