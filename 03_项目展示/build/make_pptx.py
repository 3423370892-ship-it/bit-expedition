# -*- coding: utf-8 -*-
"""把 shots/*.png 组装成 16:9 的《比特远征》项目展示 PPTX，并写讲稿备注。"""
import os, sys, glob
from pptx import Presentation
from pptx.util import Inches

ROOT = r"C:\Users\lenovo\Desktop\logic workshop\比特远征"
SHOTS = os.path.join(ROOT, "02_开发工程", "shots")
OUT = os.path.join(ROOT, "03_项目展示", "比特远征_项目展示.pptx")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import NOTES

ORDER = [
    "s0_cover.png", "s1_tline.png", "s2_one.png", "s3_world.png", "s4_content.png",
    "s5_mechanics.png", "s6_demo.png", "s7_board.png", "s8_tech.png", "s9_fixes.png",
    "s10_end.png", "s11_try.png", "s12_next.png",
]
assert len(ORDER) == len(NOTES) == 13, (len(ORDER), len(NOTES))

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

for i, name in enumerate(ORDER):
    p = os.path.join(SHOTS, name)
    if not os.path.exists(p):
        raise SystemExit("missing " + p)
    s = prs.slides.add_slide(blank)
    s.shapes.add_picture(p, 0, 0, width=prs.slide_width, height=prs.slide_height)
    s.notes_slide.notes_text_frame.text = NOTES[i]

os.makedirs(os.path.dirname(OUT), exist_ok=True)
prs.save(OUT)

# 自检
prs2 = Presentation(OUT)
print("pages:", len(prs2.slides))
for i, s in enumerate(prs2.slides, 1):
    n = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
    pics = [sh for sh in s.shapes if sh.shape_type == 13]
    print(i, len(pics), "pic |", len(n), "chars notes")
print("saved:", OUT, os.path.getsize(OUT))
