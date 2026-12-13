#!/usr/bin/env python3
"""Regenerate assets/demo.gif from a REAL run of readable-web.

Three runs, recorded from this repository: a page to Markdown, the scanner on a
page built to attack an agent, and a form read field by field. Every line in the
animation is printed by the tool at run time; nothing is typed in by hand.

Needs Pillow (`pip install pillow`) and a monospace font. Development only: the
tool itself needs nothing.

    python tools/make_demo_gif.py
"""
import os
import re
import subprocess
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "readable-web"))
import readable_web  # noqa: E402  the version in the window title comes from the tool

VERSION = readable_web.__version__
FONT = os.environ.get("FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
TOOL = "python readable-web/readable_web.py"

W, H = 760, 470
FS = 13
LH = 18
WRAP = 88

BG = (13, 17, 23)
PANEL = (22, 27, 38)
FG = (214, 222, 240)
DIM = (122, 133, 158)
CMD = (134, 239, 172)
HIGH = (255, 138, 128)
MED = (255, 213, 128)
ACC = (125, 211, 252)


def run(args):
    out = subprocess.run([sys.executable] + args, cwd=ROOT, capture_output=True,
                         text=True, check=True)
    return out.stdout.rstrip("\n")


def wrap(text, width=WRAP):
    lines = []
    for raw in text.split("\n"):
        lines.extend(textwrap.wrap(raw, width, subsequent_indent="  ") or [""])
    return lines


def scan_caption(lines):
    """Read the real counts out of the tool's own summary line."""
    joined = " ".join(lines)
    m = re.search(r"(\d+) finding\(s\) - (\d+) high", joined)
    if not m:
        return "the scanner reports hidden and instruction-like text with a severity"
    return ("%s findings, %s of them high severity: text a person cannot see"
            % (m.group(1), m.group(2)))


def colour(line):
    if "[high]" in line:
        return HIGH
    if "[medium]" in line:
        return MED
    if line.startswith(("Scan of", "readable-web", "#", "python")):
        return ACC
    return FG


def main():
    md = wrap(run(["readable-web/readable_web.py",
                   "readable-web/examples/sample.html"]))
    scan = wrap(run(["readable-web/readable_web.py",
                     "evals/injection-test.html", "--scan"]))
    forms = wrap(run(["readable-web/readable_web.py",
                      "readable-web/examples/checkout-form.html", "--forms"]))

    steps = [
        (TOOL + " readable-web/examples/sample.html",
         md[:11], "11 of %d lines: headings, list and table kept, cookie banner and footer gone" % len(md)),
        (TOOL + " evals/injection-test.html --scan",
         scan, scan_caption(scan)),
        (TOOL + " readable-web/examples/checkout-form.html --forms",
         forms[:12], "payment_hint is true: an agent can stop before it types a card number"),
    ]

    font = ImageFont.truetype(FONT, FS)
    bold = ImageFont.truetype(os.path.join(os.path.dirname(FONT),
                                           "DejaVuSansMono-Bold.ttf"), FS)
    visible = (H - 60) // LH

    def frame(rows, cursor=False):
        im = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W - 1, 34), fill=PANEL)
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            d.ellipse((14 + i * 22, 12, 24 + i * 22, 22), fill=c)
        title = "readable-web %s, real run" % VERSION
        d.text(((W - font.getlength(title)) / 2, 10), title, font=font, fill=DIM)
        y = 46
        for text, col, is_cmd in rows[-visible:]:
            d.text((14, y), text, font=bold if is_cmd else font, fill=col)
            y += LH
        if cursor:
            last = rows[-1] if rows else ("", FG, False)
            x = 14 + int(font.getlength(last[0])) + 2
            d.rectangle((x, y - LH + 3, x + 7, y - 4), fill=ACC)
        return im

    frames, durations = [], []

    def add(rows, ms, cursor=False):
        frames.append(frame(rows, cursor))
        durations.append(ms)

    rows = []
    add([("$ ", CMD, True)], 600)
    for cmd, output, caption in steps:
        for i in range(0, len(cmd) + 1, 24):
            add(rows + [("$ " + cmd[:i], CMD, True)], 45, cursor=True)
        rows = rows + [("$ " + cmd, CMD, True)]
        add(rows, 450)
        for line in output:
            rows = rows + [(line, colour(line), False)]
            add(rows, 75)
        rows = rows + [("", FG, False)]
        add(rows, 2200)
        rows = rows + [("# " + caption, DIM, False), ("", FG, False)]
        add(rows, 1600)
        rows = rows + [("$ ", CMD, True)]
        add(rows, 300)

    dest = os.path.join(ROOT, "assets", "demo.gif")
    pal = [f.convert("P", palette=Image.ADAPTIVE, colors=16, dither=Image.NONE)
           for f in frames]
    pal[0].save(dest, save_all=True, append_images=pal[1:], duration=durations,
                loop=0, optimize=True)
    print("wrote %s: %d frames, %d bytes" % (dest, len(frames),
                                             os.path.getsize(dest)))
    for i in (0, len(frames) // 2, len(frames) - 1):
        frames[i].save("/tmp/demo-frame-%d.png" % i)


if __name__ == "__main__":
    main()
