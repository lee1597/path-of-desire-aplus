#!/usr/bin/env python3
"""The Path of Desire — KDP A+ Content 이미지 렌더러"""
from PIL import Image, ImageDraw, ImageFont

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

BG = (24, 32, 43)       # deep ink navy
BG2 = (32, 43, 56)
GOLD = (214, 168, 92)
CREAM = (243, 234, 216)
MUTED = (168, 178, 190)

def F(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def centered(draw, text, font, y, fill, W, maxw=None):
    lines = wrap(draw, text, font, maxw or W-120)
    for ln in lines:
        w = draw.textlength(ln, font=font)
        draw.text(((W-w)/2, y), ln, font=font, fill=fill)
        y += font.size + int(font.size*0.32)
    return y

def header():
    W,H = 970,600
    im = Image.new("RGB",(W,H),BG)
    d = ImageDraw.Draw(im)
    # subtle horizontal rule band
    for i in range(6):
        d.line([(0, 430+i*26),(W, 430+i*26)], fill=(34,45,58))
    d.line([(80,120),(W-80,120)], fill=GOLD, width=2)
    d.text((80,60), "THE PATH OF DESIRE", font=F(SANS_B,30), fill=GOLD)
    y = centered(d, "From a Single Peppercorn to Amazon’s Robots", F(SERIF_B,58), 150, CREAM, W)
    centered(d, "Who Moved the Goods, and Who Paid the Price", F(SERIF_I,30), y+18, MUTED, W)
    centered(d, "A five-thousand-year history of logistics", F(SERIF_R,28), 500, CREAM, W)
    d.line([(80,470),(W-80,470)], fill=GOLD, width=2)
    im.save("img/01_header_970x600.png")

def three_images():
    specs = [
        ("01", "A berry that emptied an empire", "Pepper from India, carried north by Rome until the treasury ran dry."),
        ("02", "Where risk became capital", "The Tea Horse Road and Lloyd’s coffeehouse: the first price of a safe crossing."),
        ("03", "The box that folded the world", "The steel container, Suez, the chip — distance turned into a number."),
    ]
    for num, head, body in specs:
        W=H=300
        im = Image.new("RGB",(W,H),BG2)
        d = ImageDraw.Draw(im)
        d.rectangle([0,0,W-1,H-1], outline=(60,76,94))
        d.text((22,20), num, font=F(SANS_B,18), fill=GOLD)
        d.line([(22,52),(W-22,52)], fill=(60,76,94), width=1)
        y = 70
        for ln in wrap(d, head, F(SERIF_B,26), W-44):
            d.text((22,y), ln, font=F(SERIF_B,26), fill=CREAM); y += 32
        y += 10
        for ln in wrap(d, body, F(SANS_R,16), W-44):
            d.text((22,y), ln, font=F(SANS_R,16), fill=MUTED); y += 22
        im.save(f"img/02_three_{num}_300x300.png")

def single_highlight():
    W=H=300
    im = Image.new("RGB",(W,H),BG2)
    d = ImageDraw.Draw(im)
    d.rectangle([0,0,W-1,H-1], outline=(60,76,94))
    d.text((22,22), "80+ FIGURES", font=F(SANS_B,20), fill=GOLD)
    y=60
    for ln in wrap(d, "Each chapter opens with a period source and returns to the people who carried the load.", F(SERIF_R,21), W-44):
        d.text((22,y), ln, font=F(SERIF_R,21), fill=CREAM); y += 27
    im.save("img/03_highlight_300x300.png")

if __name__ == "__main__":
    header(); three_images(); single_highlight()
    print("done")
