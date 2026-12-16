"""Wide README version of the Golden Jacket badge graphic (golden-jacket.png).

Adapted from ~/MyCommunityBuilderBlogs/golden-jacket/arrival/make-badges.py: same gold
palette, gold gradient text and official AWS badge artwork, laid out landscape for GitHub.
Run: python3 assets/src/make-golden-jacket.py
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

B = os.path.expanduser("~/MyCommunityBuilderBlogs/golden-jacket/badges")
OUT = os.path.join(os.path.dirname(__file__), "..", "golden-jacket.png")
W, H = 2000, 760
INTER = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(f"{INTER}InterDisplay-{w}.otf", s)

BG_L, BG_R = (20, 16, 10), (6, 6, 5)
GOLD, GOLD_LIGHT, GOLD_DEEP = (232, 180, 70), (255, 228, 150), (150, 100, 30)
WHITE, SOFT, LINE = (245, 240, 230), (175, 165, 145), (60, 52, 40)

ROWS = [
    ("PROFESSIONAL", ["solutions-architect-professional", "devops-engineer-professional", "generative-ai-developer-professional"]),
    ("SPECIALTY", ["security-specialty", "advanced-networking-specialty"]),
    ("ASSOCIATE", ["solutions-architect-associate", "developer-associate", "cloudops-engineer-associate",
                   "data-engineer-associate", "machine-learning-engineer-associate"]),
    ("FOUNDATIONAL", ["cloud-practitioner", "ai-practitioner"]),
]


def hgrad():
    g = Image.new("RGB", (W, 1))
    for x in range(W):
        t = x / (W - 1)
        g.putpixel((x, 0), tuple(int(BG_L[i] + (BG_R[i] - BG_L[i]) * t) for i in range(3)))
    return g.resize((W, H))


def glow(c, cx, cy, r, col, a):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse([cx - r, cy - r, cx + r, cy + r], fill=a)
    c.paste(Image.new("RGB", (W, H), col), (0, 0), m.filter(ImageFilter.GaussianBlur(r * 0.55)))


def gold_text(c, xy, text, font, anchor):
    m = Image.new("L", c.size, 0)
    ImageDraw.Draw(m).text(xy, text, font=font, fill=255, anchor=anchor)
    x0, _, x1, _ = m.getbbox()
    g = Image.new("RGB", c.size)
    gd = ImageDraw.Draw(g)
    stops = [(0, GOLD_DEEP), (0.45, GOLD), (0.6, GOLD_LIGHT), (1, GOLD)]
    for x in range(x0, x1 + 1):
        t = (x - x0) / max(1, x1 - x0)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= t <= b:
                k = (t - a) / (b - a)
                gd.line([(x, 0), (x, H)], fill=tuple(int(ca[i] + (cb[i] - ca[i]) * k) for i in range(3)))
                break
    c.paste(g, (0, 0), m)


def badge(slug, size):
    im = Image.open(f"{B}/aws-certified-{slug}.png").convert("RGBA")
    return im.resize((size, size), Image.LANCZOS)


c = hgrad()
glow(c, 360, 330, 320, (90, 62, 18), 120)
d = ImageDraw.Draw(c)

# Rounded frame, like the other README cards
frame = Image.new("L", (W, H), 0)
ImageDraw.Draw(frame).rounded_rectangle([2, 2, W - 3, H - 3], radius=34, outline=255, width=2)
c.paste(Image.new("RGB", (W, H), LINE), (0, 0), frame)

# Left: title block
LX = 90
d.text((LX, 120), "AWS GOLDEN JACKET", font=F("SemiBold", 34), fill=GOLD, anchor="ls")
gold_text(c, (LX - 6, 340), "12 / 12", F("Black", 190), "ls")
d.text((LX, 420), "Every active AWS certification,", font=F("Regular", 40), fill=WHITE, anchor="ls")
d.text((LX, 472), "held at the same time", font=F("Regular", 40), fill=WHITE, anchor="ls")
d.line([(LX, 540), (LX + 520, 540)], fill=LINE, width=2)
d.text((LX, 600), "Awarded December 2026", font=F("Medium", 30), fill=SOFT, anchor="ls")
d.text((LX, 648), "Verified on Credly", font=F("Regular", 26), fill=SOFT, anchor="ls")

# Right: badges, one row per level
RX0, RX1 = 760, W - 70
BS, GAP = 118, 40
y = 70
for label, slugs in ROWS:
    mid = (RX0 + RX1) // 2
    tw = d.textlength(label, font=F("SemiBold", 22))
    d.text((mid, y + 20), label, font=F("SemiBold", 22), fill=GOLD, anchor="ms")
    d.line([(RX0, y + 12), (mid - tw / 2 - 24, y + 12)], fill=LINE, width=2)
    d.line([(mid + tw / 2 + 24, y + 12), (RX1, y + 12)], fill=LINE, width=2)
    row_w = len(slugs) * BS + (len(slugs) - 1) * GAP
    x = mid - row_w // 2
    for s in slugs:
        b = badge(s, BS)
        c.paste(b, (x, y + 34), b)
        x += BS + GAP
    y += BS + 46

c.save(OUT, optimize=True)
print("wrote", os.path.abspath(OUT), c.size)
