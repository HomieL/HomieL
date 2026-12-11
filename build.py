#!/usr/bin/env python3
"""Generate the profile's SVG components in light and dark variants.

One design system (palette, type, radii, chips) drives every component, so the
whole page stays consistent. Run `python build.py` and commit assets/.
"""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent / "assets"

SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "light": {
        "bg": "#FFFFFF", "surface": "#F7F7FB", "border": "#E4E4EE", "dot": "#D9D9E6",
        "text": "#14121F", "muted": "#5E5B70", "faint": "#9A97AB",
        "accent": "#6D5DFC", "coral": "#F2643D", "green": "#12A150", "on_accent": "#FFFFFF",
        "code_bg": "#14121F", "code_text": "#E8E6F5",
    },
    "dark": {
        "bg": "#0D1117", "surface": "#141A23", "border": "#2A3140", "dot": "#232A37",
        "text": "#EDEBFA", "muted": "#A3A0B8", "faint": "#6E6B82",
        "accent": "#8B7DFF", "coral": "#FF8059", "green": "#3FD17C", "on_accent": "#0D1117",
        "code_bg": "#0A0E14", "code_text": "#E8E6F5",
    },
}

PROJECT_COLORS = {"violet": "accent", "coral": "coral", "green": "green"}


def text_width(text: str, size: float, mono: bool = False) -> float:
    """Rough advance width; only used for layout of chips and asserts."""
    return len(text) * size * (0.61 if mono else 0.53)


def doc(width: int, height: int, title: str, desc: str, body: str, t: dict, css: str = "") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{escape(desc)}</desc>
<style>
text {{ font-family: {SANS}; fill: {t['text']}; }}
.mono, .mono text {{ font-family: {MONO}; white-space: pre; }}
.muted {{ fill: {t['muted']}; }}
.faint {{ fill: {t['faint']}; }}
{css}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
{body}
</svg>
"""


def chip(x: float, y: float, label: str, t: dict, color: str | None = None, size: float = 12.5,
         height: int = 28, filled: bool = False) -> tuple[str, float]:
    width = text_width(label, size, mono=True) + 24
    stroke = color or t["border"]
    if filled:
        rect = f'<rect x="{x}" y="{y}" width="{width:.0f}" height="{height}" rx="{height / 2}" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-opacity="0.45"/>'
        fill = color
    else:
        rect = f'<rect x="{x}" y="{y}" width="{width:.0f}" height="{height}" rx="{height / 2}" fill="{t["bg"]}" stroke="{stroke}"/>'
        fill = t["muted"]
    label_svg = (f'<text x="{x + width / 2:.1f}" y="{y + height / 2 + size * 0.36:.1f}" text-anchor="middle" '
                 f'class="mono" font-size="{size}" style="fill:{fill}">{escape(label)}</text>')
    return rect + label_svg, width


# --- hero ------------------------------------------------------------------

def hero(t: dict) -> str:
    w, h = 880, 340
    name_x, name_y, name_w = 56, 136, 300
    box = (name_x - 12, name_y - 52, name_w + 24, 70)
    bx, by, bw, bh = box
    handles = "".join(
        f'<rect x="{cx - 4}" y="{cy - 4}" width="8" height="8" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="1.5"/>'
        for cx, cy in ((bx, by), (bx + bw, by), (bx, by + bh), (bx + bw, by + bh))
    )
    dims = f"{bw} × {bh}"
    dims_w = text_width(dims, 11, mono=True) + 14

    chips_svg, cx = "", 56
    open_chip, wd = chip(cx, 276, "    Open to Summer 2027 SDE internships", t, color=t["green"], filled=True)
    chips_svg += open_chip + f'<circle class="pulse" cx="{cx + 18}" cy="290" r="4" fill="{t["green"]}"/>'
    cx += wd + 10
    for label in ("M.S. CS · Northeastern · 4.0", "SF Bay Area"):
        c, wd = chip(cx, 276, label, t)
        chips_svg += c
        cx += wd + 10
    assert cx < w - 30, cx

    # Design <-> Code widget
    px, py, pw, ph = 596, 56, 244, 196
    seg_w = (pw - 24) / 2
    widget = f"""
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="16" fill="{t['bg']}" stroke="{t['border']}"/>
<rect x="{px + 12}" y="{py + 12}" width="{pw - 24}" height="30" rx="9" fill="{t['surface']}" stroke="{t['border']}"/>
<rect class="knob" x="{px + 15}" y="{py + 15}" width="{seg_w - 6}" height="24" rx="7" fill="{t['accent']}"/>
<text class="lblA" x="{px + 12 + seg_w / 2}" y="{py + 32}" text-anchor="middle" font-size="12.5" font-weight="600">Design</text>
<text class="lblB" x="{px + 12 + seg_w * 1.5}" y="{py + 32}" text-anchor="middle" font-size="12.5" font-weight="600">Code</text>
<g class="viewA">
  <rect x="{px + 14}" y="{py + 54}" width="{pw - 28}" height="58" rx="10" fill="{t['accent']}" fill-opacity="0.10"/>
  <path d="M{px + 30} {py + 102} l22 -26 l16 16 l10 -10 l20 20 z" fill="{t['accent']}" fill-opacity="0.45"/>
  <circle cx="{px + pw - 44}" cy="{py + 72}" r="8" fill="{t['coral']}" fill-opacity="0.7"/>
  <rect x="{px + 14}" y="{py + 124}" width="150" height="10" rx="5" fill="{t['text']}" fill-opacity="0.78"/>
  <rect x="{px + 14}" y="{py + 142}" width="{pw - 60}" height="8" rx="4" fill="{t['faint']}" fill-opacity="0.6"/>
  <rect x="{px + 14}" y="{py + 158}" width="104" height="8" rx="4" fill="{t['faint']}" fill-opacity="0.6"/>
  <rect x="{px + pw - 104}" y="{py + 154}" width="90" height="28" rx="14" fill="{t['accent']}"/>
  <text x="{px + pw - 59}" y="{py + 172}" text-anchor="middle" font-size="11.5" font-weight="600" style="fill:{t['on_accent']}">Diagnose</text>
</g>
<g class="viewB">
  <rect x="{px + 12}" y="{py + 52}" width="{pw - 24}" height="{ph - 64}" rx="10" fill="{t['code_bg']}"/>
  <g class="mono" font-size="11">
    <text x="{px + 24}" y="{py + 74}" style="fill:{t['code_text']}"><tspan style="fill:{t['green']}">$</tspan> holmes ask "why is</text>
    <text x="{px + 24}" y="{py + 91}" style="fill:{t['code_text']}">  gpu-train pending?"</text>
    <text x="{px + 24}" y="{py + 113}" style="fill:{t['faint']}">✓ kueue_find_workload</text>
    <text x="{px + 24}" y="{py + 130}" style="fill:{t['code_text']}">  QuotaReserved=False</text>
    <text x="{px + 24}" y="{py + 152}" style="fill:{t['coral']}">→ needs 3 GPUs,</text>
    <text x="{px + 24}" y="{py + 169}" style="fill:{t['coral']}">  ClusterQueue has 2</text>
  </g>
</g>"""

    cursor = f"""
<g class="cursor">
  <path d="M0 0 L0 17 L4.6 12.6 L8 20 L10.6 18.8 L7.3 11.6 L13 11.6 Z" fill="{t['coral']}" stroke="#FFFFFF" stroke-width="1.2" stroke-linejoin="round"/>
  <rect x="12" y="18" width="56" height="20" rx="6" fill="{t['coral']}"/>
  <text x="40" y="32" text-anchor="middle" font-size="11" font-weight="600" style="fill:#FFFFFF">Adalyn</text>
</g>"""

    css = f"""
.cursor {{ animation: travel 10s ease-in-out infinite; }}
@keyframes travel {{
  0%, 12% {{ transform: translate(382px, 138px); }}
  34%, 44% {{ transform: translate({px + 12 + seg_w * 1.5 + 6:.0f}px, {py + 24}px); }}
  39% {{ transform: translate({px + 12 + seg_w * 1.5 + 6:.0f}px, {py + 24}px) scale(0.86); }}
  66%, 100% {{ transform: translate(382px, 138px); }}
}}
.knob {{ animation: knob 10s ease-in-out infinite; }}
@keyframes knob {{ 0%, 38% {{ transform: translateX(0); }} 42%, 88% {{ transform: translateX({seg_w:.0f}px); }} 92%, 100% {{ transform: translateX(0); }} }}
.viewA {{ animation: viewA 10s ease-in-out infinite; }}
.viewB {{ animation: viewB 10s ease-in-out infinite; opacity: 0; }}
@keyframes viewA {{ 0%, 38% {{ opacity: 1; }} 42%, 88% {{ opacity: 0; }} 92%, 100% {{ opacity: 1; }} }}
@keyframes viewB {{ 0%, 38% {{ opacity: 0; }} 42%, 88% {{ opacity: 1; }} 92%, 100% {{ opacity: 0; }} }}
.lblA {{ animation: lblA 10s ease-in-out infinite; fill: {t['on_accent']}; }}
.lblB {{ animation: lblB 10s ease-in-out infinite; fill: {t['muted']}; }}
@keyframes lblA {{ 0%, 38% {{ fill: {t['on_accent']}; }} 42%, 88% {{ fill: {t['muted']}; }} 92%, 100% {{ fill: {t['on_accent']}; }} }}
@keyframes lblB {{ 0%, 38% {{ fill: {t['muted']}; }} 42%, 88% {{ fill: {t['on_accent']}; }} 92%, 100% {{ fill: {t['muted']}; }} }}
.pulse {{ animation: pulse 2s ease-in-out infinite; transform-origin: {56 + 18}px 290px; }}
@keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
"""

    body = f"""
<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t['dot']}"/></pattern>
<clipPath id="frame"><rect width="{w}" height="{h}" rx="22"/></clipPath></defs>
<g clip-path="url(#frame)">
<rect width="{w}" height="{h}" fill="{t['surface']}"/>
<rect width="{w}" height="{h}" fill="url(#dots)"/>
</g>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22" fill="none" stroke="{t['border']}"/>
<text x="44" y="44" class="mono faint" font-size="12">▢ adalyn-lou / profile</text>
<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{t['accent']}" fill-opacity="0.05" stroke="{t['accent']}" stroke-width="1.5"/>
{handles}
<text x="{name_x}" y="{name_y}" font-size="54" font-weight="800" textLength="{name_w}" lengthAdjust="spacingAndGlyphs" letter-spacing="-1">Adalyn Lou</text>
<rect x="{bx + bw / 2 - dims_w / 2:.1f}" y="{by + bh + 8}" width="{dims_w:.0f}" height="20" rx="5" fill="{t['accent']}"/>
<text x="{bx + bw / 2:.1f}" y="{by + bh + 22}" text-anchor="middle" class="mono" font-size="11" style="fill:{t['on_accent']}">{dims}</text>
<text x="56" y="206" font-size="23" font-weight="700">Product designer <tspan style="fill:{t['accent']}">→</tspan> software engineer</text>
<text x="56" y="236" class="muted" font-size="15.5">I build AI agents and the tooling under them,</text>
<text x="56" y="258" class="muted" font-size="15.5">and I still sweat the UX.</text>
{chips_svg}
{widget}
{cursor}
"""
    return doc(w, h, "Adalyn Lou: product designer turned software engineer",
               "Adalyn Lou builds AI agents and the tooling under them. M.S. Computer Science at Northeastern, GPA 4.0, "
               "San Francisco Bay Area, open to Summer 2027 SDE internships.", body, t, css)


# --- principles ------------------------------------------------------------

PRINCIPLES = [
    ("01", "Design the failure path first",
     ["Users meet a system when it breaks.", "My tools say why it broke, and", "show the evidence."],
     "→ holmesgpt-kueue-toolset"),
    ("02", "Make the model earn trust",
     ["Schemas, validation, and state the", "model can't write to. The LLM", "proposes; the app decides."],
     "→ tcf-french-agent"),
    ("03", "Measure, don't assume",
     ["Every claim ships with a test or a", "metric, and the known gaps are", "written down too."],
     "→ 125 tests, injection included"),
]


def principles(t: dict) -> str:
    w, h, gap = 880, 214, 16
    cw = (w - 2 * gap) / 3
    body = ""
    for i, (num, title, lines, proof) in enumerate(PRINCIPLES):
        x = i * (cw + gap)
        color = (t["accent"], t["coral"], t["green"])[i]
        body += f'<rect x="{x + 0.5:.1f}" y="0.5" width="{cw - 1:.1f}" height="{h - 1}" rx="18" fill="{t["surface"]}" stroke="{t["border"]}"/>'
        body += f'<rect x="{x + 22:.1f}" y="24" width="34" height="22" rx="6" fill="{color}" fill-opacity="0.14"/>'
        body += f'<text x="{x + 39:.1f}" y="39.5" text-anchor="middle" class="mono" font-size="12" font-weight="700" style="fill:{color}">{num}</text>'
        body += f'<text x="{x + 22:.1f}" y="78" font-size="17" font-weight="700">{escape(title)}</text>'
        for j, line in enumerate(lines):
            assert text_width(line, 13) < cw - 36, line
            body += f'<text x="{x + 22:.1f}" y="{106 + j * 21}" class="muted" font-size="13">{escape(line)}</text>'
        body += f'<text x="{x + 22:.1f}" y="{h - 24}" class="mono" font-size="11.5" style="fill:{color}">{escape(proof)}</text>'
    return doc(w, h, "How I work",
               "; ".join(f"{p[1]}: {' '.join(p[2])}" for p in PRINCIPLES), body, t)


# --- project cards ---------------------------------------------------------

def glyph(kind: str, x: float, y: float, c: str) -> str:
    s = f'stroke="{c}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "hex":
        return (f'<path d="M{x+22} {y+8} L{x+34} {y+15} L{x+34} {y+29} L{x+22} {y+36} L{x+10} {y+29} L{x+10} {y+15} Z" {s}/>'
                f'<path d="M{x+16} {y+22} l4 4 l8 -8" {s}/>')
    if kind == "bubble":
        return (f'<path d="M{x+10} {y+12} h24 a3 3 0 0 1 3 3 v12 a3 3 0 0 1 -3 3 h-14 l-6 5 v-5 h-4 a3 3 0 0 1 -3 -3 v-12 a3 3 0 0 1 3 -3 z" {s}/>'
                f'<path d="M{x+16} {y+20} h12" {s}/>')
    if kind == "window":
        return (f'<rect x="{x+9}" y="{y+11}" width="26" height="20" rx="3" {s}/>'
                f'<path d="M{x+9} {y+17} h26 M{x+17} {y+36} h10 M{x+22} {y+31} v5" {s}/>')
    if kind == "steps":
        return (f'<circle cx="{x+13}" cy="{y+30}" r="3.5" {s}/><circle cx="{x+22}" cy="{y+14}" r="3.5" {s}/>'
                f'<circle cx="{x+31}" cy="{y+30}" r="3.5" {s}/><path d="M{x+15} {y+27} l5 -9 M{x+24} {y+17} l5 10" {s}/>')
    if kind == "star":
        return f'<path d="M{x+22} {y+9} l3.8 7.8 l8.6 1.2 l-6.2 6 l1.5 8.5 l-7.7 -4 l-7.7 4 l1.5 -8.5 l-6.2 -6 l8.6 -1.2 z" {s}/>'
    if kind == "prompt":
        return f'<rect x="{x+8}" y="{y+10}" width="28" height="24" rx="4" {s}/><path d="M{x+14} {y+18} l5 4 l-5 4 M{x+22} {y+27} h8" {s}/>'
    raise ValueError(kind)


PROJECTS = [
    {
        "slug": "holmesgpt-kueue-toolset", "category": "AI SRE · KUBERNETES", "color": "violet", "glyph": "hex",
        "lines": ["Teaches HolmesGPT, an open-source AI SRE agent,",
                  "to explain why Kueue GPU and batch jobs are",
                  "stuck, citing the exact evidence."],
        "chips": ["6 failure modes", "125 tests", "read-only RBAC"], "live": False,
    },
    {
        "slug": "tcf-french-agent", "category": "AI AGENT · FULL-STACK", "color": "coral", "glyph": "bubble",
        "lines": ["Adaptive TCF Canada exam coach with a persistent",
                  "learner model, spaced review and Claude-graded",
                  "writing. Next.js on Vercel with Neon Postgres."],
        "chips": ["63 lessons", "3,956 words", "LLM spend caps"], "live": True,
    },
    {
        "slug": "adalyn-interview-prep", "category": "DESKTOP APP · RUST", "color": "green", "glyph": "window",
        "lines": ["Tauri desktop coach: coding and OOD practice,",
                  "resume deep dives, and an interviewer → coach →",
                  "grader LLM workflow with layered JSON recovery."],
        "chips": ["Tauri 2 + Rust", "3 LLM providers", "17 problems"], "live": False,
    },
    {
        "slug": "trace-run", "category": "VISUALIZER · VANILLA JS", "color": "violet", "glyph": "steps",
        "lines": ["Step through interview algorithms line by line",
                  "while a little robot guide explains each step.",
                  "No build step; keyboard and voice controls."],
        "chips": ["11 problems", "line by line", "text-to-speech"], "live": True,
    },
    {
        "slug": "algo-quest", "category": "LEARNING GAME", "color": "coral", "glyph": "star",
        "lines": ["Duolingo-style algorithm lessons with hearts",
                  "and XP, plus a playground that draws the",
                  "recursion tree of your Python."],
        "chips": ["hearts + XP", "recursion trees", "LC 496 finale"], "live": True,
    },
    {
        "slug": "sde-interview-prep", "category": "CLAUDE CODE WORKFLOW", "color": "green", "glyph": "prompt",
        "lines": ["An interview coach that lives in Claude Code:",
                  "daily plans, timed mocks, solution reviews and",
                  "a cheat-sheet site on GitHub Pages."],
        "chips": ["5 slash commands", "45-min mocks", "Pages site"], "live": True,
    },
]


def card(p: dict, t: dict) -> str:
    w, h = 430, 236
    c = t[PROJECT_COLORS[p["color"]]]
    body = f"""
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="{t['surface']}" stroke="{t['border']}"/>
<rect x="24" y="24" width="44" height="44" rx="12" fill="{c}" fill-opacity="0.13"/>
{glyph(p['glyph'], 24, 24, c)}
<text x="84" y="41" class="mono faint" font-size="11" letter-spacing="0.6">{escape(p['category'])}</text>
<text x="84" y="64" font-size="20" font-weight="700">{escape(p['slug'])}</text>
<text x="{w - 28}" y="44" text-anchor="end" font-size="20" class="faint">↗</text>
"""
    assert 84 + text_width(p["slug"], 20) < w - 60, p["slug"]
    if p["live"]:
        body += (f'<rect x="{w - 108}" y="28" width="56" height="22" rx="11" fill="{t["green"]}" fill-opacity="0.13"/>'
                 f'<circle cx="{w - 95}" cy="39" r="3.5" fill="{t["green"]}"/>'
                 f'<text x="{w - 71}" y="43" text-anchor="middle" class="mono" font-size="10.5" font-weight="700" style="fill:{t["green"]}">LIVE</text>')
    for i, line in enumerate(p["lines"]):
        assert text_width(line, 14) < w - 48, line
        body += f'<text x="24" y="{106 + i * 22}" class="muted" font-size="14">{escape(line)}</text>'
    x = 24
    for label in p["chips"]:
        c_svg, cw = chip(x, 184, label, t, size=11.5, height=26)
        body += c_svg
        x += cw + 8
    assert x < w - 16, p["chips"]
    return doc(w, h, p["slug"], f"{p['category']}. {' '.join(p['lines'])} {', '.join(p['chips'])}.", body, t)


# --- timeline --------------------------------------------------------------

TIMELINE = [
    ("2015", "UC San Diego", "B.S. Cognitive Science (HCI)", "design"),
    ("2019", "Pratt Institute", "M.S. Info Experience Design", "design"),
    ("2020", "Slang.AI", "Conversation Designer", "design"),
    ("2021", "Comcast / Xfinity", "Product Designer", "design"),
    ("2021", "Designity", "AI telemetry UX, freelance", "design"),
    ("2024", "Dabbers", "UX/UI · Shopify frontend", "design"),
    ("2026", "Northeastern", "M.S. CS · GPA 4.0", "eng"),
    ("2027", "Your team?", "SDE Intern, Summer 2027", "next"),
]


def timeline(t: dict) -> str:
    w, h, line_y = 880, 250, 132
    step, start = 100, 90
    split = start + step * 5.5
    body = f"""
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="{t['surface']}" stroke="{t['border']}"/>
<text x="28" y="32" class="mono" font-size="11" font-weight="700" letter-spacing="0.8" style="fill:{t['coral']}">DESIGN · 2015–2026</text>
<text x="{split + 14}" y="32" class="mono" font-size="11" font-weight="700" letter-spacing="0.8" style="fill:{t['accent']}">ENGINEERING · 2026 →</text>
<line x1="40" y1="{line_y}" x2="{split}" y2="{line_y}" stroke="{t['coral']}" stroke-width="3" stroke-linecap="round"/>
<line x1="{split}" y1="{line_y}" x2="{w - 40}" y2="{line_y}" stroke="{t['accent']}" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 0"/>
"""
    for i, (year, org, role, phase) in enumerate(TIMELINE):
        x = start + i * step
        c = t["coral"] if phase == "design" else t["accent"]
        above = i % 2 == 0
        assert text_width(role, 12) / 2 < (step * 2 - 12) / 2, role
        y0 = line_y - 74 if above else line_y + 34
        tick = (f'<line x1="{x}" y1="{line_y - 12}" x2="{x}" y2="{line_y - 24}" stroke="{t["border"]}" stroke-width="1.5"/>' if above
                else f'<line x1="{x}" y1="{line_y + 12}" x2="{x}" y2="{line_y + 22}" stroke="{t["border"]}" stroke-width="1.5"/>')
        body += tick
        if phase == "next":
            body += f'<circle class="ring" cx="{x}" cy="{line_y}" r="9" fill="none" stroke="{c}" stroke-width="2"/>'
            body += f'<circle cx="{x}" cy="{line_y}" r="7" fill="{t["bg"]}" stroke="{c}" stroke-width="2.5" stroke-dasharray="3 3"/>'
        else:
            body += f'<circle cx="{x}" cy="{line_y}" r="7" fill="{t["bg"]}" stroke="{c}" stroke-width="3"/>'
        body += f'<text x="{x}" y="{y0}" text-anchor="middle" class="mono" font-size="11.5" font-weight="700" style="fill:{c}">{year}</text>'
        body += f'<text x="{x}" y="{y0 + 20}" text-anchor="middle" font-size="14" font-weight="700">{escape(org)}</text>'
        body += f'<text x="{x}" y="{y0 + 38}" text-anchor="middle" class="muted" font-size="12">{escape(role)}</text>'
    css = f"""
.ring {{ animation: ring 2.4s ease-out infinite; transform-origin: {start + 7 * step}px {line_y}px; }}
@keyframes ring {{ 0% {{ transform: scale(1); opacity: 0.9; }} 100% {{ transform: scale(2.4); opacity: 0; }} }}
"""
    return doc(w, h, "From pixels to production",
               "; ".join(f"{y} {o}, {r}" for y, o, r, _ in TIMELINE), body, t, css)


# --- toolbox ---------------------------------------------------------------

TOOLBOX = [
    ("DESIGN", "coral", ["Figma", "Design systems", "Interaction design", "Conversation design", "Product analytics"]),
    ("AI", "accent", ["LLM tool calling", "RAG", "MCP", "Agent orchestration", "LLM evals"]),
    ("INFRA", "accent", ["Kubernetes", "Kueue", "AWS", "Docker", "Terraform", "kind"]),
    ("LANGUAGES", "accent", ["Python", "Java", "Rust", "TypeScript", "C++", "Bash"]),
    ("FRAMEWORKS", "accent", ["Spring Boot", "Node.js", "Next.js", "Tauri", "Supabase", "pytest / JUnit"]),
]


def toolbox(t: dict) -> str:
    w, row_h, top = 880, 44, 24
    h = top * 2 + row_h * len(TOOLBOX) - 12
    body = f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="18" fill="{t["surface"]}" stroke="{t["border"]}"/>'
    for i, (label, color, items) in enumerate(TOOLBOX):
        y = top + i * row_h
        c = t[color]
        body += f'<text x="28" y="{y + 18}" class="mono" font-size="11" font-weight="700" letter-spacing="0.8" style="fill:{c}">{label}</text>'
        x = 150
        for item in items:
            c_svg, cw = chip(x, y, item, t, size=12, height=28)
            body += c_svg
            x += cw + 8
        assert x < w - 16, label
    return doc(w, h, "Toolbox", "; ".join(f"{l}: {', '.join(i)}" for l, _, i in TOOLBOX), body, t)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for theme, t in THEMES.items():
        files = {"hero": hero(t), "principles": principles(t), "timeline": timeline(t), "toolbox": toolbox(t)}
        files.update({f"card-{p['slug']}": card(p, t) for p in PROJECTS})
        for name, svg in files.items():
            (OUT / f"{name}-{theme}.svg").write_text(svg, encoding="utf-8", newline="\n")
    print(f"wrote {len(list(OUT.glob('*.svg')))} files to {OUT}")


if __name__ == "__main__":
    main()
