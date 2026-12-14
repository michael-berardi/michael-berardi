#!/usr/bin/env python3
"""Build the Agent Stack Architecture SVGs (dark/light × desktop/mobile).

Sized near 1:1 with GitHub's README column (~830px desktop, ~360px mobile) so every
label stays sharp and legible without tiny downscaled text. Uses embedded subset WOFF2
fonts (Hubot Sans, Mona Sans, Geist Mono) for zero external network requests.

    pip install fonttools brotli
    python3 assets/build_stack.py
"""

from __future__ import annotations

import base64
import html
import io
import re
import subprocess
import tarfile
import tempfile
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

OUT = Path(__file__).resolve().parent

DISPLAY_FONT = "Hubot, -apple-system, 'Segoe UI', Helvetica, sans-serif"
BODY_FONT = "Mona, -apple-system, 'Segoe UI', Helvetica, sans-serif"
MONO_FONT = "GeistMono, ui-monospace, 'SFMono-Regular', Menlo, monospace"

THEMES = {
    "dark": {
        "canvas": "#05070b",
        "canvas_border": "#222d42",
        "band": "#0b0d12",
        "band_border": "#1d273b",
        "card": "#12151c",
        "card_border": "#27334b",
        "card_highlight_bg": "#111726",
        "pill_bg": "#152036",
        "pill_border": "#30466e",
        "pill_ink": "#9cc2ff",
        "ink": "#f2f6fc",
        "muted": "#a6b3c6",
        "faint": "#8a97ab",
        "connector": "#4e6794",
        "divider": "#212b3f",
        "accent_cyan": "#7ceaff",
        "accent_mid": "#8eb7ff",
        "accent_violet": "#b794ff",
    },
    "light": {
        "canvas": "#f6f8fa",
        "canvas_border": "#c5ced8",
        "band": "#ffffff",
        "band_border": "#cfd7e0",
        "card": "#f8fafc",
        "card_border": "#bfc9d6",
        "card_highlight_bg": "#f1f6ff",
        "pill_bg": "#e4eeff",
        "pill_border": "#9ec0fa",
        "pill_ink": "#1d4ed8",
        "ink": "#1f2328",
        "muted": "#4b5563",
        "faint": "#525e6d",
        "connector": "#64748b",
        "divider": "#d8e0e8",
        "accent_cyan": "#0e7490",
        "accent_mid": "#2563eb",
        "accent_violet": "#6d28d9",
    },
}

# Single source of truth for stack content across desktop and mobile
RUN_NODES = [
    ("Gauss", "Minimal harness", "& SDK · 0 deps", True),
    ("Steak Pi", "Subagents &", "plans for Pi", False),
    ("Steak DSH", "Plugin bundle", "for DeepSeek", False),
    ("Steak Antigravity", "Plugin for", "Antigravity CLI", False),
]

MEM_NODES = [
    ("UltraCompress", "Zero-LLM local", "compaction"),
    ("Retex", "Markdown vault", "CLI & MCP"),
    ("USAP", "Subagent", "delegation skill"),
    ("UltraPlan", "Phased local", "task files"),
]

OPS_ROW_A = [
    ("OverSeer Browser", "Isolated Chromium"),
    ("Computer Use", "Desktop skill & CLI"),
    ("UTP", "Terminal socket IPC"),
    ("Rusty Mirror", "Tauri testing twin"),
]

OPS_ROW_B = [
    ("Smart Build", "Fair build queue · 0 deps"),
    ("TrimReaper", "15-gate disk cleanup"),
    ("uio", "Local LLM speed tuning"),
]


def fetch(pkg: str, member: str) -> bytes:
    with tempfile.TemporaryDirectory() as tmp:
        name = subprocess.run(
            ["npm", "pack", "-q", pkg],
            cwd=tmp,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip().splitlines()[-1]
        with tarfile.open(Path(tmp) / name) as tar:
            return tar.extractfile(f"package/files/{member}").read()


def embed(data: bytes, text: str, axes: dict) -> str:
    font = instancer.instantiateVariableFont(TTFont(io.BytesIO(data)), axes)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "calt"]
    sub = subset.Subsetter(opts)
    sub.populate(text=text)
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = "woff2"
    font.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def build_font_css(all_text: str) -> str:
    hubot = fetch("@fontsource-variable/hubot-sans", "hubot-sans-latin-standard-normal.woff2")
    mona = fetch("@fontsource-variable/mona-sans", "mona-sans-latin-standard-normal.woff2")
    geist = fetch("@fontsource-variable/geist-mono", "geist-mono-latin-wght-normal.woff2")
    faces = [
        ("Hubot", 600, embed(hubot, all_text, {"wght": 650, "wdth": 100})),
        ("Mona", 400, embed(mona, all_text, {"wght": 440, "wdth": 100})),
        ("GeistMono", 500, embed(geist, all_text, {"wght": 500})),
    ]
    return "\n".join(
        f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}"
        for n, w, b in faces
    )


def card(
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    lines: list[str],
    t: dict,
    *,
    highlight: bool = False,
    title_size: float = 14.5,
    sub_size: float = 11.5,
    pad_x: float = 12,
    title_y: float = 24,
    sub_gap: float = 16,
    line_gap: float = 14.5,
    letter_spacing: float = -0.2,
    badge: str | None = None,
) -> str:
    bg = t["card_highlight_bg"] if highlight else t["card"]
    stroke = "url(#grad)" if highlight else t["card_border"]
    sw = "1.5" if highlight else "1"
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{bg}" stroke="{stroke}" stroke-width="{sw}"/>',
        f'<text x="{x + pad_x}" y="{y + title_y}" fill="{t["ink"]}" font-family="{DISPLAY_FONT}" font-weight="600" font-size="{title_size}" letter-spacing="{letter_spacing}">{esc(title)}</text>',
    ]
    if badge:
        bw = len(badge) * 6.8 + 18
        bx = x + w - pad_x - bw
        by = y + 9
        parts.append(
            f'<rect x="{bx:.1f}" y="{by}" width="{bw:.1f}" height="21" rx="10.5" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{bx + bw / 2:.1f}" y="{by + 14}" text-anchor="middle" fill="{t["pill_ink"]}" font-family="{MONO_FONT}" font-weight="500" font-size="10">{esc(badge)}</text>'
        )
    sy = y + title_y + sub_gap
    for idx, line in enumerate(lines):
        parts.append(
            f'<text x="{x + pad_x}" y="{sy + idx * line_gap:.1f}" fill="{t["muted"]}" font-family="{BODY_FONT}" font-weight="400" font-size="{sub_size}">{esc(line)}</text>'
        )
    return "\n".join(parts)


def arrow_down(x: float, y1: float, y2: float, color: str) -> str:
    return (
        f'<line x1="{x:.1f}" y1="{y1}" x2="{x:.1f}" y2="{y2 - 5}" stroke="{color}" stroke-width="1.3"/>'
        f'<polygon points="{x - 3.8:.1f},{y2 - 5.5} {x + 3.8:.1f},{y2 - 5.5} {x:.1f},{y2}" fill="{color}"/>'
    )


def arrow_left(x1: float, x2: float, y: float, color: str) -> str:
    return (
        f'<line x1="{x1}" y1="{y}" x2="{x2 + 5.5}" y2="{y}" stroke="{color}" stroke-width="1.3" stroke-dasharray="4 3"/>'
        f'<polygon points="{x2 + 5.5},{y - 3.5} {x2 + 5.5},{y + 3.5} {x2},{y}" fill="{color}"/>'
    )


def render_desktop(theme_name: str, css: str) -> str:
    t = THEMES[theme_name]
    w, h = 880, 560
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="stack-title stack-desc">',
        '<title id="stack-title">Pareto Cybernetics Agent Stack Architecture</title>',
        '<desc id="stack-desc">Five-layer local-first agent stack: 01 Reach with Carl powered by Gauss; 02 Run with Gauss, Steak Pi, Steak DSH, and Steak Antigravity; 03 Remember and Plan with UltraCompress, Retex, USAP, and UltraPlan; 04 Operate and Hygiene with OverSeer Browser, Computer Use, UTP, Rusty Mirror, Smart Build, TrimReaper, and uio; and 05 Measure with ParetoBench benchmarking the harness and memory layers.</desc>',
        f"<style>{css}</style>",
        "<defs>",
        f'<linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{t["accent_cyan"]}"/>'
        f'<stop offset="50%" stop-color="{t["accent_mid"]}"/>'
        f'<stop offset="100%" stop-color="{t["accent_violet"]}"/>'
        f"</linearGradient>",
        f'<linearGradient id="rail-grad" x1="0%" y1="0%" x2="0%" y2="100%">'
        f'<stop offset="0%" stop-color="{t["accent_cyan"]}"/>'
        f'<stop offset="50%" stop-color="{t["accent_mid"]}"/>'
        f'<stop offset="100%" stop-color="{t["accent_violet"]}"/>'
        f"</linearGradient>",
        "</defs>",
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="{t["canvas"]}" stroke="{t["canvas_border"]}" stroke-width="1.2"/>',
        f'<circle cx="23" cy="27" r="3.5" fill="url(#grad)"/>',
        f'<text x="34" y="31" fill="{t["ink"]}" font-family="{MONO_FONT}" font-weight="500" font-size="11" letter-spacing="1.6">AGENT INFRASTRUCTURE STACK</text>',
        f'<text x="{w - 20}" y="31" text-anchor="end" fill="{t["faint"]}" font-family="{MONO_FONT}" font-weight="500" font-size="10.5" letter-spacing="1">LOCAL-FIRST · PROVIDER-NEUTRAL · NO TELEMETRY</text>',
    ]

    lx, lw = 20, 666
    cx, cw = 148, 526

    def band(y: int, bh: int, num: str, l1: str, l2: str | None = None) -> None:
        out.append(
            f'<rect x="{lx}" y="{y}" width="{lw}" height="{bh}" rx="10" fill="{t["band"]}" stroke="{t["band_border"]}" stroke-width="1"/>'
        )
        out.append(
            f'<text x="{lx + 14}" y="{y + 24}" fill="{t["accent_cyan"]}" font-family="{MONO_FONT}" font-weight="500" font-size="10.5" letter-spacing="1.6">{num}</text>'
        )
        out.append(
            f'<text x="{lx + 14}" y="{y + 42}" fill="{t["ink"]}" font-family="{DISPLAY_FONT}" font-weight="600" font-size="13.5" letter-spacing="-0.1">{esc(l1)}</text>'
        )
        if l2:
            out.append(
                f'<text x="{lx + 14}" y="{y + 58}" fill="{t["ink"]}" font-family="{DISPLAY_FONT}" font-weight="600" font-size="13.5" letter-spacing="-0.1">{esc(l2)}</text>'
            )

    # 01 REACH (y=48, h=86)
    band(48, 86, "01", "Reach")
    out.append(
        card(
            cx,
            58,
            cw,
            66,
            "Carl",
            ["Telegram · Slack · Discord · Web · API · Schedules · macOS kernel sandbox"],
            t,
            highlight=True,
            title_size=15.5,
            sub_size=11.5,
            pad_x=13,
            title_y=25,
            sub_gap=24,
            badge="powered by Gauss",
        )
    )

    cw4 = 125.5
    gap = 8
    out.append(arrow_down(cx + cw4 / 2, 134, 156, t["accent_mid"]))
    out.append(
        f'<text x="{cx + cw4 / 2 + 10:.1f}" y="149" fill="{t["faint"]}" font-family="{MONO_FONT}" font-weight="500" font-size="10" letter-spacing="0.6">GAUSS-HARNESS SDK</text>'
    )

    # 02 RUN (y=156, h=96)
    band(156, 96, "02", "Run")
    for i, (title, l1, l2, hi) in enumerate(RUN_NODES):
        x = cx + i * (cw4 + gap)
        ts = 12.1 if len(title) > 14 else 14
        ls = -0.35 if len(title) > 14 else -0.2
        out.append(
            card(
                x, 166, cw4, 76,
                title, [l1, l2], t,
                highlight=hi, title_size=ts, sub_size=11.2, pad_x=10, title_y=23, sub_gap=18, line_gap=15, letter_spacing=ls
            )
        )

    for i in range(4):
        out.append(arrow_down(cx + i * (cw4 + gap) + cw4 / 2, 252, 272, t["connector"]))

    # 03 REMEMBER & PLAN (y=272, h=96)
    band(272, 96, "03", "Remember", "& Plan")
    for i, (title, l1, l2) in enumerate(MEM_NODES):
        x = cx + i * (cw4 + gap)
        ts = 13.4 if len(title) > 12 else 14
        out.append(
            card(
                x, 282, cw4, 76,
                title, [l1, l2], t,
                title_size=ts, sub_size=11.2, pad_x=10, title_y=23, sub_gap=18, line_gap=15
            )
        )

    for i in range(4):
        out.append(arrow_down(cx + i * (cw4 + gap) + cw4 / 2, 368, 388, t["connector"]))

    # 04 OPERATE & HYGIENE (y=388, h=152)
    band(388, 152, "04", "Operate &", "Hygiene")
    for i, (title, sub) in enumerate(OPS_ROW_A):
        x = cx + i * (cw4 + gap)
        ts = 11.8 if len(title) > 14 else 13.8
        ls = -0.35 if len(title) > 14 else -0.2
        out.append(
            card(
                x, 398, cw4, 60,
                title, [sub], t,
                title_size=ts, sub_size=11, pad_x=10, title_y=24, sub_gap=19, letter_spacing=ls
            )
        )

    cw3 = (cw - 2 * gap) / 3
    for i, (title, sub) in enumerate(OPS_ROW_B):
        x = cx + i * (cw3 + gap)
        out.append(
            card(
                x, 468, cw3, 60,
                title, [sub], t,
                title_size=13.8, sub_size=11.2, pad_x=11, title_y=24, sub_gap=19
            )
        )

    # 05 MEASURE — Right rail ParetoBench (x=704, y=48, w=156, h=492)
    rx, ry, rw, rh = 704, 48, 156, 492
    out.append(
        f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="10" fill="{t["card_highlight_bg"]}" stroke="url(#rail-grad)" stroke-width="1.5"/>'
    )
    out.append(
        f'<text x="{rx + 14}" y="{ry + 25}" fill="{t["accent_violet"]}" font-family="{MONO_FONT}" font-weight="500" font-size="10.5" letter-spacing="1.6">05 · MEASURE</text>'
    )
    out.append(
        f'<text x="{rx + 14}" y="{ry + 49}" fill="{t["ink"]}" font-family="{DISPLAY_FONT}" font-weight="600" font-size="16.5" letter-spacing="-0.3">ParetoBench</text>'
    )
    out.append(
        f'<text x="{rx + 14}" y="{ry + 68}" fill="{t["muted"]}" font-family="{BODY_FONT}" font-weight="400" font-size="11.2">Harnesses &amp; models</text>'
    )
    out.append(
        f'<text x="{rx + 14}" y="{ry + 83}" fill="{t["muted"]}" font-family="{BODY_FONT}" font-weight="400" font-size="11.2">on identical tasks</text>'
    )

    specs = [
        ("BENCHES", "Harness & Model", "Same tasks, fair arms"),
        ("CHECKERS", "Hidden checkers", "Deterministic fixtures"),
        ("STATS", "Paired bootstrap", "5,000 resamples · 95% CI"),
        ("OUTPUT", "Pareto frontiers", "Correct × cost × time"),
        ("ADAPTERS", "9 adapters · MIT", "Gauss, Pi, Claude, DSH +5"),
    ]
    sy = ry + 104
    for label, head, note in specs:
        out.append(
            f'<line x1="{rx + 14}" y1="{sy}" x2="{rx + rw - 14}" y2="{sy}" stroke="{t["divider"]}" stroke-width="1"/>'
        )
        out.append(
            f'<text x="{rx + 14}" y="{sy + 18}" fill="{t["faint"]}" font-family="{MONO_FONT}" font-weight="500" font-size="9.5" letter-spacing="1.2">{esc(label)}</text>'
        )
        out.append(
            f'<text x="{rx + 14}" y="{sy + 36}" fill="{t["ink"]}" font-family="{DISPLAY_FONT}" font-weight="600" font-size="12.5">{esc(head)}</text>'
        )
        out.append(
            f'<text x="{rx + 14}" y="{sy + 52}" fill="{t["muted"]}" font-family="{BODY_FONT}" font-weight="400" font-size="10.5">{esc(note)}</text>'
        )
        sy += 74

    out.append(arrow_left(rx, lx + lw, 204, t["accent_violet"]))
    out.append(arrow_left(rx, lx + lw, 320, t["accent_mid"]))

    out.append("</svg>\n")
    return "\n".join(out)


def render_mobile(theme_name: str, css: str) -> str:
    t = THEMES[theme_name]
    w, h = 400, 962
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="stack-m-title stack-m-desc">',
        '<title id="stack-m-title">Pareto Cybernetics Agent Stack Architecture</title>',
        '<desc id="stack-m-desc">Five-layer local-first agent stack: 01 Reach with Carl powered by Gauss; 02 Run with Gauss, Steak Pi, Steak DSH, and Steak Antigravity; 03 Remember and Plan with UltraCompress, Retex, USAP, and UltraPlan; 04 Operate and Hygiene with OverSeer Browser, Computer Use, UTP, Rusty Mirror, Smart Build, TrimReaper, and uio; and 05 Measure with ParetoBench.</desc>',
        f"<style>{css}</style>",
        "<defs>",
        f'<linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{t["accent_cyan"]}"/>'
        f'<stop offset="50%" stop-color="{t["accent_mid"]}"/>'
        f'<stop offset="100%" stop-color="{t["accent_violet"]}"/>'
        f"</linearGradient>",
        "</defs>",
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="{t["canvas"]}" stroke="{t["canvas_border"]}" stroke-width="1.2"/>',
        f'<circle cx="15" cy="24" r="3" fill="url(#grad)"/>',
        f'<text x="24" y="28" fill="{t["ink"]}" font-family="{MONO_FONT}" font-weight="500" font-size="11" letter-spacing="1.4">AGENT INFRASTRUCTURE STACK</text>',
    ]

    px, pw = 14, 372
    ix, iw = 24, 352
    col2 = 171
    g2 = 10

    def mband(y: int, bh: int, num: str, label: str) -> None:
        out.append(
            f'<rect x="{px}" y="{y}" width="{pw}" height="{bh}" rx="10" fill="{t["band"]}" stroke="{t["band_border"]}" stroke-width="1"/>'
        )
        out.append(
            f'<text x="{ix}" y="{y + 22}" fill="{t["accent_cyan"]}" font-family="{MONO_FONT}" font-weight="500" font-size="10.5" letter-spacing="1.4">{num} · {esc(label.upper())}</text>'
        )

    # 01 REACH (y=42, h=110)
    mband(42, 110, "01", "Reach")
    out.append(
        card(
            ix, 72, iw, 68,
            "Carl",
            ["Telegram · Slack · Discord · Web · API", "Schedules · macOS kernel sandbox"],
            t, highlight=True, title_size=15, sub_size=11.5, pad_x=11, title_y=23, sub_gap=18, line_gap=15,
            badge="powered by Gauss"
        )
    )
    out.append(arrow_down(w / 2, 152, 172, t["accent_mid"]))

    # 02 RUN (y=172, h=202) — 2-line subtitles so zero text ever crowds card borders
    mband(172, 202, "02", "Run")
    for idx, (title, l1, l2, hi) in enumerate(RUN_NODES):
        cx = ix + (idx % 2) * (col2 + g2)
        cy = 202 + (idx // 2) * 84
        ts = 13.5 if len(title) > 14 else 14.5
        out.append(card(cx, cy, col2, 74, title, [l1, l2], t, highlight=hi, title_size=ts, sub_size=11.2, pad_x=11, title_y=24, sub_gap=18, line_gap=15))
    out.append(arrow_down(w / 2, 374, 394, t["connector"]))

    # 03 REMEMBER & PLAN (y=394, h=202)
    mband(394, 202, "03", "Remember & Plan")
    for idx, (title, l1, l2) in enumerate(MEM_NODES):
        cx = ix + (idx % 2) * (col2 + g2)
        cy = 424 + (idx // 2) * 84
        out.append(card(cx, cy, col2, 74, title, [l1, l2], t, title_size=14.5, sub_size=11.2, pad_x=11, title_y=24, sub_gap=18, line_gap=15))
    out.append(arrow_down(w / 2, 596, 616, t["connector"]))

    # 04 OPERATE & HYGIENE (y=616, h=212) — generous vertical breathing room
    mband(616, 212, "04", "Operate & Hygiene")
    for idx, (title, sub) in enumerate(OPS_ROW_A):
        cx = ix + (idx % 2) * (col2 + g2)
        cy = 646 + (idx // 2) * 58
        ts = 13.2 if len(title) > 14 else 14
        out.append(card(cx, cy, col2, 50, title, [sub], t, title_size=ts, sub_size=11, pad_x=10, title_y=21, sub_gap=17))
    col3 = (iw - 2 * 8) / 3
    for idx, (title, sub) in enumerate(OPS_ROW_B):
        cx = ix + idx * (col3 + 8)
        short = ["Build queue", "Disk cleanup", "LLM tuning"][idx]
        out.append(card(cx, 764, col3, 52, title, [short], t, title_size=13.2, sub_size=10.8, pad_x=9, title_y=22, sub_gap=17))

    # Dashed upward measurement indicator
    out.append(
        f'<line x1="{w / 2}" y1="852" x2="{w / 2}" y2="834" stroke="{t["accent_violet"]}" stroke-width="1.3" stroke-dasharray="3 3"/>'
        f'<polygon points="{w / 2 - 3.8},835 {w / 2 + 3.8},835 {w / 2},829" fill="{t["accent_violet"]}"/>'
    )
    out.append(
        f'<text x="{w / 2 + 10}" y="845" fill="{t["faint"]}" font-family="{MONO_FONT}" font-weight="500" font-size="9.5" letter-spacing="0.8">BENCHMARKS THE STACK</text>'
    )

    # 05 MEASURE (y=858, h=88)
    out.append(
        f'<rect x="{px}" y="858" width="{pw}" height="88" rx="10" fill="{t["card_highlight_bg"]}" stroke="url(#grad)" stroke-width="1.5"/>'
    )
    out.append(
        f'<text x="{ix}" y="881" fill="{t["accent_violet"]}" font-family="{MONO_FONT}" font-weight="500" font-size="10.5" letter-spacing="1.4">05 · MEASURE</text>'
    )
    out.append(
        f'<text x="{ix}" y="906" fill="{t["ink"]}" font-family="{DISPLAY_FONT}" font-weight="600" font-size="16">ParetoBench</text>'
    )
    out.append(
        f'<text x="{ix}" y="927" fill="{t["muted"]}" font-family="{BODY_FONT}" font-weight="400" font-size="11.2">Hidden checkers · Paired bootstrap · 9 adapters · MIT</text>'
    )

    out.append("</svg>\n")
    return "\n".join(out)


def main() -> None:
    dummy = "".join([
        render_desktop("dark", ""),
        render_mobile("dark", ""),
    ])
    chars = "".join(
        sorted(
            set(re.sub(r"<[^>]+>", " ", dummy))
            | set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789·×—–-.,:&()/…+ ")
        )
    )
    css = build_font_css(chars)

    for theme in ("dark", "light"):
        (OUT / f"stack-{theme}.svg").write_text(render_desktop(theme, css))
        (OUT / f"stack-{theme}-mobile.svg").write_text(render_mobile(theme, css))
    print("Generated 4 stack SVGs in", OUT)


if __name__ == "__main__":
    main()
