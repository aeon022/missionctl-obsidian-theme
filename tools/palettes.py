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
    ("dark", "ayu"): "0b0e14 11151c 131721 232834 bfbdb6 6c7380 9a9da6 d2a6ff f29668 ff8f40",
    ("light", "ayu"): "fcfcfc f3f4f5 f3f4f5 e1e2e4 5c6166 8a9199 6b7178 a37acc ed9366 fa8d3e",
    ("dark", "everforest"): "2d353b 343f44 323c41 475258 d3c6aa 859289 9da9a0 d699b6 d699b6 e69875",
    ("light", "everforest"): "fdf6e3 f4f0d9 f6f1dd e0dcc7 5c6a72 939f91 708089 df69ba df69ba f57d26",
    ("dark", "github"): "0d1117 161b22 151b23 30363d e6edf3 7d8590 9198a1 bc8cff f778ba ffa657",
    ("light", "github"): "ffffff f6f8fa f6f8fa d0d7de 1f2328 818b98 59636e 8250df bf3989 bc4c00",
    ("dark", "kanagawa"): "1f1f28 2a2a37 252530 363646 dcd7ba 727169 a6a69c 957fb8 d27e99 ffa066",
    ("light", "kanagawa"): "f2ecbc e7dba0 ebe3ae d5cea3 545464 8a8980 716e61 624c83 b35b79 cc6d00",
    ("dark", "rose-pine"): "191724 1f1d2e 1d1b2a 332f4a e0def4 6e6a86 908caa c4a7e7 ebbcba ea9a97",
    ("light", "rose-pine"): "faf4ed f2e9e1 f4ede8 dfdad9 575279 9893a5 797593 907aa9 d7827e d7827e",
    ("dark", "space"): "080e18 0e1620 131d2c 1f3350 b4c2d2 8aa2c0 8aa2c0 9a8ee0 c79adf e09a5a",
    ("light", "space"): "f2f6fa eaf0f6 e6eef5 c0d0e0 18304a 43628a 43628a 5048b8 9a3f8a a35a12",
    ("dark", "amber"): "0c0b08 12100c 191610 322b1d c4ad78 8d7a4e a8935f d0a060 e8905a e8743b",
    ("light", "amber"): "f2f2ef e9e9e5 e4e4df cfcfc8 2b2b25 66665c 4d4d44 6a4a7a 94456a a04a10",
    ("dark", "paper"): "0a0a0a 101010 161616 2e2e2e d0d0d0 9a9a9a b0b0b0 b8b0d0 d0b0c0 d0b090",
    ("light", "paper"): "ffffff f6f6f6 f2f2f2 d8d8d8 1f1f1f 5e5e5e 444444 5a4a8a 8a3a60 8a4a10",
    ("dark", "neon"): "07070d 0e0f1a 11121f 23263d d6e4ff 6b74a0 9aa3c8 b48cff ff4fd8 ff9a3c",
    ("light", "neon"): "f6f7fd eceefa e8ebf8 cfd4ee 1a1d33 6a7096 474d73 6b2fd6 c1128f b25400",
    ("dark", "synthwave"): "1a1030 241640 201339 3d2a66 eadcff 8a75b8 b3a0dc c792ff ff7edb ff9e57",
    ("light", "synthwave"): "fbf5ff f2e8fc eee3fa dccbf0 32224f 7d6a9e 5c4a80 7a3fd0 c0258f b8560a",
    ("dark", "hologram"): "041015 08191f 0a1d25 14343f bfe9ec 4f8890 7fb4bb 8fb8ff d49cff ffb072",
    ("light", "hologram"): "f1fbfb e3f4f4 ddf1f1 bfe0e0 0f2f33 4f7a7e 33585c 3a55b0 7a3fa8 a3540c",
    ("dark", "washi"): "1c1b19 242320 211f1d 383530 d5cdbd 8a8376 a8a092 a99bc4 d0959c d08c60",
    ("light", "washi"): "f7f2e7 efe8da ece4d4 ddd3bf 35312b 8a8172 625b4f 5f4b7a 9c4a5a a2521f",
    ("dark", "matcha"): "1a1f19 222821 1f251e 353e32 cdd5c3 7f8a75 a0aa95 b0a0bc d09aa0 cf9a68",
    ("light", "matcha"): "f2f3e6 e8ebd8 e4e8d3 d3d9bd 2f3628 7c8570 565f49 6a527a 98505c 98561c",
    ("dark", "ai"): "111a2b 182338 152033 293a58 cbd6e6 6f82a3 98a8c4 a9a0d8 d69ab4 dc9a6c",
    ("light", "ai"): "f3f6f8 e8eef3 e3ebf1 ccd9e4 1f2f45 6d8096 465a73 54468a 93436c 9a5020",
    ("dark", "sakura"): "201a1e 2a2227 261f23 3f333a ddcfd4 8f7f86 ad9da4 bda0cc e2a0b4 d59a78",
    ("light", "sakura"): "faf3f2 f3e8e8 f0e3e4 e4d1d3 3d3036 8c7a80 66545b 6d4a82 9c3f62 9c5230",
    ("dark", "signal"): "26292c 212427 2f3337 40454a dcdfe0 969ca0 adb3b6 b3a6d9 d99bb8 ff9a3d",
    ("light", "signal"): "f6f6f4 eaebe8 ecedea d6d8d4 24272a 62686b 4c5255 5c4a8a 8f3a66 a54a00",
    ("dark", "phosphor"): "040b06 0a160d 08120a 17331f 7dfc9a 3f7a4e 4a9b60 8affc1 b8ff6a e8c45a 39ff6a 39ff6a ff6e5a d9f75c",
    ("light", "phosphor"): "eef6e8 e2eedb e6f0df c9dcc0 17361f 7a927c 4d6b52 2f6b52 7a5a3a 8a5a00 1c7a34 1c7a34 a83a2a 6e6a00",
    ("dark", "blueprint"): "0d2b4e 12355e 103058 2a5585 e6f0fb 7596bc 9bb8d8 c9b8ff ffb3d9 ffb877 7fd4ff 9fe6b0 ff8f8f ffe08a",
    ("light", "blueprint"): "f4f8fd e8f0fa ebf2fb c3d6ec 123a66 7b94b3 4a6a90 5b44a8 9a3a78 a05000 0b5cad 1d7048 b32d3a 8a6000",
    ("dark", "redshift"): "120a08 1c100d 180e0b 3a211a d9a28a 7a5448 9a6b5a d9788a e8808a e8703d ff8a4c c9a05a ff5a4a e8a33d",
    ("light", "redshift"): "faf1e6 f3e4d3 f5e9da e2cbb4 4a2a1c a08272 82604e 8f3550 a8384a a84a00 b4491a 6e6212 a82a1c 8a5200",
    ("dark", "abyss"): "02141c 072029 051a23 12404d c3e8ea 55808a 6f9fa8 d58cff ff8fd0 ffa06b 2ee6c8 6fe39a ff6b8b f2d57a",
    ("light", "abyss"): "eef8f8 e0f1f1 e4f3f3 bcdcdd 07323c 6f949a 4a737a 7a38b0 a8327a a85010 00796b 1f7a45 b52a4e 7d5f00",
}
LABELS = {"github": "GitHub", "rose-pine": "Rosé Pine", "zen-haru": "Zen · Haru (spring)", "zen-natsu": "Zen · Natsu (summer)", "zen-fuyu": "Zen · Fuyu (winter)"}


def web_base(path, mode):
    """Presets with web keys (bg0 … accent2) are the single source: no BASE row needed."""
    src = path.read_text()
    get = lambda k: (m := re.search(rf'^{k}:\n(?:  .*\n)*?  {mode}: *"#(\w{{6}})"', src, re.M)) and m.group(1)
    keys = ("bg0", "bg1", "bg3", "line", "text", "muted", "mid", "accent2", "accent2", "blue")
    vals = [get(k) for k in keys]
    return " ".join(vals) if all(vals) else None


for _p in sorted(PRESETS.glob("*.yaml")):
    for _m in ("dark", "light"):
        if (_b := web_base(_p, _m)):
            BASE[(_m, _p.stem)] = _b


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
css += (HERE / "tools/signal.css").read_text()
names = ["Graphite"] + sorted({n for _, n in BASE})
options = "".join(f"      - label: {LABELS.get(n, n.replace('-', ' ').title())}\n        value: mc-{n.lower()}\n" for n in names)
css = re.sub(r"(    options:\n)(?:      .*\n|        .*\n)+(\*/)", lambda m: m[1] + options + m[2], css)
css = css.replace("title: Farbschema (dunkel)", "title: Farbschema").replace("title.en: Colour scheme (dark)", "title.en: Colour scheme")
(HERE / "theme.css").write_text(css)
assert all((m, n) in BASE for _, n in BASE for m in ("dark", "light")), "every scheme needs both modes"
print(len(BASE), "schemes written")
