#!/usr/bin/env python3
"""Section header bars for the profile README, in the DarkMint style of banner.svg and impact.svg.

Each bar: a dark tile with the green accent edge, a green section number, the title, a glowing
rule, and a short tagline on the right. Run from the repo root:

    python3 assets/src/make-sections.py

and it rewrites assets/sections/*.svg. Text is monospace, so widths are computed, not guessed:
JetBrains Mono (and the monospace fallbacks) advance 0.6 em per character.
"""
from pathlib import Path
from xml.sax.saxutils import escape

SECTIONS = [
    ("about", "About", "who I am · what I bring"),
    ("flagship", "Flagship work", "production platforms I led"),
    ("open-source", "Open source", "platform security, built in public"),
    ("selected", "Selected work", "more from production"),
    ("principles", "Principles", "how I work"),
    ("certifications", "Certifications", "AWS Golden Jacket · Google Cloud · CNCF"),
    ("tools", "Toolbox", "what I use every day"),
    ("career", "Career", "work · learning · milestones"),
    ("activity", "GitHub activity", "public contributions"),
    ("contact", "Contact", "let's build something"),
]

W, H = 1000, 60
NUM_PX, TITLE_PX, TAG_PX, TAG_SPACING = 15, 21, 11, 1.2
FONT = "'JetBrains Mono','Fira Code',SFMono-Regular,Consolas,'Liberation Mono',monospace"


def bar(n, title, tag):
    num = f"{n:02d}"
    x_num = 26
    x_title = x_num + len(num) * NUM_PX * 0.6 + 16
    title_end = x_title + len(title) * TITLE_PX * 0.6
    x_tag_end = W - 24
    tag_start = x_tag_end - len(tag) * (TAG_PX * 0.6 + TAG_SPACING)
    rule_a, rule_b = title_end + 20, tag_start - 20
    rule = ""
    if rule_b - rule_a > 40:
        y = H / 2
        rule = (f'<line x1="{rule_a:.0f}" y1="{y}" x2="{rule_b:.0f}" y2="{y}" stroke="url(#fade)" '
                f'stroke-width="3" filter="url(#glow)" opacity="0.55"/>'
                f'<line x1="{rule_a:.0f}" y1="{y}" x2="{rule_b:.0f}" y2="{y}" stroke="url(#fade)" stroke-width="1.2"/>')
    label = f"{num} {title}: {tag}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
  <defs>
    <style>text{{font-family:{FONT}}}.n{{font-size:{NUM_PX}px;font-weight:700;fill:#5dffa8}}.t{{font-size:{TITLE_PX}px;font-weight:700;fill:#e3efe6}}.g{{font-size:{TAG_PX}px;fill:#6f9a7a;letter-spacing:{TAG_SPACING}px;text-transform:uppercase}}</style>
    <linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="{rule_a:.0f}" y1="0" x2="{rule_b:.0f}" y2="0"><stop offset="0" stop-color="#39d98a"/><stop offset="1" stop-color="#39d98a" stop-opacity="0"/></linearGradient>
    <filter id="glow" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feGaussianBlur stdDeviation="2.5"/></filter>
  </defs>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="#0b110d" stroke="#39d98a" stroke-opacity="0.3" stroke-width="1.2"/>
  <rect x="1" y="1" width="4" height="{H - 2}" rx="2" fill="#39d98a"/>
  <text x="{x_num}" y="{H / 2 + 5.5:.1f}" class="n">{num}</text>
  <text x="{x_title:.0f}" y="{H / 2 + 7.5:.1f}" class="t">{escape(title)}</text>
  {rule}
  <text x="{x_tag_end}" y="{H / 2 + 4:.1f}" class="g" text-anchor="end">{escape(tag.upper())}</text>
</svg>
'''


out = Path("assets/sections")
out.mkdir(parents=True, exist_ok=True)
for i, (slug, title, tag) in enumerate(SECTIONS, 1):
    (out / f"{i:02d}-{slug}.svg").write_text(bar(i, title, tag))
    print(f"assets/sections/{i:02d}-{slug}.svg")
