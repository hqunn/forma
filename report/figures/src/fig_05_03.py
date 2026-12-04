# -*- coding: utf-8 -*-
"""Figure 5.3 - The module graph, and the edge the build refuses.

The subject is a dependency that does not exist. Every other privacy
requirement in 3.4.4 is satisfied by code being absent, which a reviewer can
only confirm by reading everything and finding nothing. NFR-S6 is satisfied by
a module being unable to see another, which the compiler checks on every
build, so it is drawn as the one struck edge in the graph.

Solid boxes are the two modules this phase builds. The two dashed ones are
declared by the design for the recording feature and belong to the second
phase; they are drawn because the rule is about the shape of the graph and
cannot be stated without them.

The graph is two columns rather than a row of three, which is what let the
canvas narrow to a width that prints legibly. Phase 1 is the left column and
phase 2 the right, so the one long routed edge is the only one that has to
leave its column, and it runs down the outside clear of every box.
"""
from kit import *

NAME = "fig-5-3-modules"

W, H = 640, 694

BW, BH = 272, 112
LX, RX = 16, 320
APP = (LX, 40)
ASM = (LX, 196)
MED = (RX, 196)
SYN = (RX, 360)

MID = RX + BW / 2          # 456, the column the refused edge runs down
OUT = 616                  # the outside lane for the one long edge


def build():
    b = ""

    def module(x, y, name, sub, rows, cls="box"):
        out = f'  <rect x="{x}" y="{y}" width="{BW}" height="{BH}" rx="4" class="{cls}"/>\n'
        out += txt(x + 18, y + 28, name, "mb")
        out += txt(x + 18, y + 48, sub, "s")
        out += (f'  <line x1="{x}" y1="{y+60}" x2="{x+BW}" y2="{y+60}" '
                f'class="lnh"/>\n')
        for i, r in enumerate(rows):
            out += txt(x + 18, y + 80 + i * 18, r, "s")
        return out

    b += txt(LX, 26, "PHASE 1", "sb")
    b += txt(RX + BW, 26, "PHASE 2, declared by the design", "sb", "end")

    b += module(*APP, ":app", "Android application",
                ["Camera, model, adapter,", "interface, audio, storage"])
    b += module(*ASM, ":assessment", "Plain Kotlin. No Android.",
                ["Specification model, segmenter,", "measurements, evaluator"])
    b += module(*MED, ":media", "Holds recordings",
                ["Recorder, video files,", "landmark tracks"], cls="boxd")
    b += module(*SYN, ":sync", "Sends to the server",
                ["Session record serialisation,", "the upload queue"], cls="boxd")

    # The dependencies that exist.
    b += line(LX + BW / 2, APP[1] + BH, LX + BW / 2, ASM[1], cls="ln")
    b += txt(LX + BW / 2 + 12, 180, "depends on", "s")

    b += path(f"M{LX+BW} 96 L{MID} 96 L{MID} {MED[1]}", cls="lnd")
    b += path(f"M{LX+BW} 124 L{OUT} 124 L{OUT} 416 L{RX+BW} 416", cls="lnd")

    # The edge that is refused.
    b += line(MID, SYN[1], MID, MED[1] + BH, cls="lnh", marker="am")

    cy = (MED[1] + BH + SYN[1]) / 2
    b += (f'  <circle cx="{MID}" cy="{cy}" r="22" fill="{WHITE}" stroke="{ALERT}" '
          f'stroke-width="2.4"/>\n')
    b += (f'  <line x1="{MID-14}" y1="{cy-14}" x2="{MID+14}" y2="{cy+14}" '
          f'stroke="{ALERT}" stroke-width="2.4"/>\n')
    b += txt(MID + 30, cy + 5, "NFR-S6", "tb", "start", fill=ALERT)

    b += txt(MID - 30, cy - 5, ":sync cannot depend on :media.", "tb", "end")
    b += txt(MID - 30, cy + 15, "A build that adds this edge does not compile.",
             "s", "end")

    # What the shape buys, said once.
    b += txt(LX, 520, "What the shape of this graph guarantees", "h")
    for i, (a, c) in enumerate([
        ("The sender cannot name a recording.",
         "The only type :sync can serialise is the session record."),
        ("The judge cannot reach the platform.",
         ":assessment has no Android dependency, so a recorded sequence "
         "replays identically."),
        ("Neither of those is a policy.",
         "Both are properties of the module declarations, checked on every build."),
    ]):
        yy = 554 + i * 46
        b += txt(LX, yy, a, "tb")
        b += txt(LX, yy + 20, c, "s")

    return svg(W, H, b)
