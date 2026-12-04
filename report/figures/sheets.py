# -*- coding: utf-8 -*-
"""Compose the screen sheets that Chapter 8 prints, from the Figma exports.

One sheet per figure, three screens across, because a sheet of ten prints each
screen at three centimetres and a screen nobody can read is not evidence of a
design. At three across each screen is set at about five centimetres on a
430pt text block, which is seventy per cent of life size, and the label under
each one is set at nine points like every other figure label in the report.

Input is one PNG per artboard, exported from the design file at twice scale
and placed in a directory given on the command line. Output goes to
docs/assets/ui/ and is copied into latex/graphics/ in the same run, for the
reason render.py gives: a copy that has to be remembered is a copy that gets
forgotten, and the built PDF then shows last week's screens.

    python -I sheets.py <dir of artboard PNGs>

The groupings are the chapter's, not the design file's: the design file is
laid out for working on, and the report is laid out for reading.
"""
import os
import shutil
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "assets", "ui"))
GRAPHICS = os.path.abspath(os.path.join(HERE, "..", "latex", "graphics"))

TEXTWIDTH = 430.0          # the LaTeX text block, in points
LABEL_PT = 9.0             # the floor every figure label in the report holds
GAP = 56                   # between screens, in exported pixels
PAD = 8                    # inside the sheet edge
LABEL_GAP = 26             # between a screen and its label

INK = (22, 50, 61)
MUTED = (74, 100, 111)
HAIR = (199, 214, 220)
WHITE = (255, 255, 255)

FONTS = [
    r"C:\Windows\Fonts\segoeuisb.ttf",
    r"C:\Windows\Fonts\segoeui.ttf",
    r"C:\Windows\Fonts\calibrib.ttf",
]

SHEETS = [
    ("forma-screens-1-entry", [
        ("S10-camera-permission", "S10  Camera permission"),
        ("S12-welcome", "S12  Welcome"),
        ("S01-home", "S1  Home"),
    ]),
    ("forma-screens-2-setup", [
        ("S02-exercise-selection", "S2  Exercise selection"),
        ("S03-setup", "S3  Set-up"),
        ("S03g-guide", "S3  the guide, over S3"),
    ]),
    ("forma-screens-3-set", [
        ("S03a-audio-warning", "S3  the cues may not be heard"),
        ("S04-live-session", "S4  Live session"),
        ("S05-set-summary", "S5  Set summary"),
    ]),
    ("forma-screens-4-history", [
        ("S06-session-history", "S6  Session history"),
        ("S07-session-detail", "S7  Session detail"),
        ("S08-fault-detail", "S8  Fault detail"),
    ]),
    ("forma-screens-5-settings", [
        ("S09-settings", "S9  Settings"),
        ("S11-specification-error", "S11  Specification error"),
        ("S17-account", "S17  Account"),
    ]),
    ("forma-screens-6-sign-in", [
        ("S13-sign-in", "S13  Sign in"),
        ("S14-create-account", "S14  Create account"),
        ("S15-forgot-password", "S15  Forgot password"),
        ("S16-set-new-password", "S16  Set a new password"),
    ]),
]


def font_at(px):
    for path in FONTS:
        if os.path.exists(path):
            return ImageFont.truetype(path, px)
    return ImageFont.load_default()


def wrap(draw, text, font, limit):
    """Break a label onto a second line rather than let it run off the sheet."""
    if draw.textlength(text, font=font) <= limit:
        return [text]
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if cur and draw.textlength(trial, font=font) > limit:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def compose(src, name, items):
    shots = [Image.open(os.path.join(src, f + ".png")).convert("RGB")
             for f, _ in items]
    n = len(shots)
    sw = max(s.width for s in shots)
    sh = max(s.height for s in shots)

    width = PAD * 2 + n * sw + (n - 1) * GAP
    # Every sheet is set to the same text width, so the label's size in pixels
    # has to follow the sheet's width for its size in points to stay fixed.
    label_px = int(round(LABEL_PT * width / TEXTWIDTH))
    f = font_at(label_px)
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    rows = max(len(wrap(probe, lab, f, sw - 24)) for _, lab in items)
    height = (PAD * 2 + sh + LABEL_GAP + int(label_px * 1.4)
              + (rows - 1) * int(label_px * 1.3))

    sheet = Image.new("RGB", (width, height), WHITE)
    d = ImageDraw.Draw(sheet)

    for i, (shot, (_, label)) in enumerate(zip(shots, items)):
        x = PAD + i * (sw + GAP)
        sheet.paste(shot, (x, PAD))
        d.rectangle([x, PAD, x + shot.width - 1, PAD + shot.height - 1],
                    outline=HAIR, width=3)
        ly = PAD + sh + LABEL_GAP
        for j, part in enumerate(wrap(d, label, f, sw - 24)):
            d.text((x + sw / 2, ly + j * int(label_px * 1.3)), part,
                   font=f, fill=MUTED, anchor="ma")

    path = os.path.join(OUT, name + ".png")
    sheet.save(path, optimize=True)
    return path, sheet.size


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage: python -I sheets.py <dir of artboard PNGs>")
    src = sys.argv[1]
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    for name, items in SHEETS:
        path, size = compose(src, name, items)
        px_per_pt = size[0] / TEXTWIDTH
        one = (size[0] - PAD * 2 - (len(items) - 1) * GAP) / len(items)
        print("  %-28s %5d x %5d px   each screen %5.1f pt wide"
              % (name, size[0], size[1], one / px_per_pt))
        if os.path.isdir(GRAPHICS):
            shutil.copyfile(path, os.path.join(GRAPHICS, name + ".png"))
    print("wrote %d sheet(s) to %s" % (len(SHEETS), OUT))
    print("copied %d sheet(s) into %s" % (len(SHEETS), GRAPHICS))


if __name__ == "__main__":
    main()
