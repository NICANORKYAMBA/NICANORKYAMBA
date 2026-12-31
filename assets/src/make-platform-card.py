#!/usr/bin/env python3
"""The open-source card for helm-platform-charts: the 9 platform-security layers (docs/13-21).

Run from the repo root: python3 assets/src/make-platform-card.py  (writes assets/platform-security.svg).
Numbers come from the repo itself (chapters, test suites, release tags); update them here.
"""
from pathlib import Path
from xml.sax.saxutils import escape

STATS = "21 CHAPTERS · 15 TEST SUITES · 5 SIGNED RELEASES"
LAYERS = [
    ("13", "Supply chain", "Trivy · SBOM · cosign", "SLSA provenance"),
    ("14", "Policy as code", "Kyverno: only signed", "images are admitted"),
    ("15", "Secrets", "Vault → External", "Secrets, none in git"),
    ("16", "In-cluster CI", "Tekton · Harbor", "Tekton Chains signing"),
    ("17", "Observability", "Prometheus · Grafana", "SLOs · error budgets"),
    ("18", "Runtime security", "Falco detections", "incident runbooks"),
    ("19", "Backup & DR", "Velero · etcd", "tested restore drills"),
    ("20", "Compliance", "CIS benchmark · audit", "encryption at rest"),
    ("21", "AppSec gates", "SAST · SCA · DAST", "secrets · tested gates"),
]
FONT = "'JetBrains Mono','Fira Code',SFMono-Regular,Consolas,'Liberation Mono',monospace"
COLS = 3
W, TH, GAP, TOP = 1000, 104, 19.33, 64
TW = (W - 2 - (COLS - 1) * GAP) / COLS

tiles = []
for i, (n, title, l1, l2) in enumerate(LAYERS):
    x = 1 + (i % COLS) * (TW + GAP)
    y = TOP + (i // COLS) * (TH + 16)
    tiles.append(f'''  <rect x="{x:.1f}" y="{y}" width="{TW:.1f}" height="{TH}" rx="12" class="tile"/>
  <rect x="{x:.1f}" y="{y}" width="4" height="{TH}" rx="2" fill="#39d98a"/>
  <text x="{x + 20:.1f}" y="{y + 30}" class="n">{n}</text>
  <text x="{x + 52:.1f}" y="{y + 30}" class="t">{escape(title)}</text>
  <text x="{x + 20:.1f}" y="{y + 60}" class="l">{escape(l1)}</text>
  <text x="{x + 20:.1f}" y="{y + 80}" class="l">{escape(l2)}</text>''')

ROWS = -(-len(LAYERS) // COLS)
H = TOP + ROWS * TH + (ROWS - 1) * 16 + 2
label = ("helm-platform-charts, platform security built in public: " + STATS.lower() + ". "
         + "; ".join(f"{n} {t}: {a} {b}" for n, t, a, b in LAYERS))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
  <defs>
    <style>text{{font-family:{FONT}}}.h{{font-size:19px;font-weight:700;fill:#e3efe6}}.s{{font-size:11px;fill:#6f9a7a;letter-spacing:1.2px}}.n{{font-size:15px;font-weight:700;fill:#5dffa8}}.t{{font-size:14px;font-weight:700;fill:#e3efe6}}.l{{font-size:11.5px;fill:#c9d6cc}}.tile{{fill:#0b110d;stroke:#39d98a;stroke-opacity:.3;stroke-width:1.2}}</style>
  </defs>
  <circle cx="10" cy="22" r="5" fill="#39d98a"/>
  <text x="26" y="28" class="h">helm-platform-charts</text>
  <text x="{W - 4}" y="27" class="s" text-anchor="end">{STATS}</text>
{chr(10).join(tiles)}
</svg>
'''
Path("assets/platform-security.svg").write_text(svg)
print("assets/platform-security.svg")
