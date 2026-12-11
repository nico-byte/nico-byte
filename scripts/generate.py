"""Generate the SVG panels of the profile README.

Run `python scripts/generate.py` after changing the text below. The panels are
written to assets/ and stacked without gaps by README.md.
"""

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

NAME = "Nico Fuchs"
ROLE = "ML speech engineer at voize · Ansbach, Germany"
ABOUT = [
    "I work on speech recognition, and in my own time I like to build",
    "the layers underneath machine learning.",
]
PROJECTS = [
    ("ember", "A PyTorch-style tensor library written in Mojo", "Mojo"),
    ("whisper-web", "A real-time speech-to-text server on Whisper", "Python"),
    ("transformer", "A translation model in PyTorch", "Python"),
    ("shootair", "A reinforcement-learning agent in Unity", "C#"),
]
STACK = "Python · Mojo · PyTorch · TypeScript · Kotlin · Docker"
INTERESTS = "Speech recognition · real-time inference · fast numerical code"

W = 840
LEFT = 48
RIGHT = W - 48
RAIL = 128
TEXT = 156

BG = "#110E0B"
EDGE = "#30271F"
INK = "#F7F2EB"
BODY = "#BDB1A4"
MUTED = "#8A7D70"
EMBER = "#FF6B2C"
GLOW = "#FFC069"

SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SFMono-Regular','SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

STYLE = f"""<style>
.s{{font-family:{SANS}}}
.m{{font-family:{MONO}}}
.in{{animation:in .6s ease-out both}}
.b{{transform-box:fill-box;transform-origin:center;animation:w 1.4s ease-in-out infinite}}
.cur{{animation:blink 1.1s steps(1) infinite}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 2s ease-out infinite}}
@keyframes in{{from{{opacity:0;transform:translateX(-8px)}}to{{opacity:1;transform:none}}}}
@keyframes w{{0%,100%{{transform:scaleY(.3)}}50%{{transform:scaleY(1)}}}}
@keyframes blink{{50%{{opacity:0}}}}
@keyframes pulse{{from{{transform:scale(1);opacity:.5}}to{{transform:scale(3);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>"""


def svg(height: int, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" '
        f'viewBox="0 0 {W} {height}" fill="none" role="img">\n{STYLE}\n{body}\n</svg>\n'
    )


def sides(height: int) -> str:
    """Background and the left and right border of a middle panel."""
    return (
        f'<rect width="{W}" height="{height}" fill="{BG}"/>'
        f'<path d="M.5 0V{height}M{W - .5} 0V{height}" stroke="{EDGE}"/>'
    )


def waveform(y: float, amplitude: float) -> str:
    """Bars with the envelope of a few spoken words, each one breathing."""
    rng = random.Random(7)
    step, width = 8, 4
    count = (RIGHT - LEFT) // step + 1
    words = [(0.10, 0.05), (0.27, 0.07), (0.47, 0.05), (0.62, 0.08), (0.85, 0.06)]
    bars = []
    for i in range(count):
        t = i / (count - 1)
        envelope = max(math.exp(-((t - c) / s) ** 2) for c, s in words)
        level = 0.08 + 0.92 * envelope * rng.uniform(0.45, 1.0)
        h = max(3.0, 2 * amplitude * level)
        bars.append(
            f'<rect class="b" x="{LEFT + i * step}" y="{y - h / 2:.1f}" width="{width}" '
            f'height="{h:.1f}" rx="2" style="animation-delay:-{rng.uniform(0, 1.4):.2f}s;'
            f'animation-duration:{rng.uniform(1.0, 1.9):.2f}s"/>'
        )
    return f'<g fill="url(#wave)">{"".join(bars)}</g>'


def head() -> str:
    h = 318
    about = "".join(
        f'<text class="s in" style="animation-delay:.35s" x="{LEFT}" y="{266 + 24 * i}" '
        f'font-size="16.5" fill="{BODY}">{line}</text>'
        for i, line in enumerate(ABOUT)
    )
    return svg(h, f"""<defs>
<linearGradient id="wave" gradientUnits="userSpaceOnUse" x1="{LEFT}" x2="{RIGHT}"><stop stop-color="{EMBER}"/><stop offset="1" stop-color="{GLOW}"/></linearGradient>
<radialGradient id="halo" cx="85%" cy="0%" r="75%"><stop stop-color="{EMBER}" stop-opacity=".2"/><stop offset="1" stop-color="{EMBER}" stop-opacity="0"/></radialGradient>
</defs>
<path d="M.5 {h}V18A17.5 17.5 0 0 1 18 .5H{W - 18}A17.5 17.5 0 0 1 {W - .5} 18V{h}" fill="{BG}" stroke="{EDGE}"/>
<rect x="1" y="1" width="{W - 2}" height="{h - 1}" rx="17" fill="url(#halo)"/>
<text class="m" x="{LEFT}" y="42" font-size="13" fill="{MUTED}"><tspan fill="{EMBER}">$</tspan> transcribe --stream</text>
<text class="m" x="{RIGHT}" y="42" font-size="13" fill="{MUTED}" text-anchor="end"><tspan class="cur" fill="{EMBER}">●</tspan> live</text>
{waveform(100, 34)}
<text class="m in" x="{LEFT}" y="166" font-size="12.5" fill="{MUTED}">[00:00.0 → 00:03.2]</text>
<text class="s in" style="animation-delay:.1s" x="{LEFT - 3}" y="214" font-size="50" font-weight="800" letter-spacing="-1.5" fill="{INK}">{NAME}</text>
<text class="s in" style="animation-delay:.2s" x="{LEFT}" y="240" font-size="17" font-weight="600" fill="{GLOW}">{ROLE}</text>
{about}""")


def label(text: str) -> str:
    h = 52
    return svg(h, f"""{sides(h)}
<path d="M{LEFT} .5H{RIGHT}" stroke="{EDGE}"/>
<text class="m" x="{LEFT}" y="34" font-size="12" letter-spacing="1.5" fill="{MUTED}">{text.upper()}</text>
<path d="M{RAIL} 30V{h}" stroke="{EDGE}" stroke-width="2"/>
<circle cx="{RAIL}" cy="30" r="3" fill="{BG}" stroke="{MUTED}" stroke-width="1.5"/>""")


def project(index: int, name: str, text: str, lang: str) -> str:
    h = 84
    delay = 0.1 + 0.12 * index
    stamp = f"00:{3 + 3 * index:02d}"
    pill = len(lang) * 7.6 + 24
    pulse = f'<circle class="pulse" cx="{RAIL}" cy="34" r="5" fill="{EMBER}"/>' if index == 0 else ""
    return svg(h, f"""{sides(h)}
<path d="M{RAIL} 0V{h}" stroke="{EDGE}" stroke-width="2"/>
{pulse}<circle cx="{RAIL}" cy="34" r="5" fill="{EMBER}"/>
<g class="in" style="animation-delay:{delay:.2f}s">
<text class="m" x="{LEFT}" y="38.5" font-size="13" fill="{MUTED}">{stamp}</text>
<text class="s" x="{TEXT}" y="40" font-size="20" font-weight="700" fill="{INK}">{name}</text>
<text class="s" x="{TEXT}" y="64" font-size="15.5" fill="{BODY}">{text}</text>
<rect x="{RIGHT - pill:.1f}" y="22" width="{pill:.1f}" height="24" rx="12" fill="{EMBER}" fill-opacity=".1" stroke="{EMBER}" stroke-opacity=".5"/>
<text class="m" x="{RIGHT - pill / 2:.1f}" y="38.5" font-size="12.5" font-weight="700" fill="{EMBER}" text-anchor="middle">{lang}</text>
</g>""")


def tail() -> str:
    h = 150
    rows = "".join(
        f'<text class="m" x="{LEFT}" y="{y}" font-size="12" letter-spacing="1.5" fill="{MUTED}">{key}</text>'
        f'<text class="s" x="{TEXT}" y="{y}" font-size="15.5" fill="{BODY}">{value}</text>'
        for key, value, y in (("STACK", STACK, 58), ("INTO", INTERESTS, 86))
    )
    return svg(h, f"""<path d="M.5 0V{h - 18}A17.5 17.5 0 0 0 18 {h - .5}H{W - 18}A17.5 17.5 0 0 0 {W - .5} {h - 18}V0" fill="{BG}" stroke="{EDGE}"/>
<path d="M{RAIL} 0V14" stroke="{EDGE}" stroke-width="2"/>
<circle cx="{RAIL}" cy="14" r="3" fill="{BG}" stroke="{MUTED}" stroke-width="1.5"/>
<path d="M{LEFT} 28.5H{RIGHT}" stroke="{EDGE}"/>
{rows}
<text class="m" x="{LEFT}" y="122" font-size="13" fill="{MUTED}"><tspan fill="{EMBER}">$</tspan> listening<tspan class="cur" fill="{EMBER}"> ▍</tspan></text>""")


def main() -> None:
    OUT.mkdir(exist_ok=True)
    panels = {"head": head(), "projects": label("Projects"), "tail": tail()}
    for i, (name, text, lang) in enumerate(PROJECTS):
        panels[name] = project(i, name, text, lang)
    for name, content in panels.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8", newline="\n")
        print(f"assets/{name}.svg  {len(content)} bytes")


if __name__ == "__main__":
    main()
