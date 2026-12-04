# -*- coding: utf-8 -*-
"""Figure 3.2 - Use-case diagram, Module 2: History and profile.

The subject is again the mobile application, so the server appears as a
secondary actor. Only three of the six use cases reach it, which is what
offline-first means stated in notation and not in prose.

Two of those three have no edge to the trainee at all. Synchronisation and
the arrival of a new exercise are started by the application when it finds a
connection, and a use case nobody triggers by hand should not be drawn with a
line to a person.
"""
from kit import *

NAME = "fig-3-2-use-case-module-2"

W, H = 640, 720
RX, RY = 96, 38

MX, MY, MW, MH = 108, 60, 394, 624
AX, AY = 56, 376
CX = 305
SX, SY, SW, SH = 516, 340, 116, 72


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
    b += txt(CX, MY + 28, "Module 2: History and profile", "h", "middle")

    UC06 = (CX, 146)
    UC07 = (CX, 238)
    UC08 = (CX, 330)
    UC09 = (CX, 422)
    UC10 = (CX, 514)
    UC11 = (CX, 606)

    b += actor(AX, AY - 30, "Trainee")

    b += f'  <rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="3" class="boxp"/>\n'
    b += txt(SX + SW / 2, SY + 28, "«actor»", "s", "middle")
    b += txt(SX + SW / 2, SY + 52, "FORMA server", "tb", "middle")

    for c in (UC06, UC07, UC08, UC09):
        b += assoc(AX, AY, c[0], c[1], RX, RY)
    for c in (UC06, UC10, UC11):
        b += assoc(SX, SY + SH / 2, c[0], c[1], RX, RY)

    b += oval(UC06, "UC-06", "Sign in or", "create an account")
    b += oval(UC07, "UC-07", "Browse session", "history")
    b += oval(UC08, "UC-08", "View a session", "in detail")
    b += oval(UC09, "UC-09", "Delete a session")
    b += oval(UC10, "UC-10", "Synchronise with", "the profile")
    b += oval(UC11, "UC-11", "Receive a new", "exercise")
    return svg(W, H, b)
