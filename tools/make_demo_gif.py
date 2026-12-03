#!/usr/bin/env python3
"""Regenerate assets/demo.gif from a REAL run of readable-web on the bundled sample page.

Needs Pillow (`pip install pillow`) and a monospace font. Development only: the tool itself needs nothing.
Every number and line in the animation is measured or printed at run time, none is typed in.
"""
import os
import subprocess
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SRC = "readable-web/examples/sample.html"
FONT = os.environ.get("FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")


def main():
    raw = os.path.getsize(os.path.join(ROOT, SRC))
    out = subprocess.run([sys.executable, "readable-web/readable_web.py", SRC], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout
    clean = len(out.encode())
    lines = []
    for l in out.rstrip("\n").split("\n"):
        lines += textwrap.wrap(l, 86) or [""]
    cmd1 = "$ wc -c " + SRC
    res1 = "%d %s   <- raw HTML: menu, script, cookie banner, footer" % (raw, SRC)
    cmd2 = "$ python readable-web/readable_web.py " + SRC
    W, H = 1000, 560
    f = ImageFont.truetype(FONT, 16)
    BG, FG, DIM, ACC, GRN = (13, 17, 35), (214, 222, 255), (120, 130, 170), (125, 211, 252), (134, 239, 172)

    def frame(rows):
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, W - 1, H - 1), 12, outline=(40, 48, 90))
        d.rectangle((1, 1, W - 2, 34), fill=(24, 30, 62))
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            d.ellipse((16 + i * 24, 11, 28 + i * 24, 23), fill=c)
        d.text((W // 2 - 100, 9), "readable-web in action", font=f, fill=DIM)
        y = 48
        for txt, col in rows[-((H - 56) // 21):]:
            d.text((16, y), txt, font=f, fill=col)
            y += 21
        return im

    frames, dur = [], []

    def add(rows, ms):
        frames.append(frame(rows))
        dur.append(ms)

    rows = []
    for i in range(0, len(cmd1) + 1, 3):
        add(rows + [(cmd1[:i] + "_", ACC)], 40)
    rows.append((cmd1, ACC)); add(rows, 300)
    rows.append((res1, GRN)); add(rows, 1500)
    rows.append(("", FG))
    for i in range(0, len(cmd2) + 1, 3):
        add(rows + [(cmd2[:i] + "_", ACC)], 40)
    rows.append((cmd2, ACC)); add(rows, 300)
    for l in lines:
        rows.append((l, FG)); add(rows, 70)
    rows.append(("", FG))
    rows.append(("# %d bytes of HTML in, %d bytes of clean Markdown out. Table, list and code kept." % (raw, clean), DIM))
    add(rows, 4000)
    dest = os.path.join(ROOT, "assets", "demo.gif")
    frames[0].save(dest, save_all=True, append_images=frames[1:], duration=dur, loop=0, optimize=True)
    print("wrote %s (%d frames; %d -> %d bytes)" % (dest, len(frames), raw, clean))


if __name__ == "__main__":
    main()
