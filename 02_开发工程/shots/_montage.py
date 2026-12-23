# -*- coding: utf-8 -*-
import os, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
names = sys.argv[1:]
cols = 2
tw, th = 640, 360
rows = (len(names) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th), (20, 20, 20))
for i, n in enumerate(names):
    im = Image.open(os.path.join(D, n)).convert("RGB").resize((tw, th), Image.LANCZOS)
    sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
out = os.path.join(D, "_montage_%s.png" % (names[0].split("_")[0]))
sheet.save(out)
print(out)
