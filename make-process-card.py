from reportlab.lib.pagesizes import landscape, letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white, Color

# ── Palette: blues only ──────────────────────────────────────
BG         = HexColor('#080B1E')
CARD       = HexColor('#101433')
CARD_BORD  = HexColor('#1C2254')
BLUE       = HexColor('#2F7BF6')
LIGHT_BLUE = HexColor('#CFE8FF')
MUTED      = HexColor('#5B6FA8')
SOFT       = HexColor('#8EA8D8')

page_w, page_h = landscape(letter)   # 792 × 612
out = "/Users/ryanhaugland/cloud-kids/cloud-kids-process-card.pdf"
c = canvas.Canvas(out, pagesize=(page_w, page_h))

# ── Background ────────────────────────────────────────────────
c.setFillColor(BG)
c.rect(0, 0, page_w, page_h, fill=1, stroke=0)

# ── Faint cloud shapes (bottom-right corner decoration) ───────
def cloud(cx, cy, s, a=0.07):
    col = Color(0.18, 0.47, 0.96, alpha=a)
    c.setFillColor(col)
    for dx, dy, r in [(0,0,22),(20,11,30),(42,2,22)]:
        c.circle(cx+dx*s, cy+dy*s, r*s, fill=1, stroke=0)
    c.rect(cx-18*s, cy-18*s, 82*s, 22*s, fill=1, stroke=0)

cloud(620, 36, 1.8, 0.09)
cloud(700, 530, 1.4, 0.07)
cloud(30, 70, 1.2, 0.07)

# ── Header ────────────────────────────────────────────────────
# cloud kids wordmark (approximated)
c.setFillColor(LIGHT_BLUE)
c.setFont("Helvetica-Bold", 13)
c.drawString(48, page_h - 46, "cloud kids")

# Underline accent
c.setStrokeColor(BLUE)
c.setLineWidth(1.5)
c.line(48, page_h - 50, 48 + 86, page_h - 50)

# Page title — right side
c.setFillColor(MUTED)
c.setFont("Helvetica", 10)
c.drawRightString(page_w - 48, page_h - 46, "How we work")

# Main heading — centered
c.setFillColor(white)
c.setFont("Helvetica-Bold", 28)
c.drawCentredString(page_w / 2, page_h - 90, "The Cycle of Joy")

c.setFillColor(MUTED)
c.setFont("Helvetica", 11)
c.drawCentredString(page_w / 2, page_h - 108, "Every limited drop sets the same cycle in motion.")

# ── Thin horizontal rule under header ─────────────────────────
c.setStrokeColor(HexColor('#1A204C'))
c.setLineWidth(1)
c.line(48, page_h - 118, page_w - 48, page_h - 118)

# ── Step data ─────────────────────────────────────────────────
steps = [
    {
        "num":   "01",
        "word":  "DROP",
        "sub":   "The release",
        "body":  "We drop a limited edition hoodie\nto the cloud kids community.",
    },
    {
        "num":   "02",
        "word":  "GIVE",
        "sub":   "The impact",
        "body":  "More than half of profits fund\nsurprise moments of joy for\nkids in the hospital.",
    },
    {
        "num":   "03",
        "word":  "INFORM",
        "sub":   "The story",
        "body":  "Every participant learns the\nimpact their purchase made\ntogether.",
    },
    {
        "num":   "04",
        "word":  "REPEAT",
        "sub":   "The cycle",
        "body":  "The cycle begins again.\nA new drop. New moments.\nNew community.",
    },
]

# ── Card geometry ─────────────────────────────────────────────
n       = 4
pad_x   = 48
gap     = 18          # gap between cards (arrow space)
avail_w = page_w - 2 * pad_x - (n - 1) * gap
card_w  = avail_w / n
card_h  = 230
card_y  = (page_h - card_h) / 2 - 28
radius  = 10
bar_w   = 4           # left accent bar width

for i, step in enumerate(steps):
    x = pad_x + i * (card_w + gap)

    # ── Drop shadow ───────────────────────────────────────────
    c.setFillColor(Color(0, 0, 0, alpha=0.4))
    c.roundRect(x + 3, card_y - 4, card_w, card_h, radius, fill=1, stroke=0)

    # ── Card body ─────────────────────────────────────────────
    c.setFillColor(CARD)
    c.setStrokeColor(CARD_BORD)
    c.setLineWidth(1)
    c.roundRect(x, card_y, card_w, card_h, radius, fill=1, stroke=1)

    # ── Blue left accent bar ──────────────────────────────────
    # Clip to card shape by drawing a filled rect then re-drawing card border
    c.setFillColor(BLUE)
    # Approximate left-bar with a slim rounded rect
    c.roundRect(x, card_y, bar_w * 2, card_h, radius, fill=1, stroke=0)
    c.rect(x + bar_w, card_y, bar_w, card_h, fill=1, stroke=0)

    inner_x = x + bar_w * 2 + 16   # text left edge
    inner_w = card_w - bar_w * 2 - 24

    # ── Step number (top right) ───────────────────────────────
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 9)
    c.drawRightString(x + card_w - 14, card_y + card_h - 18, step["num"])

    # ── Step word (large title) ───────────────────────────────
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 32)
    c.drawString(inner_x, card_y + card_h - 52, step["word"])

    # ── Subtitle ──────────────────────────────────────────────
    c.setFillColor(BLUE)
    c.setFont("Helvetica", 9.5)
    c.drawString(inner_x, card_y + card_h - 68, step["sub"].upper())

    # ── Thin divider ──────────────────────────────────────────
    c.setStrokeColor(HexColor('#1C2560'))
    c.setLineWidth(0.75)
    c.line(inner_x, card_y + card_h - 76, x + card_w - 14, card_y + card_h - 76)

    # ── Body text ─────────────────────────────────────────────
    c.setFillColor(SOFT)
    c.setFont("Helvetica", 10.5)
    for j, line in enumerate(step["body"].split("\n")):
        c.drawString(inner_x, card_y + card_h - 97 - j * 16, line)

    # ── Arrow to next card ────────────────────────────────────
    if i < n - 1:
        ax     = x + card_w + 2
        ay     = card_y + card_h / 2
        ax_end = ax + gap - 4
        head   = 5

        c.setStrokeColor(MUTED)
        c.setFillColor(MUTED)
        c.setLineWidth(1.2)
        c.line(ax, ay, ax_end - head, ay)

        p = c.beginPath()
        p.moveTo(ax_end, ay)
        p.lineTo(ax_end - head * 1.6, ay + head)
        p.lineTo(ax_end - head * 1.6, ay - head)
        p.close()
        c.drawPath(p, fill=1, stroke=0)

# ── Footer ────────────────────────────────────────────────────
c.setFillColor(HexColor('#1A204C'))
c.setLineWidth(1)
c.line(48, 42, page_w - 48, 42)

c.setFillColor(MUTED)
c.setFont("Helvetica", 9)
c.drawCentredString(page_w / 2, 28,
    "cloudkids.com  ·  By the cloud kids community. Not one person. Everyone who shows up.")

c.save()
print(f"Saved → {out}")
