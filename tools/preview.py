"""Vorschaugrafik (kein echtes Bildschirmfoto): links Dunkel „Graphite“, rechts Hell „Fog“.
python3 tools/preview.py → preview.svg; dann rsvg-convert zu preview.png (1600×900) und screenshot.png (512×288)."""
import re, pathlib
css = pathlib.Path(__file__).parent.parent.joinpath("theme.css").read_text()
def pal(sel):
    b = re.search(re.escape(sel) + r"\s*\{([^}]*)\}", css).group(1)
    d = dict(re.findall(r"--mc-([\w-]+):\s*(#[0-9a-fA-F]{6})", b))
    c = dict(re.findall(r"--color-([\w-]+):\s*(#[0-9a-fA-F]{6})", b))  # Hell setzt Akzente als --color-*
    for k, v in {"amber": "yellow", "indigo": "blue", "violet": "purple"}.items(): d.setdefault(k, c.get(v))
    return d
D, L = pal(".theme-dark"), pal(".theme-light")
MONO, SANS = "JetBrainsMono NF, JetBrains Mono, Menlo, monospace", "SF Pro Text, Helvetica Neue, Helvetica, sans-serif"
W, H = 1600, 900

def pane(x0, w, p, label):
    o, y = [], 0
    o.append(f'<rect x="{x0}" y="0" width="{w}" height="{H}" fill="{p["bg"]}"/>')
    sw = 210  # Seitenleiste
    o.append(f'<rect x="{x0}" y="0" width="{sw}" height="{H}" fill="{p["surface"]}"/>')
    o.append(f'<line x1="{x0+sw}" y1="0" x2="{x0+sw}" y2="{H}" stroke="{p["border"]}"/>')
    o.append(f'<text x="{x0+22}" y="48" font-family="{MONO}" font-size="15" fill="{p["dim"]}">VAULT</text>')
    for i, (n, act) in enumerate([("Daily", 0), ("Projects", 0), ("  launch-plan.md", 1), ("  research.md", 0), ("Reading", 0), ("Templates", 0)]):
        yy = 86 + i * 34
        if act: o.append(f'<rect x="{x0+12}" y="{yy-22}" width="{sw-24}" height="30" rx="5" fill="{p["green"]}" fill-opacity="0.14"/>')
        o.append(f'<text x="{x0+22}" y="{yy}" font-family="{SANS}" font-size="16" fill="{p["green"] if act else p["text"]}">{n}</text>')
    o.append(f'<text x="{x0+22}" y="{H-30}" font-family="{MONO}" font-size="13" fill="{p["muted"]}">1,284 words · v1.2</text>')
    cx = x0 + sw + 48
    o.append(f'<text x="{cx}" y="92" font-family="{MONO}" font-size="34" font-weight="700" fill="{p["text"]}"><tspan fill="{p["green"]}">&gt; </tspan>Launch plan</text>')
    o.append(f'<text x="{cx}" y="150" font-family="{MONO}" font-size="24" font-weight="700" fill="{p["text"]}"><tspan fill="{p["muted"]}"># </tspan>Goals</text>')
    for i, wl in enumerate([0.92, 0.86, 0.6]):
        o.append(f'<rect x="{cx}" y="{176+i*28}" width="{(w-sw-96)*wl:.0f}" height="11" rx="5" fill="{p["text"]}" fill-opacity="0.55"/>')
    o.append(f'<text x="{cx}" y="300" font-family="{SANS}" font-size="18" fill="{p["text"]}">Ship the <tspan fill="{p["green"]}" text-decoration="underline">beta</tspan> before <tspan font-family="{MONO}" fill="{p["code-text"]}">v1.0</tspan> · <tspan fill="{p.get("amber", "#d4a35e")}">#release</tspan></text>')
    by = 336  # Callout
    o.append(f'<rect x="{cx}" y="{by}" width="{w-sw-96}" height="96" rx="6" fill="{p["code-bg"]}" stroke="{p["border"]}"/>')
    o.append(f'<rect x="{cx}" y="{by}" width="4" height="96" fill="{p["green"]}"/>')
    o.append(f'<text x="{cx+22}" y="{by+32}" font-family="{MONO}" font-size="15" fill="{p["green"]}"><tspan fill="{p["muted"]}">$ </tspan>note</text>')
    o.append(f'<rect x="{cx+22}" y="{by+52}" width="{(w-sw-140)*0.8:.0f}" height="10" rx="5" fill="{p["text"]}" fill-opacity="0.5"/>')
    o.append(f'<rect x="{cx+22}" y="{by+72}" width="{(w-sw-140)*0.5:.0f}" height="10" rx="5" fill="{p["text"]}" fill-opacity="0.5"/>')
    ty = 470  # Aufgaben
    for i, (done, t) in enumerate([(1, "Draft announcement"), (0, "Record demo video"), (0, "Submit to community")]):
        yy = ty + i * 34
        o.append(f'<rect x="{cx}" y="{yy-15}" width="17" height="17" rx="4" fill="{p["green"] if done else "none"}" stroke="{p["green"] if done else p["dim"]}"/>')
        o.append(f'<text x="{cx+30}" y="{yy}" font-family="{SANS}" font-size="17" fill="{p["muted"] if done else p["text"]}"{" text-decoration=&quot;line-through&quot;" if False else ""}>{t}</text>')
    cy = 590  # Codeblock
    o.append(f'<rect x="{cx}" y="{cy}" width="{w-sw-96}" height="150" rx="6" fill="{p["code-bg"]}" stroke="{p["border"]}"/>')
    code = [[("$ ", p["muted"]), ("taskctl ", p["green"]), ("today ", p["code-text"]), ("--json", p.get("violet", "#ab9fd8"))],
            [("# ", p["muted"]), ("3 due · 1 overdue", p["muted"])],
            [("status", p.get("indigo", "#8f93db")), (": ", p["dim"]), ('"scheduled"', p.get("amber", "#d4a35e"))]]
    for i, row in enumerate(code):
        spans = "".join(f'<tspan fill="{c}">{t}</tspan>' for t, c in row)
        o.append(f'<text x="{cx+22}" y="{cy+42+i*36}" font-family="{MONO}" font-size="17" xml:space="preserve">{spans}</text>')
    o.append(f'<text x="{x0+w-24}" y="{H-28}" text-anchor="end" font-family="{MONO}" font-size="14" fill="{p["muted"]}">{label}</text>')
    return "\n".join(o)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
{pane(0, W//2, D, "dark · graphite")}
{pane(W//2, W//2, L, "light · fog")}
</svg>'''
out = pathlib.Path(__file__).parent.parent / "preview.svg"; out.write_text(svg); print(out)
