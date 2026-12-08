#!/usr/bin/env python3
"""Rebuilds the colour schemes in theme.css from the missionctl terminal presets.

Accents come from missionctl-core/theme/presets/*.yaml so Obsidian and the
terminal match; backgrounds and text are the schemes' own published colours.
An accent that is too faint on its background is darkened or lightened, keeping its hue.
"""
import colorsys, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent.parent
PRESETS = HERE.parent.parent / "missionctl/missionctl-core/theme/presets"
START = "\n/* ---------- Farbschemen (generiert: tools/palettes.py) ---------- */\n"
# (mode, name): background, surface, code background, border, text, muted, dim, violet, pink, orange
# Schemes without a terminal preset (or without its light half) add: blue, green, red, amber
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
    ("light", "dracula"): "fffbeb f5f0dc f8f3e0 dedccf 1f1f1f 6c664b 4f4a37 644ac9 a3144d a34d14 036a96 14710a cb3a2a 846e15",
    ("light", "nord"): "eceff4 e5e9f0 e8ecf2 d8dee9 2e3440 6b7487 4c566a 8c6586 8c6586 b5654d 5e81ac 5f7d46 bf616a 9a7500",
    ("light", "one-dark"): "fafafa f0f0f1 f2f2f3 dbdbdc 383a42 8a8b92 5c5e66 a626a4 a626a4 986801 4078f2 50a14f e45649 c18401",
    ("light", "tokyo-night"): "e1e2e7 d6d8df dadbe2 c4c8da 343b58 6172b0 4c5578 7847bd 9854f1 b15c00 2e7de9 587539 f52a65 8c6c3e",
    ("dark", "ayu"): "0b0e14 11151c 131721 232834 bfbdb6 6c7380 9a9da6 d2a6ff f29668 ff8f40 59c2ff aad94c f07178 ffb454",
    ("light", "ayu"): "fcfcfc f3f4f5 f3f4f5 e1e2e4 5c6166 8a9199 6b7178 a37acc ed9366 fa8d3e 399ee6 86b300 f07171 f2ae49",
    ("dark", "everforest"): "2d353b 343f44 323c41 475258 d3c6aa 859289 9da9a0 d699b6 d699b6 e69875 7fbbb3 a7c080 e67e80 dbbc7f",
    ("light", "everforest"): "fdf6e3 f4f0d9 f6f1dd e0dcc7 5c6a72 939f91 708089 df69ba df69ba f57d26 3a94c5 8da101 f85552 dfa000",
    ("dark", "github"): "0d1117 161b22 151b23 30363d e6edf3 7d8590 9198a1 bc8cff f778ba ffa657 58a6ff 3fb950 f85149 d29922",
    ("light", "github"): "ffffff f6f8fa f6f8fa d0d7de 1f2328 818b98 59636e 8250df bf3989 bc4c00 0969da 1a7f37 cf222e 9a6700",
    ("dark", "kanagawa"): "1f1f28 2a2a37 252530 363646 dcd7ba 727169 a6a69c 957fb8 d27e99 ffa066 7e9cd8 98bb6c e46876 e6c384",
    ("light", "kanagawa"): "f2ecbc e7dba0 ebe3ae d5cea3 545464 8a8980 716e61 624c83 b35b79 cc6d00 4d699b 6f894e c84053 77713f",
    ("dark", "rose-pine"): "191724 1f1d2e 1d1b2a 332f4a e0def4 6e6a86 908caa c4a7e7 ebbcba ea9a97 9ccfd8 95b1ac eb6f92 f6c177",
    ("light", "rose-pine"): "faf4ed f2e9e1 f4ede8 dfdad9 575279 9893a5 797593 907aa9 d7827e d7827e 286983 56949f b4637a ea9d34",
}
LABELS = {"github": "GitHub", "rose-pine": "Rosé Pine"}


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
    """Darkens (light bg) or lightens (dark bg) until readable; hue and saturation stay."""
    h, l, s = colorsys.rgb_to_hls(*(x / 255 for x in rgb(colour)))
    end = 0.0 if lum(bg) > 0.4 else 1.0
    for step in range(41):
        out = "#" + "".join(f"{round(x * 255):02x}" for x in colorsys.hls_to_rgb(h, l + (end - l) * step / 40, s))
        if contrast(out, bg) >= want:
            return out
    return text


def preset(name, mode):
    src = (PRESETS / f"{name}.yaml").read_text()
    return {k: re.search(rf'^{k}:\n(?:  .*\n)*?  {mode}: *"(#\w{{6}})"', src, re.M).group(1)
            for k in ("blue", "green", "red", "amber")}


def block(mode, name, base):
    colours = ["#" + x for x in base.split()]
    bg, surface, code, border, text, muted, dim, violet, pink, orange = colours[:10]
    p = dict(zip(("blue", "green", "red", "amber"), colours[10:])) or preset(name, mode)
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
options = "".join(f"      - label: {LABELS.get(n, n.replace('-', ' ').title())}\n        value: mc-{n.lower()}\n" for n in names)
css = re.sub(r"(    options:\n)(?:      .*\n|        .*\n)+(\*/)", lambda m: m[1] + options + m[2], css)
css = css.replace("title: Farbschema (dunkel)", "title: Farbschema").replace("title.en: Colour scheme (dark)", "title.en: Colour scheme")
(HERE / "theme.css").write_text(css)
assert all((m, n) in BASE for _, n in BASE for m in ("dark", "light")), "every scheme needs both modes"
print(len(BASE), "schemes written")
