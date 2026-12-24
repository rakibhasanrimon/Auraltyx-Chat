# Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com
# Website: https://rakibhasanrimon.wordpress.com/
# Private educational licence - see LICENSE. Do not remove this credit.
"""Lightweight art/poster generator for Auraltyx AI 100M.

This is NOT AI photo generation. It draws a clean gradient/shapes poster
as SVG, locally and instantly, with a deterministic seed from the prompt.
Original code written for this package; no external dependency.
"""
import hashlib
import html
import random

PALETTES = {
    "sunset":   {"sky": ["#2b1055", "#7597de", "#ff9a8b", "#ff6a88"], "orb": "#ffd97d",
                 "hills": ["#5b2a86", "#3d1d63", "#241040"], "accent": "#ffe9c9"},
    "ocean":    {"sky": ["#0f4c81", "#1b7f9e", "#5fc9c0", "#c9f2e4"], "orb": "#fff6c9",
                 "hills": ["#146b8a", "#0d4f6e", "#083a55"], "accent": "#eafffb"},
    "forest":   {"sky": ["#dff3d8", "#a8dba8", "#5fae7a", "#2e6b4f"], "orb": "#fff8b5",
                 "hills": ["#3d8b5f", "#2a6b47", "#17452e"], "accent": "#f2ffe9"},
    "night":    {"sky": ["#050816", "#101a3d", "#24306e", "#3d4a9e"], "orb": "#f4f1de",
                 "hills": ["#1b2450", "#121a3d", "#0a1028"], "accent": "#dfe6ff"},
    "lemon":    {"sky": ["#fffbe8", "#fff3a6", "#f7e26b", "#cfe8a8"], "orb": "#ffdf4d",
                 "hills": ["#a8c256", "#6db38a", "#3f7d5c"], "accent": "#ffffff"},
    "abstract": {"sky": ["#f6d5f7", "#c9b8ff", "#8ec5fc", "#b8f1e4"], "orb": "#ffffff",
                 "hills": ["#8a7dff", "#6a5acd", "#483d9e"], "accent": "#ffffff"},
}
SIZES = {"square": (1080, 1080), "story": (1080, 1920), "wide": (1600, 900)}
KEYWORDS = [
    ("sunset", ["sunset", "evening", "dusk", "সূর্যাস্ত", "সন্ধ্যা"]),
    ("ocean", ["ocean", "sea", "beach", "wave", "সমুদ্র", "সাগর", "নদী"]),
    ("forest", ["forest", "tree", "jungle", "green", "বন", "গাছ", "সবুজ"]),
    ("night", ["night", "star", "moon", "dark", "রাত", "চাঁদ", "তারা"]),
    ("lemon", ["lemon", "yellow", "fresh", "লেবু", "হলুদ"]),
]


def pick_style(prompt, style):
    if style in PALETTES:
        return style
    low = (prompt or "").lower()
    for name, words in KEYWORDS:
        if any(w in low for w in words):
            return name
    return "abstract"


def _wrap(text, width_chars):
    words, lines, cur = text.split(), [], ""
    for word in words:
        if len(cur) + len(word) + 1 > width_chars and cur:
            lines.append(cur); cur = word
        else:
            cur = f"{cur} {word}".strip()
    if cur:
        lines.append(cur)
    return lines[:4]


def generate_svg(prompt, style="auto", size="square", seed=None):
    """Return (svg_text, width, height, style_used)."""
    prompt = (prompt or "Auraltyx AI 100M").strip()[:120]
    style_used = pick_style(prompt, style)
    pal = PALETTES[style_used]
    w, h = SIZES.get(size, SIZES["square"])
    if seed is None:
        seed = int(hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:8], 16)
    rng = random.Random(seed)

    sky_stops = "".join(
        f'<stop offset="{i/(len(pal["sky"])-1):.2f}" stop-color="{c}"/>'
        for i, c in enumerate(pal["sky"]))
    orb_x = rng.uniform(0.25, 0.75) * w
    orb_y = rng.uniform(0.18, 0.42) * h
    orb_r = rng.uniform(0.07, 0.12) * min(w, h)

    stars = ""
    if style_used in ("night", "sunset", "abstract"):
        stars = "".join(
            f'<circle cx="{rng.uniform(0,w):.0f}" cy="{rng.uniform(0,h*0.55):.0f}" '
            f'r="{rng.uniform(1.5,4):.1f}" fill="#ffffff" opacity="{rng.uniform(0.35,0.95):.2f}"/>'
            for _ in range(90))

    hills = []
    for layer, colour in enumerate(pal["hills"]):
        base = h * (0.58 + layer * 0.13)
        points = [f"0,{h}"]
        for i in range(9):
            x = w * i / 8
            y = base + rng.uniform(-0.06, 0.06) * h + (0.05 * h if i % 2 else -0.03 * h)
            points.append(f"{x:.0f},{y:.0f}")
        points.append(f"{w},{h}")
        hills.append(f'<polygon points="{" ".join(points)}" fill="{colour}" opacity="0.92"/>')

    trees = ""
    if style_used in ("forest", "lemon", "sunset"):
        for _ in range(26):
            x = rng.uniform(0, w); y = rng.uniform(h * 0.72, h * 0.97)
            s = rng.uniform(0.02, 0.05) * h
            trees += (f'<polygon points="{x:.0f},{y-s:.0f} {x-s*0.35:.0f},{y:.0f} '
                      f'{x+s*0.35:.0f},{y:.0f}" fill="{pal["hills"][-1]}" opacity="0.85"/>')

    circles = ""
    if style_used == "abstract":
        for _ in range(14):
            circles += (f'<circle cx="{rng.uniform(0,w):.0f}" cy="{rng.uniform(0,h):.0f}" '
                        f'r="{rng.uniform(30,150):.0f}" fill="#ffffff" opacity="{rng.uniform(0.08,0.28):.2f}"/>')

    lines = _wrap(prompt, 22 if size != "wide" else 34)
    font = int(min(w, h) * 0.062)
    text_y = h * 0.80
    text_svg = "".join(
        f'<text x="{w/2:.0f}" y="{text_y + i*(font*1.25):.0f}" text-anchor="middle" '
        f'font-family="Segoe UI, Arial, sans-serif" font-size="{font}" font-weight="700" '
        f'fill="{pal["accent"]}" style="text-shadow:0 2px 12px rgba(0,0,0,.35)">'
        f'{html.escape(line)}</text>'
        for i, line in enumerate(lines))
    credit_y = h - int(min(w, h) * 0.035)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{sky_stops}</linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
<stop offset="0" stop-color="{pal["orb"]}" stop-opacity="0.95"/>
<stop offset="0.55" stop-color="{pal["orb"]}" stop-opacity="0.55"/>
<stop offset="1" stop-color="{pal["orb"]}" stop-opacity="0"/>
</radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#sky)"/>
{stars}{circles}
<circle cx="{orb_x:.0f}" cy="{orb_y:.0f}" r="{orb_r*2.6:.0f}" fill="url(#glow)"/>
<circle cx="{orb_x:.0f}" cy="{orb_y:.0f}" r="{orb_r:.0f}" fill="{pal["orb"]}"/>
{''.join(hills)}{trees}
<rect x="0" y="{h*0.68:.0f}" width="{w}" height="{h*0.32:.0f}" fill="#000000" opacity="0.14"/>
{text_svg}
<text x="{w/2:.0f}" y="{credit_y}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif"
 font-size="{int(min(w,h)*0.026)}" fill="{pal["accent"]}" opacity="0.9">Auraltyx AI 100M · Rakib Hasan Rimon</text>
</svg>'''
    return svg, w, h, style_used
