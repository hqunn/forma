# -*- coding: utf-8 -*-
"""Figure 2.1 - The two keypoint topologies.

The body is identical in both. What differs is the face, the hands and, the
only difference this project cares about, the foot: COCO stops at the ankle,
so a rule that needs a heel or a toe cannot be written against it at all.

The panels are only as wide as the skeleton and its labels need. Every figure
is set to the text width, which is 430pt, so canvas width is the only thing
that decides how large the labels print: at the 760 this used to be they came
out at 7.1pt, and at 588 they clear 10pt.
"""
from kit import *

NAME = "fig-2-1-keypoint-topologies"

W, H = 588, 450
HEAD_R = 17

# One skeleton, drawn twice. Coordinates are relative to the head centre.
BONES = [
    ((-27, 38), (27, 38)),
    ((-27, 38), (-39, 73)), ((-39, 73), (-45, 107)),
    ((27, 38), (39, 73)), ((39, 73), (45, 107)),
    ((-27, 38), (-18, 102)), ((27, 38), (18, 102)),
    ((-18, 102), (18, 102)),
    ((-18, 102), (-20, 150)), ((-20, 150), (-20, 196)),
    ((18, 102), (20, 150)), ((20, 150), (20, 196)),
]
BODY = [(-27, 38), (27, 38), (-39, 73), (39, 73), (-45, 107), (45, 107),
        (-18, 102), (18, 102), (-20, 150), (20, 150), (-20, 196), (20, 196)]
FACE_COCO = [(0, 3), (-6, -3), (6, -3), (-14, -1), (14, -1)]
FACE_EXTRA = [(-3, -3), (-10, -3), (3, -3), (10, -3), (-4, 8), (4, 8)]
HAND_EXTRA = [(-51, 114), (-48, 122), (-42, 117),
              (51, 114), (48, 122), (42, 117)]
FOOT_EXTRA = [(-25, 204), (-9, 208), (25, 204), (9, 208)]
FOOT_BONES = [((-20, 196), (-25, 204)), ((-25, 204), (-9, 208)),
              ((20, 196), (25, 204)), ((25, 204), (9, 208))]


def skeleton(ox, oy, extra):
    """extra: also draw the points the COCO layout does not have."""
    b = ""
    for (x1, y1), (x2, y2) in BONES + (FOOT_BONES if extra else []):
        b += line(ox + x1, oy + y1, ox + x2, oy + y2, cls="lnh", marker=None)
    b += (f'  <circle cx="{ox}" cy="{oy}" r="{HEAD_R}" fill="none" '
          f'stroke="{HAIR}" stroke-width="1.2"/>\n')
    for x, y in BODY + FACE_COCO:
        b += dot(ox + x, oy + y, 4, INK)
    if extra:
        for x, y in FACE_EXTRA + HAND_EXTRA + FOOT_EXTRA:
            b += dot(ox + x, oy + y, 4, ALERT)
    return b


def build():
    b = ""

    b += '  <rect x="24" y="48" width="260" height="382" rx="8" class="reg"/>\n'
    b += txt(44, 80, "COCO, 17 keypoints", "h")
    b += txt(44, 102, "MoveNet, RTMPose", "s")
    b += skeleton(154, 150, extra=False)
    b += txt(44, 388, "Stops at the ankle.", "s")
    b += txt(44, 410, "No heel, no toe.", "s")

    b += '  <rect x="304" y="48" width="260" height="382" rx="8" class="reg"/>\n'
    b += txt(324, 80, "BlazePose, 33 keypoints", "h")
    b += txt(324, 102, "MediaPipe Pose Landmarker", "s")
    b += skeleton(434, 150, extra=True)
    b += txt(324, 388, "Sixteen more, in orange:", "s", fill=ALERT)
    b += txt(324, 410, "6 face, 6 hand, 2 heel, 2 toe.", "s", fill=ALERT)

    return svg(W, H, b)
