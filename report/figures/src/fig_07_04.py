# -*- coding: utf-8 -*-
"""Figure 7.4 - The two segmenters.

One machine counts and one times, and they are the same machine with the entry
comparison reversed. Drawn together so that the symmetry is visible, and so
that the asymmetry inside the engaged state is too: a counting exercise
resolves three phases within one engaged segment, a hold resolves one.

Both panels keep their return transition inside their own frame, down a lane
on the left. That is what let the two machines stay side by side on a canvas
narrow enough for the labels to print.
"""
from kit import *

NAME = "fig-7-4-segmenters"

W, H = 640, 730
FY, FH, FW = 56, 650, 296


def simple(x, y, w, name, sub):
    return box(x, y, w, 52, name, sub, cls="boxp")


def composite(x, y, w, h, name, sub):
    out = f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" class="box"/>\n'
    out += txt(x + 16, y + 28, name, "tb")
    out += txt(x + 16, y + 48, sub, "s")
    out += (f'  <line x1="{x}" y1="{y+62}" x2="{x+w}" y2="{y+62}" '
            f'stroke="{HAIR}" stroke-width="1.2"/>\n')
    return out


def notes(x, y, lines):
    out = ""
    for i, t in enumerate(lines):
        out += txt(x, y + i * 20, t, "e")
    return out


def build():
    b = ""

    # ---- Left panel: a counting exercise ------------------------------
    b += f'  <rect x="16" y="{FY}" width="{FW}" height="{FH}" rx="8" class="reg"/>\n'
    b += txt(56, 80, "A repetition: the driver", "h")
    b += txt(56, 100, "falls to enter", "h")
    b += txt(56, 120, "Squat, push-up", "s")

    b += start_node(141, 148)
    b += simple(56, 176, 170, "Not engaged", "phase: idle")
    b += line(141, 159, 141, 176)
    b += line(141, 228, 141, 306)
    b += txt(155, 254, "driver < enter bound", "s")
    b += txt(155, 274, "/ open a segment", "s")

    b += composite(56, 306, 240, 196, "Engaged", "the segment is open")
    b += txt(72, 388, "the phase, per frame:", "sb")
    for i, (cond, ph) in enumerate([
        ("driver still falling", "descent"),
        ("driver still rising", "ascent"),
        ("otherwise, in the band", "bottom"),
        ("of the running extreme", ""),
    ]):
        b += txt(72, 412 + i * 22, cond, "s")
        if ph:
            b += txt(280, 412 + i * 22, ph, "mb", "end")

    b += path("M 100 502 V 582 H 36 V 202 H 56")
    b += txt(114, 522, "driver >= exit bound", "s")
    b += txt(114, 542, "/ count it if its length is", "s")
    b += txt(114, 562, "within the declared bounds", "s")

    b += notes(56, 610, [
        "The direction test is applied on both",
        "sides of the extremum. Testing the",
        "band first would make every",
        "descending frame read as the bottom,",
        "because the running extreme tracks it.",
    ])

    # ---- Right panel: a hold -------------------------------------------
    b += f'  <rect x="328" y="{FY}" width="{FW}" height="{FH}" rx="8" class="reg"/>\n'
    b += txt(368, 80, "A hold: the driver rises", "h")
    b += txt(368, 100, "to enter", "h")
    b += txt(368, 120, "Front plank", "s")

    b += start_node(453, 148)
    b += simple(368, 176, 170, "Not engaged", "phase: out")
    b += line(453, 159, 453, 176)
    b += line(453, 228, 453, 306)
    b += txt(467, 254, "driver >= enter bound", "s")
    b += txt(467, 274, "/ open a segment", "s")

    b += composite(368, 306, 240, 96, "Engaged", "phase: holding")
    b += txt(384, 392, "no descent, bottom or ascent", "s")

    b += path("M 412 402 V 482 H 348 V 202 H 368")
    b += txt(426, 422, "driver < exit bound", "s")
    b += txt(426, 442, "/ add the duration, if it", "s")
    b += txt(426, 462, "lasted at least the minimum", "s")

    b += notes(368, 520, [
        "All three phase roles collapse onto",
        "the held phase, so a fault scoped to",
        "it is evaluated for the whole hold. A",
        "plank reports seconds, not a count,",
        "and that is the only evaluator",
        "feature the second movement",
        "category cost.",
    ])
    return svg(W, H, b)
