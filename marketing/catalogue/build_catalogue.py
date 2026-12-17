"""Build the Kala Kari Creations product catalogue PDF.

Inputs (in WORK dir): p1.json (storefront /products.json), fabric.json
(non-cotton fabric -> handles, from the custom.fabric metafield), img/<handle>.jpg.
Usage: python3 build_catalogue.py WORK FONTS OUT.pdf
"""
import json, os, sys, datetime
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader

WORK, FONTS, OUT = sys.argv[1:4]
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "brand", "logo")

for name, f in [("Cinzel", "cinzel600.ttf"), ("CG", "cg500.ttf"), ("CGB", "cg600.ttf"),
                ("Inter", "in500.ttf"), ("InterL", "in300.ttf")]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, f)))
pdfmetrics.registerFont(TTFont("Rupee", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))

MAROON, CREAM, GOLD, GOLD_L = HexColor("#752C39"), HexColor("#F7F2E9"), HexColor("#8E6A2E"), HexColor("#D9BC79")
INK, MUTED, LINE, CARD = HexColor("#2E1F1F"), HexColor("#7A6A62"), HexColor("#E4D9C6"), HexColor("#FFFDF8")
W, H = 595.28, 841.89
M = 34
SITE = "kalakaricreations.com"

# ---------- data ----------
prods = [p for p in json.load(open(os.path.join(WORK, "p1.json")))["products"] if p["product_type"] != "Lanyards"]
fab = {h: k for k, hs in json.load(open(os.path.join(WORK, "fabric.json"))).items() for h in hs}

def fabric(p):
    f = fab.get(p["handle"], "Cotton")
    if f == "Chanderi" and "mul-chanderi" in p["handle"]:
        f = "Mul Chanderi"
    return f

SIZE_ORDER = ["XS", "S", "M", "L", "XL", "XXL", "2XL", "3XL", "4XL", "5XL", "6XL", "Free Size"]
def skey(s):
    return SIZE_ORDER.index(s) if s in SIZE_ORDER else 99

def sizes(p):
    names = [o["name"] for o in p["options"]]
    vs = [v for v in p["variants"] if v["available"]]
    if "Colour" in names:
        ci, si = names.index("Colour"), names.index("Size")
        groups = {}
        for v in vs:
            groups.setdefault(v["option%d" % (ci + 1)], []).append(v["option%d" % (si + 1)])
        return [(c, sorted(s, key=skey)) for c, s in groups.items()]
    return [(None, sorted({v["option1"] for v in vs}, key=skey))]

def price(p):
    ps = sorted({float(v["price"]) for v in p["variants"] if v["available"]})
    f = lambda x: "{:,.0f}".format(x)
    return f(ps[0]) if len(ps) == 1 else "%s – %s" % (f(ps[0]), f(ps[-1]))

CATS = [("3-Piece Dresses", "3-Piece Suits", "Kurta, pants & dupatta"),
        ("2-Piece Sets", "2-Piece Co-ord Sets", "Kurta & pants"),
        ("Kurtis", "Kurtis", "Long & short kurtis"),
        ("Tunics", "Tunics & Tops", "Easy everyday tops"),
        ("Shirts", "Shirts", "Hand-printed & embroidered shirts"),
        ("Shrugs", "Shrugs", "Layering pieces"),
        ("Pants", "Pants", "Relaxed mul cotton pants")]
bycat = {c[0]: [p for p in prods if p["product_type"] == c[0]] for c in CATS}
assert sum(len(v) for v in bycat.values()) == len(prods), "uncategorised product"

# ---------- image prep ----------
CW = (W - 2 * M - 16) / 2          # card width
IH = 262                            # image height
def prep(handle, w, h):
    src = os.path.join(WORK, "img", handle + ".jpg")
    dst = os.path.join(WORK, "img", "%s_%dx%d.jpg" % (handle, w, h))
    if not os.path.exists(dst):
        im = Image.open(src).convert("RGB")
        r, ir = w / h, im.width / im.height
        if 0.5 <= ir <= 1.0:  # portrait: cover-crop, keep the upper body / face
            if ir > r:
                nw = int(im.height * r); x = (im.width - nw) // 2
                im = im.crop((x, 0, x + nw, im.height))
            else:
                nh = int(im.width / r); y = int((im.height - nh) * 0.3)
                im = im.crop((0, y, im.width, y + nh))
            im = im.resize((w, h), Image.LANCZOS)
        else:  # landscape or very tall: contain on cream
            bg = Image.new("RGB", (w, h), (247, 242, 233))
            im.thumbnail((w, h), Image.LANCZOS)
            bg.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); im = bg
        im.save(dst, quality=82, optimize=True, progressive=True)
    return dst

# ---------- drawing helpers ----------
def wrap(text, font, size, width):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if pdfmetrics.stringWidth(t, font, size) <= width: cur = t
        else: lines.append(cur); cur = wd
    lines.append(cur)
    return lines

def rupee_price(c, x, y, txt, size, color, align="left"):
    rw = pdfmetrics.stringWidth("₹", "Rupee", size * 0.92)
    tw = pdfmetrics.stringWidth(txt, "Cinzel", size)
    if align == "right": x -= rw + 1.5 + tw
    c.setFillColor(color)
    c.setFont("Rupee", size * 0.92); c.drawString(x, y, "₹")
    c.setFont("Cinzel", size); c.drawString(x + rw + 1.5, y, txt)

def ornament(c, cx, y, w, color):
    c.setStrokeColor(color); c.setLineWidth(0.6)
    c.line(cx - w / 2, y, cx - 6, y); c.line(cx + 6, y, cx + w / 2, y)
    c.setFillColor(color)
    p = c.beginPath(); p.moveTo(cx, y + 3.5); p.lineTo(cx + 3.5, y); p.lineTo(cx, y - 3.5); p.lineTo(cx - 3.5, y); p.close()
    c.drawPath(p, fill=1, stroke=0)

page_no = [0]
def new_page(c, bg=CREAM):
    if page_no[0]: c.showPage()
    page_no[0] += 1
    c.setFillColor(bg); c.rect(0, 0, W, H, fill=1, stroke=0)

def footer(c):
    c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(M, 30, W - M, 30)
    c.setFillColor(MUTED); c.setFont("Inter", 7.5)
    c.drawString(M, 18, "KALA KARI CREATIONS")
    c.drawCentredString(W / 2, 18, SITE)
    c.drawRightString(W - M, 18, str(page_no[0]))
    c.linkURL("https://" + SITE, (W / 2 - 50, 12, W / 2 + 50, 28))

def header(c, title, sub):
    c.setFillColor(MAROON); c.setFont("Cinzel", 17); c.drawString(M, H - 50, title.upper())
    c.setFillColor(MUTED); c.setFont("CG", 12); c.drawRightString(W - M, H - 49, sub)
    c.setStrokeColor(GOLD); c.setLineWidth(0.8); c.line(M, H - 60, W - M, H - 60)

def card(c, p, x, y_top, num):
    """Draw one product card with its top-left corner at (x, y_top)."""
    h_txt = 88
    c.setFillColor(CARD); c.setStrokeColor(LINE); c.setLineWidth(0.6)
    c.roundRect(x, y_top - IH - h_txt, CW, IH + h_txt, 4, fill=1, stroke=1)
    img = prep(p["handle"], int(CW * 2.6), int(IH * 2.6))
    c.drawImage(ImageReader(img), x, y_top - IH, CW, IH)
    url = "https://%s/products/%s" % (SITE, p["handle"])
    c.linkURL(url, (x, y_top - IH, x + CW, y_top))
    # product number badge, top-right of the photo
    c.setFillColor(MAROON); c.setStrokeColor(GOLD_L); c.setLineWidth(1)
    c.roundRect(x + CW - 50, y_top - 26, 42, 18, 9, fill=1, stroke=1)
    c.setFillColor(CREAM); c.setFont("Cinzel", 9.5)
    c.drawCentredString(x + CW - 29, y_top - 20.5, "No. %d" % num)
    if "New Arrivals" in p["tags"]:
        c.setFillColor(MAROON); c.roundRect(x + 8, y_top - 24, 66, 15, 2, fill=1, stroke=0)
        c.setFillColor(CREAM); c.setFont("Inter", 6.8); c.drawCentredString(x + 41, y_top - 19, "NEW ARRIVAL")
    pad, tw = 10, CW - 20
    y = y_top - IH - 17
    # title
    size = 12.5
    lines = wrap(p["title"], "CGB", size, tw)
    while len(lines) > 2 and size > 10:
        size -= 0.5; lines = wrap(p["title"], "CGB", size, tw)
    c.setFillColor(INK); c.setFont("CGB", size)
    for ln in lines[:3]:
        c.drawString(x + pad, y, ln); y -= size + 1.2
    # fabric / sizes / price rows
    yb = y_top - IH - h_txt + 11
    c.setStrokeColor(LINE); c.line(x + pad, yb + 33, x + CW - pad, yb + 33)
    c.setFillColor(MUTED); c.setFont("Inter", 6.6); c.drawString(x + pad, yb + 22, "FABRIC")
    c.setFillColor(INK); c.setFont("CGB", 11); c.drawString(x + pad + 34, yb + 21.5, fabric(p))
    rupee_price(c, x + CW - pad, yb + 21, price(p), 12.5, MAROON, align="right")
    c.setFillColor(MUTED); c.setFont("Inter", 6.6); c.drawString(x + pad, yb + 3, "SIZES")
    sx = x + pad + 34
    groups = sizes(p)
    if len(groups) > 1:
        # several colours: list them on a panel over the bottom of the photo
        lines = ["%s  —  %s" % (col, ", ".join(ss)) for col, ss in groups]
        ph = 14 + 12.5 * len(lines)
        c.saveState()
        c.setFillColor(CREAM); c.setFillAlpha(0.9)
        c.rect(x, y_top - IH, CW, ph, fill=1, stroke=0)
        c.restoreState()
        c.setFillColor(MAROON); c.setFont("Inter", 6.4)
        c.drawString(x + pad, y_top - IH + ph - 9, "AVAILABLE COLOURS & SIZES")
        c.setFillColor(INK); c.setFont("CGB", 10)
        for k, ln in enumerate(lines):
            c.drawString(x + pad, y_top - IH + ph - 21 - 12.5 * k, ln)
        allsz = sorted({s_ for _, ss in groups for s_ in ss}, key=skey)
        groups = [(None, allsz)]
    for colour, ss in groups:
        for s_ in ss:
            bw = max(18, pdfmetrics.stringWidth(s_, "Inter", 7) + 9)
            c.setStrokeColor(GOLD); c.setFillColor(CARD); c.setLineWidth(0.6)
            c.roundRect(sx, yb, bw, 12, 2, fill=1, stroke=1)
            c.setFillColor(INK); c.setFont("Inter", 7); c.drawCentredString(sx + bw / 2, yb + 3.6, s_)
            sx += bw + 3

# ---------- build ----------
c = canvas.Canvas(OUT, pagesize=(W, H))
c.setTitle("Kala Kari Creations – Product Catalogue"); c.setAuthor("Kala Kari Creations")
today = datetime.date.today()

# layout pass to know page numbers for contents
PER = 4
start, pg = {}, 3
first, n = {}, 1
for key, *_ in CATS:
    if bycat[key]:
        start[key] = pg; pg += -(-len(bycat[key]) // PER)
        first[key] = n; n += len(bycat[key])

# cover
new_page(c, MAROON)
c.setStrokeColor(GOLD_L); c.setLineWidth(0.8); c.rect(18, 18, W - 36, H - 36)
c.setLineWidth(0.4); c.rect(23, 23, W - 46, H - 46)
c.drawImage(os.path.join(LOGO, "kalakari-logo-horizontal-inverse.png"), W / 2 - 170, H - 175, 340, 340 * 300 / 1024, mask="auto")
ornament(c, W / 2, H - 200, 160, GOLD_L)
c.setFillColor(CREAM); c.setFont("Cinzel", 30); c.drawCentredString(W / 2, H - 250, "THE COLLECTION")
c.setFont("CG", 15); c.setFillColor(GOLD_L)
c.drawCentredString(W / 2, H - 274, "Handcrafted Indian ethnic wear  ·  %s %d" % (today.strftime("%B"), today.year))
hero = [p for p in bycat["3-Piece Dresses"][:1] + bycat["2-Piece Sets"][:1] + bycat["Kurtis"][:1]]
hw, hh, gap = 162, 285, 11
x0 = (W - (3 * hw + 2 * gap)) / 2
for i, p in enumerate(hero):
    hx = x0 + i * (hw + gap)
    c.setFillColor(GOLD_L); c.rect(hx - 3, 222 - 3, hw + 6, hh + 6, fill=1, stroke=0)
    c.drawImage(ImageReader(prep(p["handle"], hw * 3, hh * 3)), hx, 222, hw, hh)
c.setFillColor(CREAM); c.setFont("CG", 14)
c.drawCentredString(W / 2, 180, "Jaipuri hand-block prints  ·  Lucknowi chikankari  ·  Ajrakh  ·  Chanderi & silk")
ornament(c, W / 2, 158, 120, GOLD_L)
c.setFont("Inter", 9); c.setFillColor(GOLD_L)
c.drawCentredString(W / 2, 70, "%s   ·   @kalakaricreations27   ·   +91 94081 14592" % SITE)
c.linkURL("https://" + SITE, (W / 2 - 160, 62, W / 2 + 160, 82))

# contents
new_page(c)
c.drawImage(os.path.join(LOGO, "kalakari-logo-horizontal.png"), W / 2 - 110, H - 130, 220, 220 * 300 / 1024, mask="auto")
c.setFillColor(MAROON); c.setFont("Cinzel", 20); c.drawCentredString(W / 2, H - 185, "INSIDE THIS CATALOGUE")
ornament(c, W / 2, H - 202, 140, GOLD)
y = H - 260
for key, name, sub in CATS:
    if key not in start: continue
    c.setFillColor(INK); c.setFont("CGB", 19); c.drawString(M + 50, y, name)
    c.setFillColor(MUTED); c.setFont("CG", 12.5); c.drawString(M + 50, y - 17, "%s  ·  %d design%s  ·  No. %s" % (sub, len(bycat[key]), "" if len(bycat[key]) == 1 else "s", first[key] if len(bycat[key]) == 1 else "%d – %d" % (first[key], first[key] + len(bycat[key]) - 1)))
    c.setFillColor(MAROON); c.setFont("Cinzel", 15); c.drawRightString(W - M - 50, y, "%02d" % start[key])
    c.setStrokeColor(LINE); c.setDash(1, 3)
    c.line(M + 60 + pdfmetrics.stringWidth(name, "CGB", 19), y + 3, W - M - 80, y + 3); c.setDash()
    c.linkRect("", key, (M + 40, y - 24, W - M - 40, y + 20), relative=0)
    y -= 56
c.setFillColor(CARD); c.setStrokeColor(LINE); c.roundRect(M + 40, 70, W - 2 * M - 80, 92, 6, fill=1, stroke=1)
c.setFillColor(INK); c.setFont("CGB", 13); c.drawCentredString(W / 2, 138, "How to order")
c.setFont("CG", 12); c.setFillColor(MUTED)
c.drawCentredString(W / 2, 118, "Tap any photo to open the product on our website, or WhatsApp us the product")
c.drawCentredString(W / 2, 103, "number and size at +91 94081 14592. Each piece is handcrafted in small batches,")
c.drawCentredString(W / 2, 88, "so sizes shown are what is in stock on %s." % today.strftime("%d %B %Y").lstrip("0"))
footer(c)

# product pages
num = [0]
for key, name, sub in CATS:
    items = bycat[key]
    for i in range(0, len(items), PER):
        new_page(c)
        if i == 0: c.bookmarkPage(key); c.addOutlineEntry(name, key, 0)
        header(c, name, sub if i == 0 else "%s  ·  continued" % sub)
        for j, p in enumerate(items[i:i + PER]):
            col, row = j % 2, j // 2
            num[0] += 1
            card(c, p, M + col * (CW + 16), H - 76 - row * (IH + 88 + 12), num[0])
        footer(c)

# back cover
new_page(c, MAROON)
c.setStrokeColor(GOLD_L); c.setLineWidth(0.8); c.rect(18, 18, W - 36, H - 36)
c.drawImage(os.path.join(LOGO, "kalakari-logo-stacked-gold-flat.png"), W / 2 - 110, H / 2 + 20, 220, 220 * 1068 / 1200, mask="auto")
c.setFillColor(CREAM); c.setFont("Cinzel", 17); c.drawCentredString(W / 2, H / 2 - 20, "SHOP THE COLLECTION")
ornament(c, W / 2, H / 2 - 38, 140, GOLD_L)
c.setFont("CG", 15)
for k, (lbl, val, url) in enumerate([("Website", SITE, "https://" + SITE),
                                      ("Instagram", "@kalakaricreations27", "https://www.instagram.com/kalakaricreations27"),
                                      ("Call / WhatsApp", "+91 94081 14592", "https://wa.me/919408114592")]):
    yy = H / 2 - 75 - k * 30
    c.setFillColor(GOLD_L); c.setFont("Inter", 8); c.drawRightString(W / 2 - 10, yy + 1, lbl.upper())
    c.setFillColor(CREAM); c.setFont("CGB", 15); c.drawString(W / 2 + 4, yy, val)
    c.linkURL(url, (W / 2, yy - 4, W / 2 + 200, yy + 14))
c.setFillColor(GOLD_L); c.setFont("CG", 11.5)
c.drawCentredString(W / 2, 70, "Prices in Indian Rupees. Availability as on %s." % today.strftime("%d %B %Y").lstrip("0"))
c.save()
print("pages", page_no[0], "products", len(prods))
