#!/usr/bin/env python3
"""Luggage site pin, 1000x1500. Run from repo root:
python3 queue/make_pin.py PHOTO OUT "WHITE LINE" "ORANGE LINE" "Subline" FONTDIR
FONTDIR: npm pack @fontsource/barlow-condensed (untar into FONTDIR/cond) and @fontsource/barlow (into FONTDIR/reg)."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
photo, out, l1, l2, sub, fd = sys.argv[1:7]
NAVY, ORANGE, WHITE = '#001850', '#ff8a00', '#ffffff'
def cond(s): return ImageFont.truetype(f'{fd}/cond/package/files/barlow-condensed-latin-800-normal.woff', s)
body = lambda s: ImageFont.truetype(f'{fd}/reg/package/files/barlow-latin-700-normal.woff', s)
im = Image.new('RGB', (1000, 1500), NAVY); d = ImageDraw.Draw(im)
def fit(text, make, size, width=900):
    while d.textlength(text, font=make(size)) > width: size -= 2
    return make(size)
y = 50
for text, color in ((l1.upper(), WHITE), (l2.upper(), ORANGE)):
    f = fit(text, cond, 150); d.text((500, y), text, font=f, fill=color, anchor='ma'); y += int(f.size * 1.08)
y += 14
f = fit(sub, body, 46); d.text((500, y), sub, font=f, fill=WHITE, anchor='ma'); y += 80
im.paste(ImageOps.fit(Image.open(photo).convert('RGB'), (1000, 1410 - y), Image.LANCZOS, centering=(0.5, float(sys.argv[7]) if len(sys.argv) > 7 else 0.6)), (0, y))
d.text((500, 1455), 'luggagesizeandweight.com', font=body(40), fill=WHITE, anchor='mm')
im.save(out, quality=88)
