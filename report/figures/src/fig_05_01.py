# -*- coding: utf-8 -*-
"""Figure 5.1 - The two deployable parts, and the layers inside the handset.

Laid out so the live path is one unbroken column from camera to speaker, with
the record and the synchronisation boundary set aside from it. The only line
that leaves the handset leaves from the bottom of the second column, which is
the point the figure exists to make.

The server used to sit beside the handset. It sits below it now, because side
by side the two nodes forced a canvas wide enough to shrink every label past
reading at print size.
"""
from kit import *

NAME = "fig-5-1-architecture"

W, H = 640, 696

DX, DY, DW, DH = 16, 36, 608, 440       # the handset
SX, SY, SW, SH = 294, 520, 330, 160     # the server

AX, AW, BOXH = 40, 272, 50              # column A: the live path
AMID = AX + AW / 2
A_Y = [106, 172, 238, 304, 370]

BX, BW2 = 372, 228                      # column B: the record
BMID = BX + BW2 / 2


def build():
    b = ""

    b += node(DX, DY, DW, DH, "device", "Android handset")
    b += node(SX, SY, SW, SH, "service", "FORMA server")

    b += txt(AX, 96, "LIVE PATH", "sb")
    b += txt(BX, 96, "RECORD", "sb")

    live = [
        ("Capture", "frames, each timestamped"),
        ("Pose estimation", "one model, fixed configuration"),
        ("Adaptation", "engine output to frame type"),
        ("Assessment", "segment, measure, judge"),
        ("Feedback output", "fault code to spoken cue"),
    ]
    for (title, sub), y in zip(live, A_Y):
        b += box(AX, y, AW, BOXH, title, sub, cls="box")
    for y in A_Y[:-1]:
        b += line(AMID, y + BOXH, AMID, y + BOXH + 16)

    b += txt(AX, 442, "No network call, file read or model load", "e")
    b += txt(AX, 460, "on this path.", "e")

    # The record, and the one thing that crosses.
    b += box(BX, 304, BW2, BOXH, "Local record", "sessions, reps, faults", cls="boxp")
    b += box(BX, 370, BW2, BOXH, "Synchronisation", "between sets only", cls="boxp")
    b += line(AX + AW, 329, BX, 329)
    b += line(BMID, 354, BMID, 370)

    # The boundary crossing. Dashed, because it is occasional and may not happen.
    b += line(BMID, 420, BMID, SY, cls="lnd")
    b += txt(BMID - 16, 492, "records only", "s", "end")
    b += txt(BMID - 16, 512, "no frames or landmarks", "s", "end")

    for i, t in enumerate(["Account: sign in or create one",
                           "Session store: durable history",
                           "Reconciliation: deletions included"]):
        b += box(SX + 16, SY + 56 + i * 32, SW - 32, 26, t, None,
                 cls="boxq", tcls="t")
    return svg(W, H, b)
