# -*- coding: utf-8 -*-
"""Figure 12.1 - The second phase, sprint by sprint.

Six workstreams in the order their dependencies force. The server comes
first because everything after it needs a profile and a history to read; the
study comes last because it measures the product the five before it produced.

The objective column is the link back to 1.3.2, so the plan is readable as a
plan and as a claim about which objectives it closes.
"""
from kit import *

NAME = "fig-12-1-second-phase-plan"

W, H = 640, 478

LX = 16            # left label column
CX = 200           # first sprint column
CW = 62            # one sprint column
TX = 578           # objective tags
ROW0 = 154
RH = 40
BH = 24

WORK = [
    ("Server and accounts",   0, "O11"),
    ("Store and sync",        1, "O11"),
    ("Corpus and coaching",   2, "O7"),
    ("Safety guard",          3, "O8"),
    ("Programmes, exercises", 4, "O9, O10"),
    ("User study",            5, "O12"),
]


def build():
    b = ""
    b += txt(LX, 34, "The second phase, in the order its dependencies force", "h")
    b += txt(LX, 58, "Each sprint is a window of the next project, not a date.", "s")
    b += txt(LX, 76, "The order is fixed by what blocks what.", "s")

    # Sprint ruler.
    b += txt(LX, 120, "Sprint", "sb")
    for i in range(6):
        cx = CX + i * CW + CW / 2
        b += txt(cx, 120, "%d" % (i + 1), "sb", "middle")
    b += line(CX, 134, CX + 6 * CW, 134, cls="lnh", marker=None)

    bottom = ROW0 + 5 * RH + BH + 8

    # Column separators, behind the bars and recessive.
    for i in range(7):
        x = CX + i * CW
        b += line(x, 134, x, bottom, cls="lnh", marker=None)

    for r, (name, col, obj) in enumerate(WORK):
        y = ROW0 + r * RH
        b += txt(LX, y + BH / 2 + 5, name, "t")
        x = CX + col * CW + 5
        b += box(x, y, CW - 10, BH, cls="boxw" if col in (2, 3) else "box", r=3)
        b += txt(TX, y + BH / 2 + 5, obj, "sb")

    b += txt(LX, 414, "The two shaded sprints add the coaching layer and the "
             "guard on it. Neither touches", "s")
    b += txt(LX, 434, "the live feedback path, which 4.4 keeps closed to a "
             "language model, so none of", "s")
    b += txt(LX, 454, "this phase's measured figures is put at risk by adding "
             "them.", "s")
    return svg(W, H, b)
