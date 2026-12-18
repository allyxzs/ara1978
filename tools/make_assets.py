#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACC = (34, 211, 238)
BG, PANEL, LINE, TXT, MUT = (11,15,23), (22,32,47), (38,52,76), (232,237,245), (159,176,199)
TITLE = 'Tropical Fruit Atlas'
SUB = 'Ripeness windows and prep for twelve tropical fruits.'
STATS = [('Days to ready', 2), ('Edible (g)', 780), ('Keep (days)', 3), ('Fruits', 4)]
N = 1978

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        p = base + name
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def motif(d, cx, cy, s, phase=0.0):
    for i in range(10):
        x = cx-190*s+i*38*s
        d.rectangle([x, cy-118*s, x+38*s, cy-84*s], fill=ACC if i % 2 == 0 else (14,116,144))
        d.pieslice([x, cy-96*s, x+38*s, cy-72*s], 0, 180, fill=ACC if i % 2 == 0 else (14,116,144))
    cols = [(245,158,11), ACC, (244,114,182), (163,230,53), (250,204,21), (251,146,60)]
    for i, col in enumerate(cols):
        x = cx+(-168+(i % 3)*118)*s; y = cy+(-58+(i//3)*72)*s
        d.rounded_rectangle([x, y, x+104*s, y+58*s], radius=9*s, fill=PANEL, outline=LINE, width=3)
        bob = 3*math.sin(phase+i)
        d.ellipse([x+14*s, y+12*s+bob, x+44*s, y+42*s+bob], fill=col)
        d.ellipse([x+44*s, y+6*s-bob, x+70*s, y+32*s-bob], fill=col)
        d.ellipse([x+66*s, y+20*s+bob, x+90*s, y+44*s+bob], fill=col)

def frame(wpx, hpx, phase=0.0, full=True):
    img = Image.new("RGB", (wpx, hpx), BG)
    d = ImageDraw.Draw(img)
    for i in range(160):
        d.line([(wpx-i*3, 0), (wpx, i*2)], fill=tuple(int(BG[c]+(ACC[c]-BG[c])*0.10*(1-i/160)) for c in range(3)))
    d.text((48, 40), f"ara{N}", font=font(30, True), fill=ACC)
    d.text((48, 82), TITLE, font=font(44 if full else 34, True), fill=TXT)
    d.text((48, 140 if full else 128), SUB[:74], font=font(21), fill=MUT)
    for i, lab in enumerate(("EN", "PT", "ES")):
        x = wpx-250+i*66
        d.rounded_rectangle([x, 44, x+56, 84], radius=20, fill=ACC if i == 0 else PANEL, outline=LINE)
        d.text((x+14, 54), lab, font=font(19, True), fill=BG if i == 0 else MUT)
    motif(d, wpx//2, int(hpx*0.52), 1.45 if full else 1.05, phase)
    if full:
        cw = (wpx-96-3*16)//4
        for i, (lab, val) in enumerate(STATS[:4]):
            x = 48+i*(cw+16); y = hpx-168
            d.rounded_rectangle([x, y, x+cw, y+118], radius=18, fill=PANEL, outline=LINE, width=2)
            d.text((x+20, y+18), str(val), font=font(38, True), fill=ACC)
            d.text((x+20, y+72), lab.upper()[:26], font=font(16, True), fill=MUT)
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1280, 800).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(800, 500, phase=i*0.45, full=False) for i in range(14)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=110, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
