#!/usr/bin/env python3
"""Typeset the profile artwork.

Design system
  canvas   880 px wide for every image, so type renders at one scale on the page
  spacing  4 / 8 / 16 / 24 / 32 / 48 / 56
  type     Fraunces Soft (display, titles, notes), Inter (text), JetBrains Mono (labels, code)
           display 60 · title 30 · lead 18/30 · body 17 · small 13.5/20 · label 11-12 mono caps
  color    warm neutrals plus one terracotta accent; every text color passes WCAG AA
           on both the page and the plate backgrounds, in light and dark

Fonts are OFL-licensed, instanced from the variable masters in fonts/, subset to the
glyphs each image uses and embedded, so the page looks the same on every platform.

    pip install fonttools
    python build.py        # downloads the fonts into fonts/ on first run
"""

from __future__ import annotations

import base64
import io
import math
import urllib.request
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent
OUT, SHOTS, FONTS = ROOT / "assets", ROOT / "shots", ROOT / "fonts"
W = 880

FRAUNCES = "Fraunces[SOFT,WONK,opsz,wght].ttf"
FRAUNCES_I = "Fraunces-Italic[SOFT,WONK,opsz,wght].ttf"
INTER = "Inter[opsz,wght].ttf"
MONO = "JetBrainsMono[wght].ttf"

FACES = {
    "display": (FRAUNCES, {"wght": 400, "opsz": 72, "SOFT": 100, "WONK": 0}),
    "title": (FRAUNCES, {"wght": 480, "opsz": 36, "SOFT": 100, "WONK": 0}),
    "italic": (FRAUNCES_I, {"wght": 380, "opsz": 24, "SOFT": 100, "WONK": 0}),
    "text": (INTER, {"wght": 400, "opsz": 16}),
    "medium": (INTER, {"wght": 540, "opsz": 16}),
    "mono": (MONO, {"wght": 420}),
    "mono-bold": (MONO, {"wght": 600}),
}

THEMES = {
    "light": {
        "text1": "#2A1F1A", "text2": "#5A4C44", "text3": "#74655B",
        "accent": "#B4552F", "accent_soft": "#F4CFB4", "sage": "#3B7A55",
        "mat": "#FAF6F1", "mat_line": "#ECE2D6", "rule": "#E3D8CB",
        "bar": "#F1EAE1", "bar_line": "#E2D6C8", "shadow": 0.10, "ring": "#FAF6F1",
    },
    "dark": {
        "text1": "#F3EAE2", "text2": "#D2C4B8", "text3": "#A99B90",
        "accent": "#EE9F7B", "accent_soft": "#5A3424", "sage": "#7CC79A",
        "mat": "#15120F", "mat_line": "#2B241E", "rule": "#2E2721",
        "bar": "#1F1A16", "bar_line": "#352C25", "shadow": 0.45, "ring": "#15120F",
    },
}

TERMINAL = {"bg": "#1D1915", "text": "#EFE5DA", "dim": "#A39385", "hot": "#F4A47F",
            "root": "#EBC07A", "prompt": "#8FCFA6"}


# --- fonts -----------------------------------------------------------------

FONT_SOURCE = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONT_DIRS = {FRAUNCES: "fraunces", FRAUNCES_I: "fraunces", INTER: "inter", MONO: "jetbrainsmono"}


def ensure_font(filename: str) -> None:
    """Fetch a variable master from google/fonts (OFL) the first time it is needed."""
    path = FONTS / filename
    if not path.exists():
        FONTS.mkdir(exist_ok=True)
        url = FONT_SOURCE + FONT_DIRS[filename] + "/" + filename.replace("[", "%5B").replace("]", "%5D")
        urllib.request.urlretrieve(url, path)


@lru_cache(maxsize=None)
def face_bytes(face: str) -> bytes:
    filename, axes = FACES[face]
    ensure_font(filename)
    font = instancer.instantiateVariableFont(TTFont(FONTS / filename), axes)
    buf = io.BytesIO()
    font.save(buf)
    return buf.getvalue()


@lru_cache(maxsize=None)
def face_metrics(face: str) -> tuple[dict, dict, int]:
    font = TTFont(io.BytesIO(face_bytes(face)))
    return font.getBestCmap(), font["hmtx"].metrics, font["head"].unitsPerEm


def measure(text: str, face: str, size: float, tracking: float = 0) -> float:
    cmap, hmtx, upm = face_metrics(face)
    units = sum(hmtx[cmap.get(ord(c), ".notdef")][0] for c in text)
    return units / upm * size + tracking * size * len(text)


def wrap(text: str, face: str, size: float, width: float) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and measure(trial, face, size) > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur]


def embedded_font(face: str, chars: set[str]) -> str:
    font = TTFont(io.BytesIO(face_bytes(face)))
    options = subset.Options()
    options.layout_features = ["kern", "liga", "calt"]
    options.name_IDs = []
    options.notdef_outline = True
    subsetter = subset.Subsetter(options)
    subsetter.populate(text="".join(sorted(chars)) + " ")
    subsetter.subset(font)
    buf = io.BytesIO()
    font.save(buf)
    data = base64.b64encode(buf.getvalue()).decode()
    return f"@font-face {{ font-family: 'f-{face}'; src: url(data:font/ttf;base64,{data}) format('truetype'); }}"


# --- canvas ----------------------------------------------------------------

class Canvas:
    def __init__(self, height: float, title: str, desc: str) -> None:
        self.height, self.title, self.desc = height, title, desc
        self.parts: list[str] = []
        self.defs: list[str] = []
        self.css: list[str] = []
        self.used: dict[str, set[str]] = defaultdict(set)

    def add(self, svg: str) -> None:
        self.parts.append(svg)

    def text(self, x: float, y: float, s: str, face: str, size: float, fill: str,
             anchor: str = "start", tracking: float = 0, cls: str = "") -> None:
        self.used[face].update(s)
        spacing = f' letter-spacing="{tracking * size:.2f}"' if tracking else ""
        klass = f' class="{cls}"' if cls else ""
        self.parts.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-family="f-{face}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}"{spacing}{klass} xml:space="preserve">{escape(s)}</text>')

    def render(self) -> str:
        fonts = "\n".join(embedded_font(face, chars) for face, chars in sorted(self.used.items()))
        css = "\n".join(self.css)
        return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{self.height:.0f}" viewBox="0 0 {W} {self.height:.0f}" role="img" aria-labelledby="title desc">
<title id="title">{escape(self.title)}</title>
<desc id="desc">{escape(self.desc)}</desc>
<style>
{fonts}
{css}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<defs>{''.join(self.defs)}</defs>
{''.join(self.parts)}
</svg>
"""


def label(c: Canvas, x: float, y: float, s: str, fill: str, anchor: str = "start", size: float = 11.5) -> None:
    c.text(x, y, s.upper(), "mono", size, fill, anchor=anchor, tracking=0.08)


# --- hero ------------------------------------------------------------------

HERO_FACTS = [
    ("Now", "M.S. Computer Science at Northeastern, GPA 4.0"),
    ("Before", "Five years in product design, at Comcast and startups"),
    ("Seeking", "Summer 2027 SDE internship"),
    ("Based", "San Francisco Bay Area"),
]
HERO_LINE = "I design and build software for the moment someone gets stuck, and I try to be kind to them while they are."


def hero(t: dict) -> str:
    left_w, right_x = 524, 576
    right_w = W - right_x
    c = Canvas(0, "Hi, I'm Adalyn.",
               "Product designer turned software engineer. " + HERO_LINE + " " +
               ". ".join(f"{k}: {v}" for k, v in HERO_FACTS) + ".")

    label(c, 0, 16, "Product designer → software engineer", t["text3"])
    c.text(-3, 92, "Hi, I’m Adalyn.", "display", 60, t["text1"], tracking=-0.012)

    size, lead = 18, 30
    lines = wrap(HERO_LINE, "text", size, left_w)
    first = 140
    for i, line in enumerate(lines):
        if " kind " in f" {line} ":
            before = line[: line.index("kind")]
            cap = 6  # half the stroke width: round caps reach past the path ends
            x0 = measure(before, "text", size) - 2 + cap
            x1 = measure(before + "kind", "text", size) + 2 - cap
            y = first + i * lead - 5
            length = x1 - x0 + 2 * cap
            c.css.append(f"""
.mark {{ stroke-dasharray: {length:.0f}; animation: mark 1.1s cubic-bezier(.4,0,.2,1) .5s both; }}
@keyframes mark {{ from {{ stroke-dashoffset: {length:.0f}; }} to {{ stroke-dashoffset: 0; }} }}""")
            c.add(f'<path class="mark" d="M{x0:.1f} {y + 1:.1f} Q{(x0 + x1) / 2:.1f} {y - 2:.1f} {x1:.1f} {y:.1f}" '
                  f'stroke="{t["accent_soft"]}" stroke-width="12" stroke-linecap="round" fill="none"/>')
    for i, line in enumerate(lines):
        c.text(0, first + i * lead, line, "text", size, t["text2"])
    left_bottom = first + (len(lines) - 1) * lead + 8

    # Facts, set as a quiet spec table aligned to the display line's cap height.
    y = 46
    value_x, value_w = right_x + 72, right_w - 72
    c.add(f'<line x1="{right_x}" y1="{y + 0.5}" x2="{W}" y2="{y + 0.5}" stroke="{t["rule"]}"/>')
    for key, value in HERO_FACTS:
        indent = 14 if key == "Seeking" else 0
        vlines = wrap(value, "text", 14, value_w - indent - 8)
        base = y + 24
        label(c, right_x, base, key, t["text3"], size=10.5)
        if indent:
            c.add(f'<circle cx="{value_x + 4}" cy="{base - 4.5}" r="3.5" fill="{t["sage"]}"/>')
        for j, vl in enumerate(vlines):
            c.text(value_x + indent, base + j * 20, vl, "text", 14, t["text1"])
        y = base + (len(vlines) - 1) * 20 + 14
        c.add(f'<line x1="{right_x}" y1="{y + 0.5}" x2="{W}" y2="{y + 0.5}" stroke="{t["rule"]}"/>')
    c.height = max(left_bottom, y) + 8
    return c.render()


# --- section headers -------------------------------------------------------

SECTIONS = {
    "work": ("Selected work", "Five projects · real runs and screenshots"),
    "also": ("Also on GitHub", ""),
    "path": ("The path here", "2015 — 2027"),
    "toolkit": ("Toolkit", ""),
}


def section(key: str, t: dict) -> str:
    title, note = SECTIONS[key]
    c = Canvas(96, title, note or title)
    c.text(-1, 72, title, "title", 30, t["text1"], tracking=-0.01)
    if note:
        label(c, W, 72, note, t["text3"], anchor="end")
    c.add(f'<line x1="0" y1="95.5" x2="{W}" y2="95.5" stroke="{t["rule"]}"/>')
    return c.render()


# --- project plates --------------------------------------------------------

WIN_W, BAR, IMG_H = 560, 28, 350
SRC_W, SRC_H = 1200, 750
PAD = 32

KUEUE_TRANSCRIPT = [
    ("cmd", 'holmes ask "Why is the Job gpu-train in ml-team stuck Pending?"'),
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
UNWRITE_TRANSCRIPT = [  # a real run on the deployed AWS stack, trimmed
    ("cmd", "uv run python -m eval.aws_run --method unwrite --seed 7"),
    ("", ""),
    ("dim", "[01:46:57] phase incident"),
    ("dim", "[01:47:06] phase post"),
    ("text", "[01:47:17] history caught up in 4.8s; repairing under live traffic"),
    ("text", "[01:47:22] planned 52 actions in 5.2s"),
    ("", ""),
    ("text", ' "execution": {"status": "SUCCEEDED", "seconds": 4.9,'),
    ("text", '   "replanned": 48, "applied": 37, "skipped_now_correct": 15},'),
    ("hot", ' "silent_errors": 0, "lost_good": 0, "residual_bad": 0,'),
    ("text", ' "act_now": 219, "act_now_justified": 219,'),
    ("root", ' "contaminated_recall_any_tier": 1.0'),
]
TERM_TOP, TERM_LEAD = 46, 22


def term_target(line: int) -> tuple[float, float]:
    """A note target in the left gutter of a transcript line, in source pixels."""
    k = SRC_W / WIN_W
    return 9 * k, (TERM_TOP + line * TERM_LEAD - 4) * k


PLATES = [
    {
        "id": "unwrite", "index": "01", "title": "Unwrite",
        "subtitle": "Undo a bad deploy’s writes while traffic keeps flowing.",
        "meta": "Open source · AWS · Python", "live": False,
        "fig": "Fig. 1", "caption": "A real incident on AWS, repaired under live traffic",
        "url": "zsh — unwrite", "shot": None, "transcript": UNWRITE_TRANSCRIPT, "side": "left",
        "notes": [(term_target(4), "The repair runs while eight threads keep writing"),
                  (term_target(8), "48 repairs raced a live write; each was re-planned"),
                  (term_target(9), "Nothing left silently wrong; AWS’s revert-export left 723–861")],
        "alt": "Terminal transcript of a real run on AWS: a bad deploy reprices items to $0 while eight threads keep writing; Unwrite plans 52 repairs in 5.2 s, Step Functions applies them in 4.9 s, 48 repairs race a live write and are re-planned, and no item is left silently wrong.",
    },
    {
        "id": "tcf", "index": "02", "title": "TCF Coach",
        "subtitle": "A French exam coach that remembers what you got wrong.",
        "meta": "Live · Next.js · Postgres · Claude", "live": True,
        "fig": "Fig. 2", "caption": "The landing page",
        "url": "tcf-coach-dun.vercel.app", "shot": "tcf.jpg", "side": "right",
        "notes": [((1128, 112), "The promise, in the learner’s own words"),
                  ((148, 359), "Start as a guest, with no sign-up wall"),
                  ((880, 610), "Each session is planned from your own recurring mistakes")],
        "alt": "TCF Coach's landing page, headlined 'French practice that remembers what you got wrong.'",
    },
    {
        "id": "kueue", "index": "03", "title": "A Kueue toolset for HolmesGPT",
        "subtitle": "Helps an open-source AI on-call agent explain why a GPU job is stuck.",
        "meta": "Open source · Kubernetes · Python", "live": False,
        "fig": "Fig. 3", "caption": "A real run on a kind cluster",
        "url": "zsh — kind-kueue-demo", "shot": None, "transcript": KUEUE_TRANSCRIPT, "side": "left",
        "notes": [(term_target(0), "Asked the way an on-call engineer would ask"),
                  (term_target(6), "Cites the exact condition and message as evidence"),
                  (term_target(12), "Ends with a root cause a machine can read")],
        "alt": "Terminal transcript of a real run: HolmesGPT explains that the Job gpu-train is stuck because its ClusterQueue has 2 GPUs of quota and the Job asks for 3, citing QuotaReserved=False, and suggests two fixes.",
    },
    {
        "id": "trace", "index": "04", "title": "trace.run",
        "subtitle": "Interview algorithms, one line at a time, with a small guide named Bit.",
        "meta": "Live · Vanilla JS · No build step", "live": True,
        "fig": "Fig. 4", "caption": "Stepping through 200. Number of Islands",
        "url": "homiel.github.io/trace-run", "shot": "trace.jpg", "side": "right",
        "notes": [((438, 178), "Tags light up the lines that give a pattern away"),
                  ((884, 348), "Bit explains each of the 105 steps, out loud if you like"),
                  ((750, 689), "The grid redraws as each line runs")],
        "alt": "trace.run stepping through Number of Islands: code on the left, the guide Bit and the grid on the right.",
    },
    {
        "id": "algo", "index": "05", "title": "AlgoQuest",
        "subtitle": "Short, game-like lessons for algorithm patterns.",
        "meta": "Live · HTML · CSS · JS", "live": True,
        "fig": "Fig. 5", "caption": "The course map",
        "url": "homiel.github.io/algo-quest", "shot": "algo.jpg", "side": "left",
        "notes": [((119, 229), "A mascot, so practice feels like play"),
                  ((314, 576), "Progress lives in the browser, no account needed"),
                  ((120, 672), "One clear next step, always within reach")],
        "alt": "AlgoQuest's course map: a friendly green mascot, 'Learn algorithms one tap at a time', and course cards.",
    },
]


def terminal(c: Canvas, x: float, y: float, transcript: list[tuple[str, str]]) -> None:
    c.add(f'<rect x="{x}" y="{y}" width="{WIN_W}" height="{IMG_H}" fill="{TERMINAL["bg"]}"/>')
    colors = {"cmd": TERMINAL["text"], "text": TERMINAL["text"], "dim": TERMINAL["dim"],
              "hot": TERMINAL["hot"], "root": TERMINAL["root"]}
    for i, (kind, line) in enumerate(transcript):
        assert TERM_TOP + i * TERM_LEAD < IMG_H - 12 and measure(line, "mono", 12) < WIN_W - 48, line
        if not line:
            continue
        ly = y + TERM_TOP + i * TERM_LEAD
        if kind == "cmd":
            c.text(x + 24, ly, "$", "mono-bold", 12, TERMINAL["prompt"])
            c.text(x + 24 + measure("$ ", "mono", 12), ly, line, "mono", 12, colors[kind])
        else:
            c.text(x + 24, ly, line, "mono-bold" if kind in ("hot", "root") else "mono", 12, colors[kind])


def plate(p: dict, t: dict, top: float = 40) -> str:
    c = Canvas(0, f"{p['index']} {p['title']}: {p['subtitle']}",
               p["alt"] + " Notes: " + "; ".join(n for _, n in p["notes"]) + ".")

    # Header
    label(c, 0, top + 12, p["index"], t["accent"])
    meta_x = W
    label(c, meta_x, top + 12, p["meta"], t["text3"], anchor="end")
    if p["live"]:
        meta_w = measure(p["meta"].upper(), "mono", 11.5, 0.08)
        c.add(f'<circle cx="{meta_x - meta_w - 10:.1f}" cy="{top + 8}" r="3.5" fill="{t["sage"]}"/>')
    c.text(-1, top + 56, p["title"], "title", 30, t["text1"], tracking=-0.01)
    c.text(0, top + 86, p["subtitle"], "text", 17, t["text2"])

    # Mat and window
    mat_y = top + 110
    mat_h = PAD + BAR + IMG_H + PAD
    win_x = PAD if p["side"] == "right" else W - PAD - WIN_W
    win_y = mat_y + PAD
    img_y = win_y + BAR
    col_x = win_x + WIN_W + 48 if p["side"] == "right" else PAD
    col_w = W - PAD - col_x if p["side"] == "right" else win_x - 48 - PAD

    c.defs.append(f"""
<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="6" stdDeviation="12" flood-color="#2A1A10" flood-opacity="{t['shadow']}"/></filter>
<clipPath id="win"><rect x="{win_x}" y="{win_y}" width="{WIN_W}" height="{BAR + IMG_H}" rx="10"/></clipPath>""")
    c.add(f'<rect x="0.5" y="{mat_y + 0.5}" width="{W - 1}" height="{mat_h - 1}" rx="16" fill="{t["mat"]}" stroke="{t["mat_line"]}"/>')
    c.add(f'<rect x="{win_x}" y="{win_y}" width="{WIN_W}" height="{BAR + IMG_H}" rx="10" fill="{t["bar"]}" filter="url(#shadow)"/>')
    c.add('<g clip-path="url(#win)">')
    c.add(f'<rect x="{win_x}" y="{win_y}" width="{WIN_W}" height="{BAR}" fill="{t["bar"]}"/>')
    if p["shot"]:
        data = base64.b64encode((SHOTS / p["shot"]).read_bytes()).decode()
        c.add(f'<image x="{win_x}" y="{img_y}" width="{WIN_W}" height="{IMG_H}" preserveAspectRatio="xMidYMid slice" '
              f'href="data:image/jpeg;base64,{data}" xlink:href="data:image/jpeg;base64,{data}"/>')
    else:
        terminal(c, win_x, img_y, p["transcript"])
    c.add("</g>")
    c.add(f'<rect x="{win_x + 0.5}" y="{win_y + 0.5}" width="{WIN_W - 1}" height="{BAR + IMG_H - 1}" rx="10" fill="none" stroke="{t["bar_line"]}"/>')
    for i, color in enumerate(("#E9876B", "#E8B75C", "#86C59B")):
        c.add(f'<circle cx="{win_x + 16 + i * 14}" cy="{win_y + BAR / 2}" r="4" fill="{color}"/>')
    c.text(win_x + WIN_W / 2, win_y + 18, p["url"], "mono", 10.5, t["text3"], anchor="middle")

    # Caption, top-aligned with the window
    label(c, col_x, win_y + 10, p["fig"], t["text3"], size=10.5)
    cap_lines = wrap(p["caption"], "italic", 17, col_w)
    for i, line in enumerate(cap_lines):
        c.text(col_x, win_y + 38 + i * 24, line, "italic", 17, t["text1"])
    floor = win_y + 38 + (len(cap_lines) - 1) * 24

    # Notes, each set level with its target when there is room
    sx, sy = WIN_W / SRC_W, IMG_H / SRC_H
    edge = win_x + WIN_W + 12 if p["side"] == "right" else win_x - 12
    near = col_x - 12 if p["side"] == "right" else col_x + col_w + 12
    for n, ((tx, ty), note) in enumerate(p["notes"], start=1):
        px, py = win_x + tx * sx, img_y + ty * sy
        lines = wrap(note, "text", 13.5, col_w - 24)
        base = max(py + 4.5, floor + 40)
        floor = base + (len(lines) - 1) * 20
        assert floor < mat_y + mat_h - PAD + 4, (p["id"], n)
        mid = base - 4.5
        c.add(f'<polyline points="{px:.1f},{py:.1f} {edge:.1f},{py:.1f} {near:.1f},{mid:.1f}" fill="none" '
              f'stroke="{t["accent"]}" stroke-width="1" stroke-linejoin="round"/>')
        c.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{t["accent"]}" stroke="{t["ring"]}" stroke-width="2"/>')
        c.text(col_x, base, str(n), "italic", 15, t["accent"])
        for i, line in enumerate(lines):
            c.text(col_x + 22, base + i * 20, line, "text", 13.5, t["text2"])

    c.height = mat_y + mat_h + 2
    return c.render()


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
    h, start, step = 288, 88, 100.6
    c = Canvas(h + 24, "The path here",
               "From designing to engineering: " + "; ".join(f"{y}, {o}, {r}" for y, o, r in PATH) + ".")
    top = 24

    def y_at(x: float) -> float:
        u = (x - 32) / (W - 64)
        return top + 152 - 36 * u + 12 * math.sin(u * math.pi * 3)

    split = start + step * 5.5
    c.add(f'<rect x="0.5" y="{top + 0.5}" width="{W - 1}" height="{h - 1}" rx="16" fill="{t["mat"]}" stroke="{t["mat_line"]}"/>')
    design = "M32 {:.1f} ".format(y_at(32)) + " ".join(f"L{x} {y_at(x):.1f}" for x in range(36, int(split) + 1, 4))
    eng = "M{:.1f} {:.1f} ".format(split, y_at(split)) + " ".join(f"L{x} {y_at(x):.1f}" for x in range(int(split) + 4, W - 31, 4))
    c.add(f'<path d="{design}" fill="none" stroke="{t["accent"]}" stroke-opacity="0.45" stroke-width="2" stroke-linecap="round"/>')
    c.add(f'<path d="{eng}" fill="none" stroke="{t["accent"]}" stroke-width="2.5" stroke-linecap="round"/>')
    label(c, PAD, top + h - 20, "Designing", t["text3"], size=10.5)
    label(c, W - PAD, top + h - 20, "Engineering", t["text3"], anchor="end", size=10.5)

    for i, (year, org, role) in enumerate(PATH):
        x = start + i * step
        y = y_at(x)
        above = i % 2 == 0
        assert measure(role, "text", 12) < 2 * step - 16, role
        last = i == len(PATH) - 1
        if last:
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{t["mat"]}" stroke="{t["accent"]}" stroke-width="2" stroke-dasharray="3 3"/>')
        else:
            c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="{t["mat"]}" stroke="{t["accent"]}" stroke-width="2"/>')
        y0 = top + 40 if above else top + 204
        tick = (y - 10, top + 86) if above else (y + 10, top + 186)
        c.add(f'<line x1="{x:.1f}" y1="{tick[0]:.1f}" x2="{x:.1f}" y2="{tick[1]:.1f}" stroke="{t["rule"]}"/>')
        label(c, x, y0, year, t["accent"], anchor="middle", size=10.5)
        c.text(x, y0 + 20, org, "title", 15.5, t["text1"], anchor="middle")
        c.text(x, y0 + 37, role, "text", 12, t["text2"], anchor="middle")
    return c.render()


# --- toolkit ---------------------------------------------------------------

TOOLKIT = [
    ("Design", ["Figma", "Design systems", "Interaction design", "Conversation design", "Product analytics"]),
    ("Engineering", ["Python · Java · Rust · TypeScript", "AWS · Kubernetes · Terraform", "Spring Boot · Next.js · Tauri", "Docker · Postgres · DynamoDB", "pytest · JUnit"]),
    ("AI systems", ["LLM tool calling", "Agents and orchestration", "RAG · MCP", "Evals", "Structured outputs"]),
]


def toolkit(t: dict) -> str:
    col_w, gutter = 264, 44
    rows = max(len(items) for _, items in TOOLKIT)
    c = Canvas(56 + rows * 28, "Toolkit", "; ".join(f"{k}: {', '.join(v)}" for k, v in TOOLKIT))
    for i, (key, items) in enumerate(TOOLKIT):
        x = i * (col_w + gutter)
        label(c, x, 24, key, t["text3"], size=10.5)
        for j, item in enumerate(items):
            assert measure(item, "text", 15) < col_w, item
            c.text(x, 56 + j * 28, item, "text", 15, t["text1"])
    return c.render()


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for theme, t in THEMES.items():
        files = {"hero": hero(t), "path": path_art(t), "toolkit": toolkit(t)}
        files.update({f"section-{k}": section(k, t) for k in SECTIONS})
        files.update({f"plate-{p['id']}": plate(p, t, top=24 if i == 0 else 40) for i, p in enumerate(PLATES)})
        for name, svg in files.items():
            (OUT / f"{name}-{theme}.svg").write_text(svg, encoding="utf-8", newline="\n")
    print(f"wrote {len(list(OUT.glob('*.svg')))} files to {OUT}")


if __name__ == "__main__":
    main()
