"""TaxUp kartochkalari. Ishlatish:
  from tools.cards import card, GREEN, GOLD, RED
  card("images/2026-12-03/1.png", "YANGILIK · 3-dekabr", "Sarlavha", ["band 1", "band 2"])
  card(..., accent=GOLD)            # layfxak
  card(..., big="?")               # test
  card(..., accent=RED, big="15.12") # eslatma
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1080
NAVY = (14, 33, 64)
NAVY2 = (22, 52, 99)
GREEN = (34, 197, 120)
GOLD = (250, 196, 60)
WHITE = (255, 255, 255)
MUTED = (178, 196, 222)

F = "/usr/share/fonts/opentype/inter/"
def font(w, s):
    return ImageFont.truetype(F + {"b": "Inter-Bold.otf", "x": "Inter-ExtraBold.otf",
                                   "m": "Inter-Medium.otf", "r": "Inter-Regular.otf"}[w], s)

def card(path, tag, title, lines, accent=GREEN, big=None):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    # diagonal band
    d.polygon([(0, 0), (W, 0), (W, 120), (0, 260)], fill=NAVY2)
    d.ellipse((W - 330, H - 330, W + 170, H + 170), outline=accent, width=26)
    # brand
    d.rounded_rectangle((70, 70, 150, 150), 18, fill=accent)
    d.text((110, 110), "T", font=font("x", 40), fill=NAVY, anchor="mm")
    d.text((172, 82), "TaxUp", font=font("x", 44), fill=WHITE)
    d.text((174, 132), "by FinPlus · soliq · 1C · buxgalteriya", font=font("m", 22), fill=MUTED)
    # tag pill
    tf = font("b", 30)
    tw = d.textlength(tag, font=tf)
    d.rounded_rectangle((70, 230, 70 + tw + 56, 290), 30, fill=accent)
    d.text((98, 260), tag, font=tf, fill=NAVY, anchor="lm")
    # title
    y = 330
    for ln in textwrap.wrap(title, 22):
        d.text((70, y), ln, font=font("x", 64), fill=WHITE)
        y += 78
    y += 20
    if big:
        d.text((70, y), big, font=font("x", 150), fill=GOLD)
        y += 185
    for ln in lines:
        for i, part in enumerate(textwrap.wrap(ln, 38)):
            d.text((70, y), ("•  " if i == 0 else "    ") + part, font=font("m", 34), fill=MUTED if i else WHITE)
            y += 46
        y += 10
    # footer
    d.line((70, H - 130, W - 70, H - 130), fill=NAVY2, width=3)
    d.text((70, H - 98), "@TaxUp_uz", font=font("b", 30), fill=accent)
    d.text((70, H - 56), "+998 99 967 55 77", font=font("m", 26), fill=MUTED)
    im.save(path, quality=92)

RED = (239, 83, 80)
