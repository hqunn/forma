# -*- coding: utf-8 -*-
"""Figure 4.1 - What constrains what, across the decisions of Chapter 4.

Laid out in four layers so that no edge passes behind a box. The two givens
are on the top row; what they bound sits beneath them; and the decisions that
inherit from more than one parent sit on the rows below that.

Row 1 puts the pose engine in the middle because both givens reach it, which
turns what used to be one long diagonal across the drawing into two short
ones. Nothing is routed down a margin any more, and that is what let the
canvas drop to a width at which the labels survive printing.
"""
import math
from kit import *

NAME = "fig-4-1-decision-dependencies"

W, H = 640, 544
BW, BH = 196, 62

R0, R1, R2, R3 = 24, 160, 312, 464


def centre(p):
    return p[0] + BW / 2, p[1] + BH / 2


def clip(cx, cy, sx, sy):
    """Where the ray (sx, sy) leaves the box centred on (cx, cy)."""
    if sx == 0:
        return cx, cy + math.copysign(BH / 2, sy)
    if sy == 0:
        return cx + math.copysign(BW / 2, sx), cy
    t = min(abs((BW / 2) / sx), abs((BH / 2) / sy))
    return cx + sx * t, cy + sy * t


def edge(a, b):
    ax, ay = centre(a)
    bx, by = centre(b)
    dx, dy = bx - ax, by - ay
    p1 = clip(ax, ay, dx, dy)
    p2 = clip(bx, by, -dx, -dy)
    return line(round(p1[0], 1), round(p1[1], 1),
                round(p2[0], 1), round(p2[1], 1), cls="lnm", marker="am")


def lab(x, y, text, anchor="start"):
    """An edge label, placed by hand. Lines are separated by a bar."""
    out = ""
    for i, part in enumerate(text.split("|")):
        out += txt(x, y + i * 18, part, "e", anchor)
    return out


def build():
    b = ""

    D41 = (116, R0)                    # given: the handset
    BUD = (330, R0)                    # given: the response-time budget

    D43 = (8, R1)
    D42 = (222, R1)
    D44 = (436, R1)

    D45 = (250, R2)

    D46 = (436, R3)

    for a, c in ((D41, D43), (D41, D42), (BUD, D42), (BUD, D44),
                 (D42, D45), (D44, D45), (D45, D46), (D44, D46)):
        b += edge(a, c)

    b += lab(128, 112, "the device|it runs on", "end")
    b += lab(321, 108, "frame-rate|floor", "middle")
    b += lab(500, 112, "no generation|in the live path")

    b += lab(300, 250, "topology bounds|the rules", "end")
    b += lab(410, 258, "a code,|not a score", "end")

    b += lab(400, 404, "constraints|are data", "end")
    b += lab(546, 404, "new exercise,|new cues")

    for p, t, s, c in [
        (BUD, "3.4.1  Response time", "a requirement", "boxd"),
        (D41, "4.1  Target device", "a constraint", "boxd"),
        (D43, "4.3  Client and stack", "Kotlin, on device, synced", "boxp"),
        (D42, "4.2  Pose engine", "MoveNet Lightning, GPU", "boxp"),
        (D44, "4.4  Feedback path", "a pre-authored cue bank", "boxp"),
        (D45, "4.5  Assessment", "declared constraints", "boxp"),
        (D46, "4.6  Extensibility", "one specification file", "boxp"),
    ]:
        b += box(p[0], p[1], BW, BH, t, s, cls=c, tcls="tb", scls="s")
    return svg(W, H, b)
