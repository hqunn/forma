# -*- coding: utf-8 -*-
"""Figure 7.3 - One frame to one cue, or to silence.

The two branches at the bottom are the point of the diagram. Silence is not
the absence of a result; it is a decision taken with the fault already raised
and already recorded.

TriggerPolicy is drawn as a call the session makes on itself rather than as a
sixth lifeline. Six heads need a canvas wide enough to set every message in
type too small to read, and the policy is called by the session and answers
only the session, so nothing about the branch is lost by folding it in.
"""
from kit import *

NAME = "fig-7-3-frame-to-cue"

W, H = 640, 730
TOP, BOT = 48, 664
HH = 58

CAM, VM, ENG, SESS, CUE = 58, 186, 314, 442, 572
HW = {CAM: 104, VM: 112, ENG: 112, SESS: 112, CUE: 104}


def head(x, lines, sub=None):
    w = HW[x]
    out = f'  <rect x="{x-w/2}" y="{TOP}" width="{w}" height="{HH}" rx="4" class="boxp"/>\n'
    for i, t in enumerate(lines):
        out += txt(x, TOP + 22 + i * 18, t, "tb", "middle")
    if sub:
        out += txt(x, TOP + 22 + len(lines) * 18, sub, "s", "middle")
    out += line(x, TOP + HH, x, BOT, cls="life", marker=None)
    return out


def msg(y, a, bx, label, dash=False):
    cls = "lnd" if dash else "ln"
    out = line(a, y, bx, y, cls=cls)
    out += txt((a + bx) / 2, y - 8, label, "s", "middle")
    return out


def selfmsg(y, x, lines, h=26):
    out = path("M %d %d H %d V %d H %d" % (x, y, x + 56, y + h, x + 2))
    for i, t in enumerate(lines):
        out += txt(x + 68, y + 4 + i * 18, t, "s")
    return out


def build():
    b = ""

    b += head(CAM, ["CameraX"], "analysis")
    b += head(VM, ["Session", "ViewModel"])
    b += head(ENG, ["PoseEngine"], "worker thread")
    b += head(SESS, ["Assessment", "Session"])
    b += head(CUE, ["CuePlayer"], "mixer thread")

    b += msg(136, CAM, VM, "analyse(image, t)")
    b += msg(176, VM, ENG, "submit(bitmap, t, rotation)")
    b += msg(208, ENG, VM, "accepted, or dropped if busy", dash=True)
    b += msg(262, ENG, VM, "onResult(landmarks, t)")
    b += selfmsg(282, VM, ["FrameAdapter.fromReadings(...)"])
    b += msg(344, VM, SESS, "onFrame(frame)")
    b += selfmsg(362, SESS, ["segment, measure,", "evaluate"])
    b += selfmsg(420, SESS, ["TriggerPolicy.", "select(raised,", "now, confidence)"])

    # The branch.
    AX, AY, AW, AH = 120, 498, 500, 166
    b += f'  <rect x="{AX}" y="{AY}" width="{AW}" height="{AH}" class="boxd"/>\n'
    b += f'  <rect x="{AX}" y="{AY}" width="46" height="22" class="boxd"/>\n'
    b += txt(AX + 23, AY + 16, "alt", "sb", "middle")

    b += txt(AX + 58, AY + 16, "a cue survives every limit", "s")
    b += msg(AY + 50, SESS, VM, "SessionUpdate, carrying the cue", dash=True)
    b += msg(AY + 84, VM, CUE, "play(asset)")

    b += line(AX, AY + 100, AX + AW, AY + 100, cls="lnd", marker=None)
    b += txt(AX + 12, AY + 120, "no cue: floor, budget, gap, debounce or repeat",
             "s")
    b += msg(AY + 152, SESS, VM, "SessionUpdate, no cue", dash=True)

    b += txt(16, 696, "The fault is raised and written to the session record "
             "in both branches.", "e")
    b += txt(16, 716, "Only the last message differs.", "e")
    return svg(W, H, b)
