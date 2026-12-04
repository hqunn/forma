# -*- coding: utf-8 -*-
"""Figure 3.1 - Use-case diagram, Module 1: Training session.

Subject of the diagram is the mobile application. Module 1 has one actor and
no secondary actor, which is the offline property drawn and not asserted.
"""
import math
from kit import *

NAME = "fig-3-1-use-case-module-1"

W, H = 640, 568
RX, RY = 96, 38

MX, MY, MW, MH = 100, 62, 528, 468
AX, AY = 48, 300
LCX, RCX = 244, 492            # the two columns of use cases


def rel(a, b, label, off):
    """A dashed UML dependency from oval a to oval b, arrowhead at b."""
    p1 = ell_edge(b[0], b[1], a[0], a[1], RX, RY)
    p2 = ell_edge(a[0], a[1], b[0], b[1], RX, RY)
    out = line(p1[0], p1[1], p2[0], p2[1], cls="lnd", marker="ao")
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    mx, my = (p1[0] + p2[0]) / 2 + nx * off, (p1[1] + p2[1]) / 2 + ny * off + 4
    return out + txt(round(mx, 1), round(my, 1), label, "e", "middle")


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
    b += txt(MX + MW / 2, MY + 28, "Module 1: Training session", "h", "middle")

    UC01 = (LCX, 160)
    UC03 = (LCX, 304)
    UC05 = (LCX, 448)
    UC02 = (RCX, 184)
    UC04 = (RCX, 424)

    b += actor(AX, AY - 30, "Trainee")

    for c in (UC01, UC03, UC05):
        b += assoc(AX, AY, c[0], c[1], RX, RY)

    b += rel(UC03, UC02, "«include»", -22)
    b += rel(UC04, UC03, "«extend»", 22)

    b += oval(UC01, "UC-01", "Select an exercise")
    b += oval(UC03, "UC-03", "Perform a", "training set")
    b += oval(UC05, "UC-05", "End the set and", "view its summary")
    b += oval(UC02, "UC-02", "Set up for a set")
    b += oval(UC04, "UC-04", "Deliver a", "corrective cue")
    return svg(W, H, b)
