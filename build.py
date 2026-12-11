#!/usr/bin/env python3
"""Draw the profile's artwork: a sunrise hero, annotated project plates and a path.

Everything comes from one small palette ("morning light" and its dusk twin) so
light and dark mode feel like the same page at two times of day. Screenshots in
shots/ are real captures of each project, embedded so GitHub can render them
inside an <img>. Run `python build.py` and commit assets/.
"""

from __future__ import annotations

import base64
import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "assets"
SHOTS = ROOT / "shots"

SERIF = "'Iowan Old Style', 'Palatino Linotype', Palatino, Georgia, serif"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

THEMES = {
    "light": {
        "sky0": "#FFF9F0", "sky1": "#FDEBD6", "sky2": "#F8D3B6",
        "ground0": "#FBF1E5", "ground1": "#F5E4D2",
        "sun0": "#FFD98A", "sun1": "#F6A04D",
        "ink": "#2B211B", "muted": "#6F5F54", "faint": "#A8978A", "line": "#2B211B",
        "peach": "#E9785A", "amber": "#D9862B", "sage": "#5E9470",
        "mat": "#FBF6EE", "mat_border": "#EEE2D3", "chrome": "#F3EBE0", "window_border": "#E4D7C6",
    },
    "dark": {
        "sky0": "#100E16", "sky1": "#231A26", "sky2": "#4A2C2A",
        "ground0": "#1C1512", "ground1": "#15100D",
        "sun0": "#FFC57A", "sun1": "#E8744A",
        "ink": "#F5EADF", "muted": "#CBB9AA", "faint": "#8C7B6E", "line": "#F5EADF",
        "peach": "#FF9776", "amber": "#F2B05E", "sage": "#8CC79C",
        "mat": "#17120F", "mat_border": "#2C231D", "chrome": "#221B17", "window_border": "#3A2F27",
    },
}

TERMINAL = {"bg": "#201A16", "text": "#F2E7DA", "dim": "#9C8B7D"}


def doc(w: int, h: int, title: str, desc: str, body: str, t: dict, css: str = "", defs: str = "") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{escape(desc)}</desc>
<style>
text {{ font-family: {SANS}; fill: {t['ink']}; }}
.serif {{ font-family: {SERIF}; }}
.mono {{ font-family: {MONO}; white-space: pre; }}
.muted {{ fill: {t['muted']}; }}
.faint {{ fill: {t['faint']}; }}
{css}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<defs>{defs}</defs>
{body}
</svg>
"""


# --- hero ------------------------------------------------------------------

def hero(t: dict) -> str:
    w, h, horizon = 880, 380, 300
    sun_x, sun_r = 690, 74

    ticks = "".join(
        f'<line x1="{x}" y1="{horizon}" x2="{x}" y2="{horizon + (7 if x % 200 == 40 else 4)}" stroke="{t["line"]}" stroke-opacity="0.35"/>'
        for x in range(40, w - 39, 20)
    )
    ruler_labels = "".join(
        f'<text x="{x + 3}" y="{horizon + 17}" class="mono faint" font-size="9">{x - 40}</text>'
        for x in (40, 240, 440)
    )

    defs = f"""
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{t['sky0']}"/><stop offset="0.6" stop-color="{t['sky1']}"/><stop offset="1" stop-color="{t['sky2']}"/>
</linearGradient>
<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{t['ground0']}"/><stop offset="1" stop-color="{t['ground1']}"/>
</linearGradient>
<radialGradient id="sun" cx="0.45" cy="0.4" r="0.65">
  <stop offset="0" stop-color="{t['sun0']}"/><stop offset="1" stop-color="{t['sun1']}"/>
</radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26"/></filter>
<clipPath id="card"><rect width="{w}" height="{h}" rx="24"/></clipPath>
<clipPath id="above"><rect width="{w}" height="{horizon}"/></clipPath>"""

    birds = f"""
<g class="birds" fill="none" stroke="{t['ink']}" stroke-opacity="0.55" stroke-width="1.6" stroke-linecap="round">
  <path d="M520 112 q6 -6 12 0 q6 -6 12 0"/>
  <path d="M552 96 q4.5 -4.5 9 0 q4.5 -4.5 9 0"/>
</g>"""

    body = f"""
<g clip-path="url(#card)">
  <rect width="{w}" height="{h}" fill="url(#sky)"/>
  <g clip-path="url(#above)">
    <circle class="glow" cx="{sun_x}" cy="{horizon}" r="150" fill="{t['sun1']}" opacity="0.30" filter="url(#glow)"/>
    <g class="sun"><circle cx="{sun_x}" cy="{horizon}" r="{sun_r}" fill="url(#sun)"/></g>
  </g>
  <g class="rings" fill="none" stroke="{t['line']}" stroke-opacity="0.22">
    <circle cx="{sun_x}" cy="{horizon}" r="108" stroke-dasharray="2 6"/>
    <circle cx="{sun_x}" cy="{horizon}" r="140" stroke-dasharray="1 9"/>
  </g>
  <line x1="{sun_x}" y1="{horizon}" x2="{sun_x + 108 * math.cos(math.radians(-38)):.1f}" y2="{horizon + 108 * math.sin(math.radians(-38)):.1f}" stroke="{t['line']}" stroke-opacity="0.3" stroke-dasharray="3 3"/>
  <text x="{sun_x + 60}" y="{horizon - 70}" class="mono faint" font-size="10">r 108</text>
  <path d="M{sun_x - 6} {horizon - 120} h12 M{sun_x} {horizon - 126} v12" stroke="{t['line']}" stroke-opacity="0.35"/>
  {birds}
  <rect y="{horizon}" width="{w}" height="{h - horizon}" fill="url(#ground)"/>
  <line x1="40" y1="{horizon}" x2="{w - 40}" y2="{horizon}" stroke="{t['line']}" stroke-opacity="0.45"/>
  {ticks}{ruler_labels}
</g>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="24" fill="none" stroke="{t['mat_border']}"/>

<text x="56" y="76" class="mono faint" font-size="10.5">h1 · serif · 68 / 72</text>
<path d="M44 92 v66 M40 92 h8 M40 158 h8" stroke="{t['peach']}" stroke-opacity="0.8"/>
<text x="56" y="152" class="serif" font-size="68" letter-spacing="-1">Adalyn Lou</text>
<text x="58" y="196" class="serif muted" font-size="23" font-style="italic">a product designer who writes the code.</text>
<text x="58" y="238" class="muted" font-size="15">I build AI tools that explain themselves, and learning apps</text>
<text x="58" y="260" class="muted" font-size="15">that are patient with people. M.S. CS at Northeastern, GPA 4.0.</text>

<text x="58" y="346" class="mono" font-size="13"><tspan style="fill:{t['sage']}">~ %</tspan> open --to "Summer 2027 SDE internships"  <tspan class="faint"># SF Bay Area</tspan></text>
<rect class="caret" x="{58 + 62 * 13 * 0.6:.0f}" y="335" width="8" height="15" fill="{t['peach']}"/>
"""
    css = f"""
.sun {{ animation: rise 9s ease-in-out infinite alternate; }}
@keyframes rise {{ from {{ transform: translateY(16px); }} to {{ transform: translateY(0); }} }}
.glow {{ animation: breathe 9s ease-in-out infinite alternate; }}
@keyframes breathe {{ from {{ opacity: 0.18; }} to {{ opacity: 0.34; }} }}
.rings {{ transform-origin: {sun_x}px {horizon}px; animation: turn 80s linear infinite; }}
@keyframes turn {{ to {{ transform: rotate(360deg); }} }}
.birds {{ animation: drift 16s ease-in-out infinite alternate; }}
@keyframes drift {{ from {{ transform: translate(0, 0); }} 50% {{ transform: translate(22px, -6px); }} to {{ transform: translate(44px, 2px); }} }}
.caret {{ animation: blink 1.1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
"""
    return doc(w, h, "Adalyn Lou, a product designer who writes the code",
               "A sunrise over a ruled horizon. Adalyn Lou builds AI tools that explain themselves and learning apps "
               "that are patient with people. M.S. CS at Northeastern, GPA 4.0. Open to Summer 2027 SDE internships, "
               "San Francisco Bay Area.", body, t, css, defs)


# --- project plates --------------------------------------------------------

PLATE_W, PLATE_H = 880, 456
WIN_W, IMG_W, IMG_H, CHROME = 600, 600, 375, 30
SRC_W, SRC_H = 1200, 750  # screenshots are stored at 2x the drawn size

KUEUE_TRANSCRIPT = [
    ("cmd", '$ holmes ask "Why is the Job gpu-train in ml-team stuck Pending?"'),
    ("", ""),
    ("text", "The Job gpu-train in namespace ml-team is stuck because"),
    ("text", "insufficient GPU quota is available in the ClusterQueue."),
    ("", ""),
    ("dim", "Evidence from Workload job-gpu-train-7bf21:"),
    ("hot", "  QuotaReserved=False"),
    ("text", "  insufficient quota for example.com/fake-gpu in flavor"),
    ("text", "  default-flavor ... podset request (3) > maximum capacity (2)"),
    ("", ""),
    ("text", "Fix: 1. Reduce the Job's GPU request from 3 to 2 (or fewer)"),
    ("text", "     2. Increase the ClusterQueue's GPU quota to at least 3"),
    ("root", "ROOT_CAUSE: insufficient_quota"),
]

PLATES = [
    {
        "id": "tcf", "fig": "FIG. 1", "caption": "TCF Coach, landing page",
        "url": "tcf-coach-dun.vercel.app", "shot": "tcf.jpg", "side": "right",
        "notes": [((1128, 112), ["The promise, in the", "learner's own words"]),
                  ((148, 359), ["Start as a guest:", "no sign-up wall"]),
                  ((880, 610), ["Sessions planned from", "your recurring mistakes"])],
        "alt": "Screenshot of TCF Coach's landing page, headlined 'French practice that remembers what you got wrong.'",
    },
    {
        "id": "kueue", "fig": "FIG. 2", "caption": "Holmes + the Kueue toolset, real run on kind",
        "url": "zsh — kind-kueue-demo", "shot": None, "side": "left",
        "notes": [((20, 60), ["Asked in plain words,", "like an on-call engineer"]),
                  ((20, 360), ["Cites the exact condition", "and message as evidence"]),
                  ((20, 660), ["Ends with a machine-", "readable root cause"])],
        "alt": "Terminal transcript: HolmesGPT explains that the Job gpu-train is stuck because its ClusterQueue has 2 GPUs of quota and the Job requests 3, citing QuotaReserved=False.",
    },
    {
        "id": "trace", "fig": "FIG. 3", "caption": "trace.run, 200. Number of Islands",
        "url": "homiel.github.io/trace-run", "shot": "trace.jpg", "side": "right",
        "notes": [((438, 178), ["Tags light up the lines", "that give a pattern away"]),
                  ((884, 348), ["Bit explains each of the", "105 steps, aloud if asked"]),
                  ((750, 689), ["The grid redraws as", "each line runs"])],
        "alt": "Screenshot of trace.run stepping through Number of Islands: code on the left, the robot guide Bit and the grid on the right.",
    },
    {
        "id": "algo", "fig": "FIG. 4", "caption": "AlgoQuest, course map",
        "url": "homiel.github.io/algo-quest", "shot": "algo.jpg", "side": "left",
        "notes": [((119, 229), ["A mascot, so practice", "feels like play"]),
                  ((314, 576), ["Progress lives in the", "browser; no account"]),
                  ((120, 672), ["One clear next step,", "always in reach"])],
        "alt": "Screenshot of AlgoQuest's course map: a friendly green mascot, 'Learn algorithms one tap at a time', and course cards.",
    },
]


def terminal_body(x: float, y: float) -> str:
    colors = {"cmd": TERMINAL["text"], "text": TERMINAL["text"], "dim": TERMINAL["dim"],
              "hot": "#FF9776", "root": "#F2B05E", "": TERMINAL["text"]}
    out = f'<rect x="{x}" y="{y}" width="{IMG_W}" height="{IMG_H}" fill="{TERMINAL["bg"]}"/>'
    for i, (kind, line) in enumerate(KUEUE_TRANSCRIPT):
        if not line:
            continue
        ly = y + 34 + i * 25
        delay = 0.25 * i
        if kind == "cmd":
            content = f'<tspan style="fill:#8CC79C">$</tspan>{escape(line[1:])}'
        else:
            content = escape(line)
        out += (f'<text class="mono tline" x="{x + 22}" y="{ly}" font-size="12" '
                f'style="fill:{colors[kind]}; animation-delay:{delay:.2f}s">{content}</text>')
    return out


def plate(p: dict, t: dict) -> str:
    w, h = PLATE_W, PLATE_H
    fx = 28 if p["side"] == "right" else w - 28 - WIN_W
    fy = 26
    col_x = fx + WIN_W + 24 if p["side"] == "right" else 28
    col_w = w - col_x - 20 if p["side"] == "right" else fx - 24 - 28
    img_y = fy + CHROME

    defs = f"""
<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#3A2418" flood-opacity="0.16"/></filter>
<clipPath id="win"><rect x="{fx}" y="{fy}" width="{WIN_W}" height="{CHROME + IMG_H}" rx="12"/></clipPath>"""

    if p["shot"]:
        data = base64.b64encode((SHOTS / p["shot"]).read_bytes()).decode()
        content = (f'<image x="{fx}" y="{img_y}" width="{IMG_W}" height="{IMG_H}" preserveAspectRatio="xMidYMid slice" '
                   f'href="data:image/jpeg;base64,{data}" xlink:href="data:image/jpeg;base64,{data}"/>')
    else:
        content = terminal_body(fx, img_y)

    body = f"""
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22" fill="{t['mat']}" stroke="{t['mat_border']}"/>
<g filter="url(#shadow)"><rect x="{fx}" y="{fy}" width="{WIN_W}" height="{CHROME + IMG_H}" rx="12" fill="{t['chrome']}"/></g>
<g clip-path="url(#win)">
  <rect x="{fx}" y="{fy}" width="{WIN_W}" height="{CHROME}" fill="{t['chrome']}"/>
  {content}
</g>
<rect x="{fx + 0.5}" y="{fy + 0.5}" width="{WIN_W - 1}" height="{CHROME + IMG_H - 1}" rx="12" fill="none" stroke="{t['window_border']}"/>
<circle cx="{fx + 16}" cy="{fy + 15}" r="4.5" fill="#F08C6E"/><circle cx="{fx + 31}" cy="{fy + 15}" r="4.5" fill="#F2C063"/><circle cx="{fx + 46}" cy="{fy + 15}" r="4.5" fill="#8CC79C"/>
<text x="{fx + WIN_W / 2}" y="{fy + 19}" text-anchor="middle" class="mono faint" font-size="10.5">{escape(p['url'])}</text>

<text x="{col_x}" y="62" class="mono faint" font-size="10.5" letter-spacing="1">{p['fig']}</text>
<line x1="{col_x}" y1="74" x2="{col_x + 26}" y2="74" stroke="{t['peach']}" stroke-width="2"/>
"""
    # Caption may need two lines in the narrow column.
    words, lines, cur = p["caption"].split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if len(trial) * 16 * 0.47 > col_w and cur:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    lines.append(cur)
    for i, line in enumerate(lines):
        body += f'<text x="{col_x}" y="{100 + i * 22}" class="serif" font-size="17" font-style="italic">{escape(line)}</text>'

    scale_x, scale_y = IMG_W / SRC_W, IMG_H / SRC_H
    last_y = 100 + len(lines) * 22 + 10
    for n, ((sx, sy), note) in enumerate(p["notes"], start=1):
        px, py = fx + sx * scale_x, img_y + sy * scale_y
        ty = max(py + 4, last_y + 28)
        last_y = ty + 18
        assert ty < h - 24, (p["id"], n)
        for line in note:
            assert len(line) * 11 * 0.61 < col_w - 22, (p["id"], line)
        anchor_x = col_x - 10 if p["side"] == "right" else col_x + col_w + 10
        text_x = col_x + 22
        body += (f'<path d="M{px:.1f} {py:.1f} L{anchor_x:.1f} {ty - 4:.1f}" stroke="{t["peach"]}" stroke-width="1.2" fill="none"/>'
                 f'<circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{t["peach"]}" stroke="#FFFFFF" stroke-width="1.5"/>'
                 f'<circle class="ping" cx="{px:.1f}" cy="{py:.1f}" r="5" fill="none" stroke="{t["peach"]}" style="transform-origin:{px:.1f}px {py:.1f}px; animation-delay:{n * 0.7:.1f}s"/>'
                 f'<text x="{col_x}" y="{ty}" class="serif" font-size="15" font-style="italic" style="fill:{t["peach"]}">{n}</text>')
        for i, line in enumerate(note):
            body += f'<text x="{text_x}" y="{ty + i * 17}" class="mono muted" font-size="11">{escape(line)}</text>'

    css = """
.ping { animation: ping 3.2s ease-out infinite; }
@keyframes ping { 0% { transform: scale(1); opacity: 0.9; } 60%, 100% { transform: scale(3); opacity: 0; } }
.tline { animation: type 14s ease-out infinite both; }
@keyframes type { 0% { opacity: 0; } 4%, 92% { opacity: 1; } 100% { opacity: 0; } }
"""
    return doc(w, h, f"{p['fig']}: {p['caption']}", p["alt"] + " Annotations: " +
               "; ".join(" ".join(n) for _, n in p["notes"]) + ".", body, t, css, defs)


# --- path ------------------------------------------------------------------

PATH = [
    ("2015", "UC San Diego", "Cognitive Science, HCI"),
    ("2019", "Pratt Institute", "Info Experience Design"),
    ("2020", "Slang.AI", "Conversation design"),
    ("2021", "Comcast / Xfinity", "Product design"),
    ("2021", "Designity", "AI telemetry UX"),
    ("2024", "Dabbers", "UX + Shopify frontend"),
    ("2026", "Northeastern", "M.S. CS, GPA 4.0"),
    ("2027", "Your team?", "SDE intern, summer"),
]


def path_art(t: dict) -> str:
    w, h, start, step = 880, 250, 90, 100

    def y_at(x: float) -> float:
        u = (x - 40) / 800
        return 150 - 46 * u + 16 * math.sin(u * math.pi * 3)

    d = "M40 {:.1f} ".format(y_at(40)) + " ".join(f"L{x} {y_at(x):.1f}" for x in range(45, 841, 5))
    defs = f"""
<linearGradient id="trail" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{t['peach']}"/><stop offset="0.72" stop-color="{t['peach']}"/><stop offset="0.8" stop-color="{t['amber']}"/><stop offset="1" stop-color="{t['amber']}"/>
</linearGradient>"""
    body = f"""
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="22" fill="{t['mat']}" stroke="{t['mat_border']}"/>
<path d="{d}" fill="none" stroke="url(#trail)" stroke-width="2.5" stroke-linecap="round"/>
<text x="40" y="232" class="mono faint" font-size="10.5" letter-spacing="1">DESIGNING</text>
<text x="{w - 40}" y="232" text-anchor="end" class="mono faint" font-size="10.5" letter-spacing="1">ENGINEERING</text>
"""
    for i, (year, org, role) in enumerate(PATH):
        x = start + i * step
        y = y_at(x)
        above = i % 2 == 0
        c = t["peach"] if i < 6 else t["amber"]
        assert len(role) * 12 * 0.53 < 2 * step - 16, role
        if i == len(PATH) - 1:
            rays = "".join(
                f'<line x1="{x + 11 * math.cos(a):.1f}" y1="{y + 11 * math.sin(a):.1f}" x2="{x + 16 * math.cos(a):.1f}" y2="{y + 16 * math.sin(a):.1f}" stroke="{c}" stroke-width="2" stroke-linecap="round"/>'
                for a in (k * math.pi / 4 for k in range(8)))
            body += f'<g class="spin" style="transform-origin:{x}px {y:.1f}px">{rays}</g><circle cx="{x}" cy="{y:.1f}" r="7" fill="{c}"/>'
        else:
            body += f'<circle cx="{x}" cy="{y:.1f}" r="6" fill="{t["mat"]}" stroke="{c}" stroke-width="2.5"/>'
        y0 = y - 66 if above else y + 34
        body += (f'<text x="{x}" y="{y0:.1f}" text-anchor="middle" class="mono" font-size="11" style="fill:{c}">{year}</text>'
                 f'<text x="{x}" y="{y0 + 20:.1f}" text-anchor="middle" class="serif" font-size="15.5">{escape(org)}</text>'
                 f'<text x="{x}" y="{y0 + 37:.1f}" text-anchor="middle" class="muted" font-size="12">{escape(role)}</text>')
    css = """
.spin { animation: spin 24s linear infinite; }
@keyframes spin { to { transform: rotate(360deg); } }
"""
    return doc(w, h, "The path here", "From designing to engineering: " +
               "; ".join(f"{y}, {o}, {r}" for y, o, r in PATH) + ".", body, t, css, defs)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for theme, t in THEMES.items():
        files = {"hero": hero(t), "path": path_art(t)}
        files.update({f"plate-{p['id']}": plate(p, t) for p in PLATES})
        for name, svg in files.items():
            (OUT / f"{name}-{theme}.svg").write_text(svg, encoding="utf-8", newline="\n")
    print(f"wrote {len(list(OUT.glob('*.svg')))} files to {OUT}")


if __name__ == "__main__":
    main()
