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
# bg surface border text muted | accent green red yellow magenta cyan
EXTRA = {
    "graphite": ("1a1b20 202227 2c2f36 c5c9d0 8b929c 62b896 62b896 d98080 d4a35e ab9fd8 7fb8c9",
                 "f0f1f3 e6e8eb d5d8dd 2f3238 575d68 2a6c5a 2a6c5a a23c3f 835515 62509d 1f6b7a"),
    "phosphor": ("040b06 0a160d 17331f 7dfc9a 4a9b60 39ff6a 39ff6a ff6e5a d9f75c 8affc1 5cffd6",
                 "eef6e8 e2eedb c9dcc0 17361f 4d6b52 1c7a34 1c7a34 a83a2a 6e6a00 2f6b52 0f6d5e"),
    "blueprint": ("0d2b4e 12355e 2a5585 e6f0fb 9bb8d8 7fd4ff 9fe6b0 ff8f8f ffe08a c9b8ff 8ff0f0",
                  "f4f8fd e8f0fa c3d6ec 123a66 4a6a90 0b5cad 1d7048 b32d3a 8a6000 5b44a8 0a6d80"),
    "redshift": ("120a08 1c100d 3a211a d9a28a 9a6b5a ff8a4c c9a05a ff5a4a e8a33d d9788a c99a7a",
                 "faf1e6 f3e4d3 e2cbb4 4a2a1c 82604e b4491a 6e6212 a82a1c 8a5200 8f3550 7a4a30"),
    "abyss": ("02141c 072029 12404d c3e8ea 6f9fa8 2ee6c8 6fe39a ff6b8b f2d57a d58cff 52c8ff",
              "eef8f8 e0f1f1 bcdcdd 07323c 4a737a 00796b 1f7a45 b52a4e 7d5f00 7a38b0 0a6a9c"),
}


def mix(a, b, t=0.5):
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(rgb(a), rgb(b)))


def palette(name, mode):
    if name in EXTRA:
        v = ["#" + x for x in EXTRA[name][mode == "light"].split()]
        return dict(zip("bg surface border text muted accent green red yellow magenta cyan".split(), v))
    c = ["#" + x for x in P["BASE"][(mode, name)].split()]
    p = dict(zip(("blue", "green", "red", "amber"), c[10:])) or P["preset"](name, mode)
    return dict(bg=c[0], surface=c[1], border=c[3], text=c[4], muted=c[6], accent=p["blue"], green=p["green"],
                red=p["red"], yellow=p["amber"], magenta=c[7], cyan=mix(p["blue"], p["green"]))


def kitty(name, mode):
    p = palette(name, mode)
    bg, text = p["bg"], p["text"]
    ink = {k: readable(p[k], bg, text) for k in ("accent", "red", "green", "yellow", "magenta", "cyan")}
    muted = readable(p["muted"], bg, text)
    fill, on = p["accent"], max(("#101112", "#ffffff"), key=lambda c: contrast(c, p["accent"]))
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


names = sorted({n for _, n in P["BASE"]} - {"signal"} | set(EXTRA))   # signal is hand-tuned, keep it
for n in names:
    for mode in ("dark", "light"):
        (OUT / f"{n}-{mode}.conf").write_text(kitty(n, mode))
    (OUT / f"{n}-font.conf").write_text(f'font_family family="{FONTS.get(n, "GeistMono")} Nerd Font Mono"\n')
print(len(names), "themes written to", OUT)
