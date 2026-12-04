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

W, H = 640, 488

LX = 16            # left label column
CX = 200           # first sprint column
CW = 62            # one sprint column
TX = 578           # objective tags
ROW0 = 164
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
    b += txt(LX, 58, "Weeks are counted from the start of the semester, not from a date.", "s")
    b += txt(LX, 76, "The order is fixed by what blocks what.", "s")

    # Sprint ruler.
    b += txt(LX, 112, "Sprint", "sb")
    b += txt(LX, 130, "Weeks", "s")
    for i in range(6):
        cx = CX + i * CW + CW / 2
        b += txt(cx, 112, "%d" % (i + 1), "sb", "middle")
        b += txt(cx, 130, "%d-%d" % (2 * i + 1, 2 * i + 2), "s", "middle")
    b += line(CX, 144, CX + 6 * CW, 144, cls="lnh", marker=None)

    bottom = ROW0 + 5 * RH + BH + 8

    # Column separators, behind the bars and recessive.
    for i in range(7):
        x = CX + i * CW
        b += line(x, 144, x, bottom, cls="lnh", marker=None)

    for r, (name, col, obj) in enumerate(WORK):
        y = ROW0 + r * RH
        b += txt(LX, y + BH / 2 + 5, name, "t")
        x = CX + col * CW + 5
        b += box(x, y, CW - 10, BH, cls="boxw" if col in (2, 3) else "box", r=3)
        b += txt(TX, y + BH / 2 + 5, obj, "sb")

    b += txt(LX, 424, "The two shaded sprints add the coaching layer and the "
             "guard on it. Neither touches", "s")
    b += txt(LX, 444, "the live feedback path, which 4.4 keeps closed to a "
             "language model, so none of", "s")
    b += txt(LX, 464, "this phase's measured figures is put at risk by adding "
             "them.", "s")
    return svg(W, H, b)
