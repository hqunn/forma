# -*- coding: utf-8 -*-
"""Figure 2.2 - The two constructions every rule is written from.

An angle at a joint, from three keypoints, and the inclination of a segment
between two. Both survive the camera: neither changes when the trainee stands
nearer or further away, which is why the rules are written in angles and not
in distances.

The two panels are stacked rather than set side by side. Side by side needs
760px of canvas, and a figure is printed at 430pt, so every label in it came
out at 7.1pt against 12pt body text. Stacked, the canvas is 600 and the same
labels print at 10pt.
"""
from kit import *

NAME = "fig-2-2-two-measurements"

W, H = 600, 664


def build():
    b = ""

    # ---- above: an angle at a joint -----------------------------------
    b += '  <rect x="24" y="40" width="552" height="290" rx="8" class="reg"/>\n'
    b += txt(48, 76, "An angle at a joint", "h")
    b += txt(48, 100, "three keypoints", "s")

    hip, knee, ankle = (170, 140), (225, 210), (175, 275)
    b += line(*hip, *knee, cls="ln", marker=None)
    b += line(*knee, *ankle, cls="ln", marker=None)
    b += path("M 199 177 A 42 42 0 0 0 199 243", cls="lna", marker=None)

    b += dot(*hip, 6, INK)
    b += txt(hip[0] - 14, hip[1] + 5, "hip", "s", "end")
    b += dot(*knee, 6, INK)
    b += txt(knee[0] + 15, knee[1] + 5, "knee", "s")
    b += dot(*ankle, 6, INK)
    b += txt(ankle[0] - 14, ankle[1] + 5, "ankle", "s", "end")

    b += line(292, 206, 312, 206, cls="lnh", marker=None)
    b += txt(320, 206, "knee angle", "tb", fill=ALERT)
    b += txt(320, 228, "the signal a squat is counted on", "s")

    # ---- below: a segment against the vertical -------------------------
    b += '  <rect x="24" y="350" width="552" height="290" rx="8" class="reg"/>\n'
    b += txt(48, 386, "A segment against the vertical", "h")
    b += txt(48, 410, "two keypoints", "s")

    sh, hp = (190, 450), (240, 565)
    b += line(*sh, *hp, cls="ln", marker=None)
    b += line(hp[0], hp[1], hp[0], 444, cls="lnd", marker=None)
    b += path("M 221 521 A 48 48 0 0 1 240 517", cls="lna", marker=None)

    b += dot(*sh, 6, INK)
    b += txt(sh[0] - 14, sh[1] + 5, "shoulder", "s", "end")
    b += dot(*hp, 6, INK)
    b += txt(hp[0] - 14, hp[1] + 5, "hip", "s", "end")
    b += txt(hp[0], 436, "vertical", "s", "middle")

    b += line(262, 519, 318, 519, cls="lnh", marker=None)
    b += txt(328, 515, "inclination", "tb", fill=ALERT)
    b += txt(328, 537, "how far the trunk is off vertical", "s")

    return svg(W, H, b)
