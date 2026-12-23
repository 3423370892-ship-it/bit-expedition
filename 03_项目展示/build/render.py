# -*- coding: utf-8 -*-
"""Render custom slide HTML (1280x720) via Edge headless screenshot -> PNG.
Usage: python render.py [--force] [name ...]
"""
import os, sys, tempfile, shutil, subprocess, traceback
from urllib.parse import quote

ROOT = r"C:\Users\lenovo\Desktop\logic workshop\比特远征"
SHOTS = os.path.join(ROOT, "02_开发工程", "shots")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
W, H = 1280, 720

def shot(html_path, png_path):
    prof = tempfile.mkdtemp(prefix="edg_")
    tmp = os.path.join(prof, "out.png")
    url = "file:///" + quote(html_path.replace("\\", "/"))
    cmd = [EDGE, "--headless=new", "--disable-gpu", "--no-first-run",
           "--user-data-dir=" + prof, "--window-size=%d,%d" % (W, H),
           "--screenshot=" + tmp, url]
    r = subprocess.run(cmd, cwd=prof, timeout=60, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    err = r.stderr.decode("utf-8", "ignore")
    ok = os.path.exists(tmp) and os.path.getsize(tmp) > 2000
    if ok:
        if os.path.exists(png_path):
            os.remove(png_path)
        shutil.copyfile(tmp, png_path)
    else:
        tail = [l for l in err.splitlines() if "ERROR" in l][-2:]
        print("   edge rc=%s" % r.returncode, " | ".join(tail)[:300])
    shutil.rmtree(prof, ignore_errors=True)
    return ok

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    force = "--force" in sys.argv
    htmls = sorted(f for f in os.listdir(SHOTS) if f.endswith(".html") and not f.startswith("_"))
    if args:
        htmls = [f for f in htmls if any(a in f for a in args)]
    for name in htmls:
        out = os.path.join(SHOTS, name[:-5] + ".png")
        if os.path.exists(out) and not force:
            print("skip", name); continue
        try:
            ok = shot(os.path.join(SHOTS, name), out)
        except Exception:
            traceback.print_exc(); ok = False
        print(("OK  " if ok else "FAIL"), name[:-5] + ".png", os.path.getsize(out) if ok else 0, flush=True)

if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
