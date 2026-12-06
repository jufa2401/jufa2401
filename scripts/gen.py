#!/usr/bin/env python3
"""Generate the three profile SVGs (light + dark) into ../assets. No dependencies.

All three are 560 px wide: at phone width GitHub scales them to ~0.55, so every text size is >= 20 px
(>= 11 px effective). Facts come from the CV (career-ops/cv.md); see OWNER-INPUTS.md for the few that do not.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
W = 560

THEMES = {
    "light": dict(card="#ffffff", band="#f3f5f8", border="#d0d7de", ink="#1f2328", muted="#59636e",
                  line="#8c959f", accent="#c2410c", tint="#fdeee3"),
    "dark": dict(card="#151b23", band="#1d242d", border="#30363d", ink="#f0f3f6", muted="#9198a1",
                 line="#6e7681", accent="#ff9650", tint="#3a2418"),
}


def svg(h, label, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'role="img" aria-label="{label}">\n<title>{label}</title>\n'
            f'<style>text{{font-family:{FONT}}}</style>\n'
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{h-1}" rx="12" fill="{t["card"]}" stroke="{t["border"]}"/>\n'
            f'{body}\n</svg>\n')


def text(x, y, s, size, fill, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{s}</text>')


# ---------------------------------------------------------------- icons (24 px grid, one accent per icon)
def icon(name, t):
    L = f'fill="none" stroke="{t["line"]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'
    A = f'fill="none" stroke="{t["accent"]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'
    AF = f'fill="{t["accent"]}"'
    return {
        "backend": (f'<rect x="3" y="3" width="18" height="5.2" rx="1.6" {A}/>'
                    f'<rect x="3" y="9.4" width="18" height="5.2" rx="1.6" {L}/>'
                    f'<rect x="3" y="15.8" width="18" height="5.2" rx="1.6" {L}/>'),
        "frontend": (f'<rect x="3" y="4" width="18" height="16" rx="2.4" {L}/><path d="M3 9h18" {L}/>'
                     f'<circle cx="6.4" cy="6.5" r="1" {AF}/><path d="M9 13.5l-2 2 2 2M15 13.5l2 2-2 2" {A}/>'),
        "cloud": (f'<path d="M6.5 18.5a4 4 0 0 1-.6-7.95 6 6 0 0 1 11.5-1.3 4.7 4.7 0 0 1 .1 9.25z" {L}/>'
                  f'<path d="M12 11.5v4M10 13.5h4" {A}/>'),
        "delivery": (f'<circle cx="6" cy="5.5" r="2.2" {L}/><circle cx="6" cy="18.5" r="2.2" {L}/>'
                     f'<path d="M6 7.7v8.6" {L}/><circle cx="18" cy="8.5" r="2.2" {A}/>'
                     f'<path d="M18 10.7a5.5 5.5 0 0 1-5.5 5.5H6" {L}/>'),
        "data": (f'<ellipse cx="12" cy="6" rx="8" ry="3" {A}/>'
                 f'<path d="M4 6v12c0 1.66 3.58 3 8 3s8-1.34 8-3V6M4 12c0 1.66 3.58 3 8 3s8-1.34 8-3" {L}/>'),
        "ai": (f'<path d="M10 3.5l1.9 5.6 5.6 1.9-5.6 1.9L10 18.5l-1.9-5.6L2.5 11l5.6-1.9z" '
               f'fill="{t["tint"]}" stroke="{t["accent"]}" stroke-width="1.7" stroke-linejoin="round"/>'
               f'<path d="M18.5 3v4M16.5 5h4M18.5 15.5v4M16.5 17.5h4" {L}/>'),
        "lead": (f'<circle cx="9" cy="8" r="3.2" {A}/><path d="M3 19.5c0-3.3 2.7-6 6-6s6 2.7 6 6" {A}/>'
                 f'<circle cx="17.5" cy="9" r="2.4" {L}/><path d="M17 13.6c2.4.3 4.2 2.2 4.2 4.9" {L}/>'),
    }[name]


# ---------------------------------------------------------------- 1. at a glance
GLANCE = [  # CV: 7+ years, lead since Jul 2023, joined May 2020 as one of the first engineers
    ("7+", "years building", "enterprise SaaS"),
    ("2023", "promoted to", "lead developer"),
    ("2020", "joined as an", "early engineer"),
]
import json
DATA = json.loads((OUT.parent / "data" / "commits-per-year.json").read_text())["years"]
CHART_YEARS = list(range(2020, 2027))  # Consensus years; 2016-19 stay in the JSON only
COMMITS = {y: DATA[str(y)]["commits"] for y in CHART_YEARS}
DAYS = {y: DATA[str(y)]["active_days"] for y in CHART_YEARS}
CHART_MAX = 2500   # bars are linear up to this; a larger year is drawn full height with a break mark
GLANCE_LABEL = ("At a glance: 7+ years building enterprise SaaS; lead developer since 2023; "
                "joined Consensus in 2020 as an early engineer. Commits per year across GitLab and GitHub: "
                + ", ".join(f"{y} {COMMITS[y]:,}" for y in CHART_YEARS)
                + f". {sum(COMMITS.values()):,} in total; the 2026 bar, labelled AI-assisted (agentic workflows), is cut to fit. "
                + "Counted from May 2020; earlier employers used on-premises Git with no records available. Active days per year (days with at least one commit): "
                + ", ".join(f"{y} {DAYS[y]}" for y in CHART_YEARS) + ".")


def glance(t):
    col, out = W / 3, []
    for i, (n, l1, l2) in enumerate(GLANCE):
        x = round(i * col + 26)
        if i:
            out.append(f'<path d="M{round(i*col)} 22V94" stroke="{t["border"]}" stroke-width="1.2"/>')
        out += [text(x, 56, n, 38, t["accent"], 700),
                text(x, 80, l1, 20, t["muted"]), text(x, 102, l2, 20, t["muted"])]
    # commits-per-year chart (non-merge commits, deduped across GitLab + GitHub)
    out.append(f'<path d="M0 124H{W}" stroke="{t["border"]}" stroke-width="1.2"/>')
    out.append(text(26, 160, "Commits per year", 22, t["ink"], 700))
    out.append(text(26, 186, "active days below each year", 17, t["muted"]))
    out.append(text(W - 26, 160, f"{sum(COMMITS.values()):,} since 2020", 20, t["muted"], 400, "end"))
    base, hmax, bw = 336, 112, 46
    slot = (W - 52) / len(CHART_YEARS)
    for i, y in enumerate(CHART_YEARS):
        v = COMMITS[y]
        cx = round(26 + slot * i + slot / 2)
        cut = v > CHART_MAX
        h = hmax if cut else max(2, round(v / CHART_MAX * (hmax - 12)))
        top = base - h
        out.append(f'<rect x="{cx - bw // 2}" y="{top}" width="{bw}" height="{h}" rx="3" fill="{t["accent"]}"/>')
        if cut:  # break mark: two card-coloured slanted gaps
            for dy in (38, 48):
                out.append(f'<path d="M{cx - bw // 2 - 3} {top + dy + 6}L{cx + bw // 2 + 3} {top + dy - 6}" '
                           f'stroke="{t["card"]}" stroke-width="4"/>')
        out.append(text(cx, top - 8, f"{v:,}", 20, t["ink"], 700, "middle"))
        out.append(text(cx, base + 28, ("2020*" if y == 2020 else y), 20, t["muted"], 400, "middle"))
        out.append(text(cx, base + 52, f"{DAYS[y]} d", 17, t["muted"], 600, "middle"))
        if y == 2026:  # most 2026 commits come from agentic, AI-assisted workflows
            out.append(text(min(cx, W - 26 - 48), base + 76, "AI-assisted", 17, t["accent"], 600, "middle"))
    out.append(f'<path d="M26 {base}H{W-26}" stroke="{t["line"]}" stroke-width="1.2"/>')
    return svg(base + 88, GLANCE_LABEL, "\n".join(out), t)


# ---------------------------------------------------------------- 2. what I work on
STACK = [  # icon, title, two lines
    ("backend", "Backend", "C# 14 · .NET 10 · EF Core", "ASP.NET Core · SignalR"),
    ("frontend", "Frontend", "TypeScript · Angular", "Full-stack, end to end"),
    ("cloud", "Cloud &amp; IaC", "Azure · AKS · Terraform", "Service Bus · Key Vault"),
    ("delivery", "Delivery", "GitLab CI/CD · Helm · Flux", "OpenTelemetry · Grafana"),
    ("data", "Data", "PostgreSQL · SQL Server", "Redis · Cube.js · dbt"),
    ("ai", "AI engineering", "AI-assisted development", "Agentic workflows · MCP"),
    ("lead", "Leadership", "Technical leadership", "Hiring &amp; interviews"),
]
STACK_LABEL = ("What I work on: Backend: C# 14, .NET 10, EF Core, ASP.NET Core, SignalR. "
               "Frontend: TypeScript and Angular, full-stack end to end. "
               "Cloud and IaC: Azure, AKS, Terraform, Service Bus, Key Vault. "
               "Delivery: GitLab CI/CD, Helm, Flux, OpenTelemetry, Grafana. "
               "Data: PostgreSQL, SQL Server, Redis, Cube.js, dbt. "
               "AI engineering: AI-assisted development, agentic workflows, MCP. "
               "Leadership: technical leadership, hiring and technical interviews.")
ROW = 66


def stack(t):
    out, pad = [], 14
    for i, (ic, title, l1, l2) in enumerate(STACK):
        y = pad + i * ROW
        if i:
            out.append(f'<path d="M24 {y}H{W-24}" stroke="{t["border"]}" stroke-width="1"/>')
        out.append(f'<g transform="translate(24 {y + 14}) scale(1.6)">{icon(ic, t)}</g>')
        out.append(text(76, y + 39, title, 22, t["ink"], 700))
        out.append(text(262, y + 28, l1, 20, t["ink"]))
        out.append(text(262, y + 53, l2, 20, t["muted"]))
    return svg(pad * 2 + len(STACK) * ROW, STACK_LABEL, "\n".join(out), t)


# ---------------------------------------------------------------- 3. experience timeline
TIMELINE = [  # year, title, subtitle, kind (n normal, c consensus start, l lead)
    ("2016–20", "DTU · B.Eng.", "Thesis: Microservices &amp; Kubernetes", "n"),
    ("2018", "San José State University", "Study abroad · CS &amp; Business", "n"),
    ("2019", "Nexta.io", "Automation Specialist · .NET Core", "n"),
    ("Jan 2020", "IT Minds", "Software Developer · Angular · .NET", "n"),
    ("May 2020", "Consensus: early engineer", "Core platform · AKS · Terraform", "c"),
    ("Jul 2023", "Lead Software Developer", "Technical lead · agentic workflows", "l"),
]
TIMELINE_LABEL = ("Experience timeline: 2016 to 2020 B.Eng. at DTU, thesis on microservices and Kubernetes. "
                  "2018 study abroad at San José State University. 2019 Automation Specialist at Nexta.io. "
                  "January 2020 Software Developer at IT Minds. May 2020 early engineer at Consensus, building the core "
                  "platform on AKS with Terraform. July 2023 Lead Software Developer, technical lead for agentic workflows.")
TROW, TTOP, RAIL = 72, 40, 142


def timeline(t):
    out = []
    ys = [TTOP + i * TROW for i in range(len(TIMELINE))]
    ci = next(i for i, e in enumerate(TIMELINE) if e[3] == "c")
    out.append(f'<path d="M{RAIL} {ys[0]}V{ys[ci]}" stroke="{t["line"]}" stroke-width="2"/>')
    out.append(f'<path d="M{RAIL} {ys[ci]}V{ys[-1]}" stroke="{t["accent"]}" stroke-width="3"/>')
    out.append(f'<path d="M{RAIL} {ys[-1]}V{ys[-1] + 34}" stroke="{t["accent"]}" stroke-width="3" '
               f'stroke-dasharray="2 7" stroke-linecap="round"/>')
    for (yr, title, sub, kind), y in zip(TIMELINE, ys):
        hot = kind != "n"
        if kind == "l":
            out.append(f'<circle cx="{RAIL}" cy="{y}" r="9" fill="{t["accent"]}"/>')
        else:
            out.append(f'<circle cx="{RAIL}" cy="{y}" r="7" fill="{t["card"]}" '
                       f'stroke="{t["accent"] if hot else t["line"]}" stroke-width="3"/>')
        out.append(text(RAIL - 24, y + 7, yr, 20, t["accent"] if hot else t["muted"], 700, "end"))
        out.append(text(RAIL + 28, y + 6, title, 22, t["ink"], 700))
        out.append(text(RAIL + 28, y + 30, sub, 20, t["muted"]))
    return svg(ys[-1] + 56, TIMELINE_LABEL, "\n".join(out), t)


ASSETS = {"glance": glance, "stack": stack, "timeline": timeline}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for mode, t in THEMES.items():
        for name, fn in ASSETS.items():
            (OUT / f"{name}-{mode}.svg").write_text(fn(t))
    import re
    rd = OUT.parent / "README.md"
    rd.write_text(re.sub(r'(assets/glance-light\.svg" width="560" alt=")[^"]*', lambda m: m.group(1) + GLANCE_LABEL, rd.read_text()))
    print("ok")
