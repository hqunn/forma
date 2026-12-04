# -*- coding: utf-8 -*-
"""Compose the logo figure 8.2 prints, from the brand page's lockup row.

Two of the four cards on that row are printed: the logo on a light surface and
the logo on the dark training surface. The horizontal lockup and the app icon
stay in the design file. What the chapter has to show is that the logo works
on both of the two surfaces the product actually uses.

The row is exported from Figma as one image, and its own captions are set at
about three and a half points once the row is placed at `\\textwidth`. So each
lockup is cut out of its card, the cards are drawn again at a height the
artwork actually needs, and the labels are set at nine points, which is the
floor every other figure label in the report holds.

    python -I lockups.py [path to the exported row]

The default input is docs/assets/ui/forma-lockups.png. Output goes to
docs/assets/ui/ and is copied into latex/graphics/ in the same run.
"""
import os
import shutil
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
UI = os.path.abspath(os.path.join(HERE, "..", "..", "assets", "ui"))
GRAPHICS = os.path.abspath(os.path.join(HERE, "..", "latex", "graphics"))

SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(UI, "forma-lockups.png")
NAME = "forma-logo"

TEXTWIDTH = 430.0
TRUEWIDTH = 455.24
LABEL_PT = 9.0
GAP = 24
PAD = 4
# Every length below is in units of the design file, and is multiplied by the
# scale the row was exported at. The export has to carry enough pixels for a
# 455pt figure to print, so it is taken at four times and the geometry follows
# it rather than being written for one scale and silently wrong at another.
INSET = 46                 # above and below the artwork inside its card
INSET_X = 130              # and beside it; the cards are drawn, not cropped
RADIUS = 14
LABEL_GAP = 12
MUTED = (74, 100, 111)
WHITE = (255, 255, 255)

# The row is four 360x300 cards with 32 between them in design units.
ROW_W = 1536
CARD_W, CARD_H, ROW_GAP = 360, 300, 32
CAPTION_TOP = 220          # everything below this in a card is its own caption

# (index of the card in the exported row, label under it)
CARDS = [
    (1, "On a light surface"),
    (2, "On the dark training surface"),
]

FONTS = [
    r"C:\Windows\Fonts\segoeuisb.ttf",
    r"C:\Windows\Fonts\segoeui.ttf",
    r"C:\Windows\Fonts\calibrib.ttf",
]


def font_at(px):
    for path in FONTS:
        if os.path.exists(path):
            return ImageFont.truetype(path, px)
    return ImageFont.load_default()


def wrap(draw, text, font, limit):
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


def artwork(card, bg, caption_top, tol=14, skip=40):
    """The bounding box of everything in the card that is not its background.

    The scan starts inside the card's rounded corners. Outside them the pixel
    is the page, not the card, and on the reversed card the page is white
    against a dark background, which would otherwise make the box the whole
    card and paste a square over the rounded one.
    """
    px = card.load()
    x0, y0, x1, y1 = card.width, caption_top, 0, 0
    for y in range(skip, caption_top):
        for x in range(skip, card.width - skip):
            p = px[x, y]
            if (abs(p[0] - bg[0]) > tol or abs(p[1] - bg[1]) > tol
                    or abs(p[2] - bg[2]) > tol):
                if x < x0:
                    x0 = x
                if x > x1:
                    x1 = x
                if y < y0:
                    y0 = y
                if y > y1:
                    y1 = y
    return (x0, y0, x1 + 1, y1 + 1)


def main():
    row = Image.open(SRC).convert("RGB")
    k = row.width / float(ROW_W)
    labels = [t for _, t in CARDS]
    cap = int(CAPTION_TOP * k)
    arts, bgs = [], []
    for i, _ in CARDS:
        x = int(i * (CARD_W + ROW_GAP) * k)
        card = row.crop((x, 0, x + int(CARD_W * k), cap))
        bg = card.getpixel((4, card.height // 2))
        arts.append(card.crop(artwork(card, bg, cap, skip=int(20 * k))))
        bgs.append(bg)

    n = len(CARDS)
    card_h = max(a.height for a in arts) + int(INSET * k) * 2
    card_w = max(a.width for a in arts) + int(INSET_X * k) * 2
    width = int(PAD * k) * 2 + n * card_w + (n - 1) * int(GAP * k)
    label_px = int(round(LABEL_PT * width / TEXTWIDTH))
    f = font_at(label_px)
    probe = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    rows = max(len(wrap(probe, t, f, card_w - 24)) for t in labels)
    height = (int(PAD * k) * 2 + card_h + int(LABEL_GAP * k)
              + int(label_px * 1.4) + (rows - 1) * int(label_px * 1.3))

    sheet = Image.new("RGB", (width, height), WHITE)
    d = ImageDraw.Draw(sheet)
    for i, (art, bg, label) in enumerate(zip(arts, bgs, labels)):
        x = int(PAD * k) + i * (card_w + int(GAP * k))
        d.rounded_rectangle([x, int(PAD * k), x + card_w - 1,
                             int(PAD * k) + card_h - 1],
                            radius=int(RADIUS * k), fill=bg)
        sheet.paste(art, (int(x + (card_w - art.width) / 2),
                          int(PAD * k + (card_h - art.height) / 2)))
        ly = int(PAD * k) + card_h + int(LABEL_GAP * k)
        for j, part in enumerate(wrap(d, label, f, card_w - 24)):
            d.text((x + card_w / 2, ly + j * int(label_px * 1.3)), part,
                   font=f, fill=MUTED, anchor="ma")

    out = os.path.join(UI, NAME + ".png")
    sheet.save(out, optimize=True)
    if os.path.isdir(GRAPHICS):
        shutil.copyfile(out, os.path.join(GRAPHICS, NAME + ".png"))
    print("  %-14s %5d x %4d px   prints %3.0f pt tall, each card %5.1f pt wide"
          % (NAME, width, height, height * TRUEWIDTH / width,
             card_w * TRUEWIDTH / width))
    print("wrote %s" % out)


if __name__ == "__main__":
    main()
