# -*- coding: utf-8 -*-
"""Figure 3.3 - Use-case diagram, Module 3: Coaching and personalisation.

Every use case in this module reaches the server, because every one of them
needs the model, the corpus and the history, and none of those is on the
phone. That is the shape of the module stated in notation: Module 3 is the
part of the product that cannot work offline, which is exactly why none of
Module 1 depends on it.

The guard is drawn as a use case included by the two that generate text, so
that the diagram shows it cannot be bypassed.

It sits directly under UC-13 rather than at the foot of the column. In the
old arrangement both include edges had to be routed down the left margin
around a use case that sat between them, which read as two long dashed lines
with no meaning of their own. One of them is now a short vertical and only
the other needs a detour.
"""
from kit import *

NAME = "fig-3-3-use-case-module-3"

W, H = 640, 600
RX, RY = 92, 38

CX = 305                       # the column the use cases share
MX, MY, MW, MH = 108, 60, 394, 490
AX, AY = 56, 250               # the trainee
SX, SY, SW, SH = 516, 210, 116, 72


def oval(c, uid, a, b=None):
    out = ell(c[0], c[1], RX, RY, "boxp")
    if b:
        out += txt(c[0], c[1] - 16, uid, "sb", "middle")
        out += txt(c[0], c[1] + 2, a, "tb", "middle")
        out += txt(c[0], c[1] + 20, b, "tb", "middle")
    else:
        out += txt(c[0], c[1] - 8, uid, "sb", "middle")
        out += txt(c[0], c[1] + 12, a, "tb", "middle")
    return out


def build():
    b = ""

    b += (f'  <rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" rx="8" '
          f'class="reg"/>\n')
    b += txt(CX, MY + 28, "Module 3: Coaching and personalisation", "h", "middle")

    UC12 = (CX, 140)
    UC13 = (CX, 250)
    GUARD = (CX, 360)
    UC14 = (CX, 470)

    b += actor(AX, AY - 30, "Trainee")

    b += f'  <rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="3" class="boxp"/>\n'
    b += txt(SX + SW / 2, SY + 28, "«actor»", "s", "middle")
    b += txt(SX + SW / 2, SY + 52, "FORMA server", "tb", "middle")

    for c in (UC12, UC13, UC14):
        b += assoc(AX, AY, c[0], c[1], RX, RY)
        b += assoc(SX, SY + SH / 2, c[0], c[1], RX, RY)

    # UC-13 sits directly above the guard, so its include is a plain vertical.
    b += path("M %d %d L %d %d" % (CX, UC13[1] + RY, CX, GUARD[1] - 30),
              cls="lnd", marker="ao")
    b += txt(CX + 10, UC13[1] + RY + 26, "«include»", "s")
    # UC-12 has UC-13 in the way, so this one goes round the outside.
    b += path("M %d %d L %d %d L %d %d L %d %d"
              % (UC12[0] - RX, UC12[1], 162, UC12[1], 162, GUARD[1],
                 GUARD[0] - RX, GUARD[1]),
              cls="lnd", marker="ao")
    b += txt(170, 330, "«include»", "s")

    b += oval(UC12, "UC-12", "Hear a fault explained")
    b += oval(UC13, "UC-13", "Ask a question", "between sets")
    b += oval(UC14, "UC-14", "Receive a training", "programme")
    b += ell(GUARD[0], GUARD[1], RX, 30, "boxw")
    b += txt(GUARD[0], GUARD[1] + 5, "Guard the answer", "tb", "middle")
    return svg(W, H, b)
