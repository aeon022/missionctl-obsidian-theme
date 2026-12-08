#!/usr/bin/env python3
"""Writes kitty themes (dark, light, font) from the colour table in palettes.py, plus a few terminal-only ones."""
import pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "palettes.py").read_text()
P = {"__file__": str(HERE / "palettes.py")}
exec(src.split("\ncss = (HERE")[0], P)   # table and colour helpers only, theme.css stays untouched
rgb, readable, contrast = P["rgb"], P["readable"], P["contrast"]
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "~/.config/kitty/themes").expanduser()

FONTS = {"washi": "M+1Code", "matcha": "M+1Code", "ai": "M+1Code", "sakura": "M+1Code", "paper": "iMWritingMono",
         "zen": "iMWritingMono", "amber": "BlexMono", "space": "SpaceMono", "hologram": "ShureTechMono",
         "neon": "MonaspiceKr", "synthwave": "MonaspiceKr", "phosphor": "DepartureMono", "blueprint": "ShureTechMono",
         "redshift": "iMWritingMono", "abyss": "VictorMono"}
# Graphite is the theme's default (hand-written in theme.css), so its terminal colours live here.
# bg surface border text muted accent green red yellow magenta
EXTRA = {
    "graphite": ("1a1b20 202227 2c2f36 c5c9d0 8b929c 62b896 62b896 d98080 d4a35e ab9fd8",
                 "f0f1f3 e6e8eb d5d8dd 2f3238 575d68 2a6c5a 2a6c5a a23c3f 835515 62509d"),
}


def mix(a, b, t=0.5):
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(rgb(a), rgb(b)))


def palette(name, mode):
    if name in EXTRA:
        v = ["#" + x for x in EXTRA[name][mode == "light"].split()]
        p = dict(zip("bg surface border text muted accent green red yellow magenta".split(), v))
        return {**p, "cyan": mix(p["accent"], p["green"])}
    c = ["#" + x for x in P["BASE"][(mode, name)].split()]
    p = dict(zip(("blue", "green", "red", "amber"), c[10:])) or P["preset"](name, mode)
    return dict(bg=c[0], surface=c[1], border=c[3], text=c[4], muted=c[6], accent=p["blue"], green=p["green"],
                red=p["red"], yellow=p["amber"], magenta=c[7], cyan=mix(p["blue"], p["green"]))


def kitty(name, mode):
    p = palette(name, mode)
    bg, text = p["bg"], p["text"]
    ink = {k: readable(p[k], bg, text) for k in ("accent", "red", "green", "yellow", "magenta", "cyan")}
    muted = readable(p["muted"], bg, text, 3)   # hint grey: same as Obsidian unless nearly invisible
    fill = {"dark": "#ffc919", "light": "#f2c200"}[mode] if name == "signal" else p["accent"]   # as in signal.css
    on = max(("#161718", "#ffffff"), key=lambda c: contrast(c, fill))
    normal = [p["border"], ink["red"], ink["green"], ink["yellow"], ink["accent"], ink["magenta"], ink["cyan"], muted]
    far = "#ffffff" if mode == "dark" else "#000000"
    bright = [muted] + [mix(c, far, 0.15) for c in normal[1:7]] + [text]
    keys = dict(background=bg, foreground=text, selection_background=fill, selection_foreground=on, cursor=ink["accent"],
                cursor_text_color=bg, url_color=ink["cyan"], active_border_color=fill, inactive_border_color=p["border"],
                bell_border_color=ink["yellow"], active_tab_background=fill, active_tab_foreground=on,
                inactive_tab_background=p["surface"], inactive_tab_foreground=muted, tab_bar_background=p["surface"])
    assert contrast(text, bg) >= 4.5 and contrast(on, fill) >= 3, (name, mode, contrast(text, bg), contrast(on, fill))
    return (f"# vim:ft=kitty\n## name: {name} {mode} (generiert: missionctl-obsidian/theme/tools/kitty.py)\n\n"
            + "".join(f"{k:<24} {v}\n" for k, v in keys.items())
            + "".join(f"color{i:<19} {v}\n" for i, v in enumerate(normal + bright)))


names = sorted({n for _, n in P["BASE"]} | set(EXTRA))
for n in names:
    for mode in ("dark", "light"):
        (OUT / f"{n}-{mode}.conf").write_text(kitty(n, mode))
    (OUT / f"{n}-font.conf").write_text(f'font_family family="{FONTS.get(n, "GeistMono")} Nerd Font Mono"{" style=Medium" if n == "signal" else ""}\n')
print(len(names), "themes written to", OUT)
