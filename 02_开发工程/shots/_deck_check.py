# -*- coding: utf-8 -*-
import os
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
for n in ["s0_cover", "s1_tline", "s2_one", "s3_world", "s4_content", "s5_mechanics", "s6_demo", "s7_board", "s8_tech", "s9_fixes", "s10_end"]:
    p = os.path.join(D, n + ".png")
    im = Image.open(p)
    print(n, im.size)
