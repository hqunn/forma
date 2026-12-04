# -*- coding: utf-8 -*-
"""Figure 8.1 - Screen flow across all seventeen screens.

Four columns and six rows, because seventeen screens in two long rows need a
canvas wide enough to set every screen name too small to read.

The training path runs along the top row and turns down the fourth column.
The history path and the account path hang off Home and off Settings, which
is the arrangement 8.5 argues for: identity sits beside the flow and nothing
on the training path passes through it.

The two accented edges are the shortcuts. The rest of the drawing is the
ordinary route.
"""
from kit import *

NAME = "fig-8-1-screen-flow"

W, H = 640, 646

BW, BH = 130, 66
C1, C2, C3, C4 = 28, 172, 316, 460
R1, R2, R3, R4, R5, R6 = 56, 148, 240, 332, 424, 516
LLANE, RLANE, MLANE = 14, 614, 453


def screen(x, y, sid, name, dark=False):
    out = box(x, y, BW, BH, cls="boxk" if dark else "boxp")
    c = WHITE if dark else INK
    out += txt(x + BW / 2, y + 22, sid, "sb", "middle",
               fill="#9FD3DE" if dark else None)
    parts = name.split("|")
    if len(parts) == 1:
        out += txt(x + BW / 2, y + 46, parts[0], "tb", "middle",
                   fill=c if dark else None)
    else:
        for i, p in enumerate(parts):
            out += txt(x + BW / 2, y + 44 + i * 18, p, "tb", "middle",
                       fill=c if dark else None)
    return out


def build():
    b = ""

    # ------------------------------------------------- the training path ---
    b += screen(C1, R1, "S10", "Camera|permission")
    b += screen(C2, R1, "S1", "Home")
    b += screen(C3, R1, "S2", "Exercise|selection")
    b += screen(C4, R1, "S3", "Set-up", dark=True)
    b += screen(C4, R2, "S4", "Live session", dark=True)
    b += screen(C4, R3, "S5", "Set summary", dark=True)
    b += screen(C3, R2, "S11", "Specification|error")

    b += line(C1 + BW, R1 + 33, C2, R1 + 33)
    b += line(C2 + BW, R1 + 33, C3, R1 + 33)
    b += line(C3 + BW, R1 + 33, C4, R1 + 33)
    b += line(C4 + BW / 2, R1 + BH, C4 + BW / 2, R2)
    b += line(C4 + BW / 2, R2 + BH, C4 + BW / 2, R3)
    b += line(C3 + BW / 2, R1 + BH, C3 + BW / 2, R2)

    # Back to set-up after a set: the common case, and the shortest route.
    b += path(f"M {C4} {R3+33} H {MLANE} V {R1+46} H {C4}", cls="lna", marker="aa")
    b += txt(C3 + BW, 274, "Repeat set", "sb", "end")

    # Finish: out of the set and back to Home.
    b += path(f"M {C4+BW} {R3+33} H {RLANE} V 40 H {C2+BW/2} V {R1}",
              cls="lnm", marker="am")
    b += txt(RLANE - 14, 34, "Finish", "s", "end")

    # ------------------------------------------------- history and detail ---
    b += screen(C1, R4, "S6", "Session|history")
    b += screen(C2, R4, "S7", "Session detail")
    b += screen(C3, R4, "S8", "Fault detail")
    b += line(C1 + BW, R4 + 33, C2, R4 + 33)
    b += line(C2 + BW, R4 + 33, C3, R4 + 33)

    b += path(f"M 190 {R1+BH} V 312 H {C1+BW/2} V {R4}", cls="lnm", marker="am")
    b += txt(182, 270, "History", "s", "end")

    # Home opens the last set directly. The list is for everything else.
    b += line(237, R1 + BH, 237, R4, cls="lna", marker="aa")
    b += txt(249, 270, "Last session", "sb")

    # ------------------------------------------------------ the account ---
    b += screen(C1, R5, "S9", "Settings")
    b += screen(C2, R5, "S12", "Welcome")
    b += screen(C3, R5, "S13", "Sign in")
    b += screen(C4, R5, "S14", "Create|account")
    b += screen(C1, R6, "S17", "Account")
    b += screen(C3, R6, "S15", "Forgot|password")
    b += screen(C4, R6, "S16", "Set a new|password")

    b += path(f"M 210 {R1+BH} V 136 H {LLANE} V {R5+33} H {C1}",
              cls="lnm", marker="am")
    b += txt(22, 270, "Settings", "s")

    b += line(C1 + BW, R5 + 33, C2, R5 + 33)
    b += line(C2 + BW, R5 + 33, C3, R5 + 33)
    b += path(f"M {C2+BW} {R5+16} V 408 H {C4+BW/2} V {R5}", cls="ln")
    b += line(C3 + BW / 2, R5 + BH, C3 + BW / 2, R6)
    b += line(C3 + BW, R6 + 33, C4, R6 + 33)
    b += line(C1 + BW / 2, R5 + BH, C1 + BW / 2, R6)
    b += txt(C1 + BW / 2 + 10, R5 + BH + 20, "signed in", "s")

    # -------------------------------------------------------- the notes ---
    b += txt(14, 606, "S3 to S5 are the training path: a dark surface, read in "
             "the upper half of the display from", "e")
    b += txt(14, 626, "across a room. The guide opens over S3 and closes back "
             "onto it. Every other screen is light.", "e")
    return svg(W, H, b)
