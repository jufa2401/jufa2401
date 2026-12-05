#!/usr/bin/env python3
"""Generate the profile SVGs (light + dark) into ../assets. No dependencies."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "light": dict(card="#ffffff", band="#f3f5f8", border="#d0d7de", ink="#1f2328", muted="#59636e",
                  line="#8c959f", accent="#c2410c", chip="#eef1f4", chipink="#3d444d", tint="#fdeee3"),
    "dark": dict(card="#151b23", band="#1d242d", border="#30363d", ink="#f0f3f6", muted="#9198a1",
                 line="#6e7681", accent="#ff9650", chip="#222a34", chipink="#c9d1d9", tint="#3a2418"),
}

W, H = 400, 220


def chip_w(t, size=11):
    return round(len(t) * size * 0.58 + 16)


def chips(items, x, y, t, size=11):
    out, cx = [], x
    for text in items:
        w = chip_w(text, size)
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="22" rx="11" fill="{t["chip"]}"/>'
                   f'<text x="{cx + w/2}" y="{y + 15}" text-anchor="middle" font-size="{size}" '
                   f'font-weight="500" fill="{t["chipink"]}">{text}</text>')
        cx += w + 6
    return "".join(out)


def card(title, tagline, chip_items, art, t, label):
    lines = "".join(f'<text x="24" y="{164 + 24*i}" font-size="20" fill="{t["muted"]}">{ln}</text>'
                    for i, ln in enumerate(tagline))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{label}">
<title>{label}</title>
<style>text{{font-family:{FONT}}}</style>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{t["card"]}" stroke="{t["border"]}"/>
<path d="M1 96V13a12 12 0 0 1 12-12h374a12 12 0 0 1 12 12v83z" fill="{t["band"]}"/>
{art}
<text x="24" y="132" font-size="28" font-weight="700" fill="{t["ink"]}">{title}</text>
{lines}
</svg>
'''


def S(t, w=1.8):
    return f'stroke="{t["line"]}" stroke-width="{w}"'


def art_platform(t):
    """Browser window with editor lines and a badge, stacked over three backend slabs."""
    win = (f'<rect x="96" y="12" width="208" height="46" rx="6" fill="{t["card"]}" {S(t)}/>'
           f'<path d="M96 25h208" {S(t, 1.5)}/>'
           f'<circle cx="106" cy="18.5" r="2" fill="{t["line"]}"/><circle cx="114" cy="18.5" r="2" fill="{t["line"]}"/>'
           f'<path d="M110 34h110M110 42h140M110 50h80" stroke="{t["border"]}" stroke-width="3" stroke-linecap="round"/>'
           f'<path d="M268 30l3.3 6.7 7.4 1.1-5.4 5.2 1.3 7.3-6.6-3.5-6.6 3.5 1.3-7.3-5.4-5.2 7.4-1.1z" '
           f'fill="{t["tint"]}" stroke="{t["accent"]}" stroke-width="1.6" stroke-linejoin="round"/>')
    slabs = "".join(
        f'<rect x="128" y="{64 + i*10}" width="144" height="8" rx="4" '
        f'fill="{t["tint"] if i == 0 else t["card"]}" stroke="{t["accent"] if i == 0 else t["line"]}" stroke-width="1.6"/>'
        for i in range(3))
    links = f'<path d="M200 58v6" {S(t, 1.6)} stroke-linecap="round"/>'
    return win + links + slabs


def art_cloud(t):
    """Git branch graph feeding a cluster of pods."""
    git = (f'<path d="M62 20v56M62 36c0 10 16 8 16 20" fill="none" {S(t)} stroke-linecap="round"/>'
           f'<circle cx="62" cy="20" r="5" fill="{t["card"]}" {S(t)}/>'
           f'<circle cx="62" cy="48" r="5" fill="{t["card"]}" {S(t)}/>'
           f'<circle cx="62" cy="76" r="5" fill="{t["card"]}" {S(t)}/>'
           f'<circle cx="78" cy="56" r="5" fill="{t["tint"]}" stroke="{t["accent"]}" stroke-width="1.8"/>')
    arrow = (f'<path d="M96 48h58" fill="none" {S(t, 1.6)} stroke-dasharray="3 4" stroke-linecap="round"/>'
             f'<path d="M150 43l7 5-7 5" fill="none" {S(t, 1.6)} stroke-linecap="round" stroke-linejoin="round"/>')
    cluster = f'<rect x="170" y="14" width="168" height="68" rx="8" fill="{t["card"]}" {S(t)}/>'
    for r in range(2):
        for c in range(5):
            hot = (r, c) in {(0, 1), (1, 3)}
            cluster += (f'<rect x="{184 + c*30}" y="{26 + r*26}" width="20" height="18" rx="4" '
                        f'fill="{t["tint"] if hot else t["band"]}" '
                        f'stroke="{t["accent"] if hot else t["border"]}" stroke-width="1.6"/>')
    return git + arrow + cluster


def art_ai(t):
    """Assistant speech bubble, a keyed link, and the platform block."""
    bubble = (f'<path d="M62 20h82a8 8 0 0 1 8 8v30a8 8 0 0 1-8 8H92l-14 12V66h-16a8 8 0 0 1-8-8V28a8 8 0 0 1 8-8z" '
              f'fill="{t["card"]}" {S(t)} stroke-linejoin="round"/>'
              f'<path d="M110 32l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" fill="{t["tint"]}" stroke="{t["accent"]}" '
              f'stroke-width="1.6" stroke-linejoin="round"/>'
              f'<path d="M72 54h22M72 44h14" stroke="{t["border"]}" stroke-width="3" stroke-linecap="round"/>')
    link = (f'<path d="M154 46h30M216 46h30" {S(t, 1.6)} stroke-linecap="round" stroke-dasharray="3 4"/>'
            f'<rect x="184" y="36" width="32" height="22" rx="5" fill="{t["tint"]}" stroke="{t["accent"]}" stroke-width="1.8"/>'
            f'<path d="M193 36v-5a7 7 0 0 1 14 0v5" fill="none" stroke="{t["accent"]}" stroke-width="1.8"/>'
            f'<circle cx="200" cy="47" r="2.4" fill="{t["accent"]}"/>')
    block = f'<rect x="246" y="18" width="92" height="56" rx="8" fill="{t["card"]}" {S(t)}/>'
    for r in range(2):
        for c in range(3):
            block += (f'<rect x="{258 + c*26}" y="{29 + r*21}" width="18" height="14" rx="3" '
                      f'fill="{t["band"]}" stroke="{t["border"]}" stroke-width="1.4"/>')
    return bubble + link + block



CARDS = {
    "connect-platform": dict(
        title="Connect platform",
        tagline=["Full-stack product engineering", "C#/.NET · TypeScript · Angular"],
        chips=["C#/.NET", "Angular", "TypeScript"], art=art_platform,
        label="Connect platform: full-stack product engineering with C#/.NET, TypeScript and Angular."),
    "cloud-kubernetes": dict(
        title="Cloud &amp; Kubernetes",
        tagline=["AKS on Azure", "GitOps with Flux · Helm"],
        chips=["Azure", "Kubernetes", "Flux", "Helm"], art=art_cloud,
        label="Cloud and Kubernetes: AKS on Azure, GitOps with Flux and Helm."),
    "ai-integrations": dict(
        title="AI integrations",
        tagline=["MCP server for AI assistants", "OAuth sign-in"],
        chips=["MCP", "OAuth", "AI tooling"], art=art_ai,
        label="AI integrations: MCP server for AI assistants with OAuth sign-in."),
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for mode, t in THEMES.items():
        for name, c in CARDS.items():
            (OUT / f"{name}-{mode}.svg").write_text(card(c["title"], c["tagline"], c["chips"], c["art"](t), t, c["label"]))
    print("ok")
