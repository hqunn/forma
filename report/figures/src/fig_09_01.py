# -*- coding: utf-8 -*-
"""Figure 9.1 - The frame rate across the ten-minute run.

The point of the plot is the distance between the line and the floor, so the
floor is drawn and the y axis starts below it. An axis cropped to the data
would make a run with three frames per second in hand look like a run that
nearly failed.

Data: app/benchmark/results/endurance-movenet-lightning-gpu-20261105-200718,
buckets.csv, twenty complete thirty-second windows. The twenty-first window
holds four frames and is not a window; it is excluded here and in 9.4.1.
"""
from kit import *

NAME = "fig-9-1-frame-rate"

W, H = 640, 470

# buckets.csv, elapsed_s -> fps. The 600 s row is the partial window.
FPS = [
    (0, 29.83), (30, 29.77), (60, 29.70), (90, 29.63),
    (120, 26.33), (150, 25.97), (180, 26.47), (210, 25.23),
    (240, 26.47), (270, 26.23), (300, 25.80), (330, 26.07),
    (360, 25.00), (390, 25.20), (420, 26.47), (450, 25.20),
    (480, 25.57), (510, 26.27), (540, 25.63), (570, 25.07),
]

FLOOR = 22.0          # NFR-P2
PX, PY, PW, PH = 72, 92, 540, 300


def build():
    b = ""
    sx = Scale(0, 570, PX, PX + PW)
    sy = Scale(20, 31, PY + PH, PY)

    b += txt(PX - 56, 42, "Frames per second", "tb")

    b += grid_y(PX, PW, sy, [20, 22, 24, 26, 28, 30], "%d")
    b += plot_area(PX, PY, PW, PH)

    # The shaded strip is everything the requirement forbids.
    y0 = sy(FLOOR)
    b += (f'  <rect x="{PX}" y="{y0:.1f}" width="{PW}" height="{PY+PH-y0:.1f}" '
          f'fill="{WARM}" opacity="0.75"/>\n')
    b += rule(PX, PW, sy, FLOOR, "NFR-P2 floor, 22 fps", dx=-4, dy=-9)
    b += txt(PX + 14, y0 + 26, "below the requirement", "s", fill=ALERT)

    pts = [(sx(t), sy(v)) for t, v in FPS]
    b += polyline(pts, cls="ln", width=2.0, color=ACCENT)
    for (t, v), (px, py) in zip(FPS, pts):
        b += marker(px, py, "o", r=4.0, fill=WHITE, stroke=ACCENT)

    # Direct labels on the two windows the argument turns on, and nothing else.
    b += txt(sx(0) + 4, sy(29.83) - 14, "29.83", "sb", "start", fill=ACCENT)
    lx, ly = sx(360), sy(25.00)
    b += marker(lx, ly, "o", r=5.4, fill=ALERT, stroke=ALERT)
    b += txt(lx, ly + 30, "25.00, the lowest", "sb", "middle", fill=ALERT)
    b += txt(lx, ly + 48, "of twenty windows", "sb", "middle", fill=ALERT)

    b += ticks_x(PY + PH, sx, [0, 120, 240, 360, 480], "%d")
    b += txt(PX + PW / 2, PY + PH + 52, "Elapsed seconds", "s", "middle")

    # The two regimes, named where they happen.
    b += line(sx(0), PY - 14, sx(100), PY - 14, cls="lnm", marker=None)
    b += txt(sx(50), PY - 22, "at the camera ceiling", "s", "middle")
    b += line(sx(120), PY - 14, sx(570), PY - 14, cls="lnm", marker=None)
    b += txt(sx(345), PY - 22, "throttled, and stable for eight minutes", "s", "middle")
    return svg(W, H, b)
