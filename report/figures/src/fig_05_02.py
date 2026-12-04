# -*- coding: utf-8 -*-
"""Figure 5.2 - Deployment view.

What is installed where, and what the one connection between them carries.
Figure 5.1 draws the live path through the layers; this one draws the
artefacts, because the deployment claim is about what ships inside the bundle
and what never leaves it.

Everything the assessment needs is inside the application bundle, so the
handset node is self-contained and the edge to the server is optional. The
edge is dashed and labelled with its whole payload, which is the list FR-22
fixes.

The server sits below the handset rather than beside it, for the same reason
as in Figure 5.1: side by side the two nodes need a canvas wide enough to
print every label too small to read.
"""
from kit import *

NAME = "fig-5-2-deployment"

W, H = 640, 730

DX, DY, DW, DH = 16, 36, 608, 476        # the handset node
SX2, SY2, SW2, SH2 = 16, 538, 608, 176   # the server node


def build():
    b = ""

    # ------------------------------------------------------- the handset ---
    b += node(DX, DY, DW, DH, "device", "Android handset  ·  Galaxy Z Flip5")
    b += txt(DX + 16, DY + 64,
             "Snapdragon 8 Gen 2, 8 GB. The target device of 4.1.", "s")

    EX, EY, EW, EH = 40, 120, 560, 296
    b += f'  <rect x="{EX}" y="{EY}" width="{EW}" height="{EH}" rx="3" class="boxq"/>\n'
    b += txt(EX + 14, EY + 22, "«execution environment»", "s")
    b += txt(EX + 14, EY + 42, "Android runtime", "tb")

    # The bundle, and everything inside it.
    AX, AY, AW, AH = 60, 178, 520, 200
    b += f'  <rect x="{AX}" y="{AY}" width="{AW}" height="{AH}" rx="3" class="box"/>\n'
    b += txt(AX + 14, AY + 22, "«artifact»", "s")
    b += txt(AX + 14, AY + 42, "forma.apk", "tb")
    b += (f'  <line x1="{AX}" y1="{AY+56}" x2="{AX+AW}" y2="{AY+56}" '
          f'class="lnh"/>\n')

    inner = [
        ("movenet.tflite", "the pose model, 5.8 MB"),
        ("3 × exercise .json", "the specifications of Chapter 6"),
        ("6 × cue .wav", "one clip per fault, pre-rendered"),
        (":app  ·  :assessment", "the two modules of 5.4"),
    ]
    for i, (name, sub) in enumerate(inner):
        iy = AY + 76 + i * 32
        b += txt(AX + 22, iy, name, "mb")
        b += txt(AX + 210, iy, sub, "s")

    b += txt(AX + 14, AY + AH + 22,
             "Nothing on this list is fetched. A first run needs no network.",
             "e")

    # The record, which is written beside the bundle and not inside it.
    RX, RY, RW, RH = 40, 432, 560, 74
    b += f'  <rect x="{RX}" y="{RY}" width="{RW}" height="{RH}" rx="3" class="boxp"/>\n'
    b += txt(RX + 14, RY + 24, "«artifact»", "s")
    b += txt(RX + 14, RY + 46, "session records  ·  application-private storage",
             "tb")
    b += txt(RX + 14, RY + 66, "One JSON file per set. No frame, no landmark.", "s")

    # ------------------------------------------------------- the server ---
    b += node(SX2, SY2, SW2, SH2, "device", "FORMA server")
    b += txt(SX2 + 16, SY2 + 64,
             "A single service. Specified, not built in this phase.", "s")

    for i, (name, sub) in enumerate([
        ("FastAPI service", "accounts, profile, history"),
        ("SQLite", "the session store"),
    ]):
        sx_ = SX2 + 24 + i * 288
        b += f'  <rect x="{sx_}" y="{SY2+84}" width="272" height="76" rx="3" class="box"/>\n'
        b += txt(sx_ + 14, SY2 + 108, "«artifact»", "s")
        b += txt(sx_ + 14, SY2 + 130, name, "tb")
        b += txt(sx_ + 14, SY2 + 150, sub, "s")

    # ------------------------------------------- the one thing that crosses ---
    b += line(320, RY + RH, 320, SY2, cls="lnd")
    b += txt(306, 530, "HTTPS, between sets only", "sb", "end")
    return svg(W, H, b)
