# -*- coding: utf-8 -*-
"""Figure 9.2 - What the frame rate in 9.1 is made of.

Two panels, one scale each, sharing the time axis. Inference time and
temperature are different quantities and are not plotted against one another:
a single pair of axes would assert a correlation the run cannot support. Read
down the figure instead, at the same instant.

The finding is the shape. Inference steps once, early, and then holds for the
remaining eight minutes while the temperature goes on climbing. The device
throttles to a new operating point and stays at it.

Data: app/benchmark/results/endurance-movenet-lightning-gpu-20261105-200718,
frames-movenet-lightning-gpu.csv, 15,961 rows reduced to the median inference
time and the highest battery temperature in each thirty-second window.
"""
from kit import *

NAME = "fig-9-2-thermal"

W, H = 640, 600

# Per thirty-second window: median infer_ms, max battery_c, max thermal_status.
WIN = [
    (0, 15.0, 33.8, 0), (30, 17.0, 35.2, 0), (60, 17.0, 35.7, 1),
    (90, 17.0, 35.7, 1), (120, 27.0, 35.7, 1), (150, 27.0, 36.9, 1),
    (180, 27.0, 37.1, 1), (210, 27.0, 37.1, 1), (240, 27.0, 37.1, 1),
    (270, 27.0, 37.1, 2), (300, 27.0, 37.7, 2), (330, 27.0, 37.7, 2),
    (360, 27.0, 37.7, 2), (390, 27.0, 37.7, 2), (420, 27.0, 38.3, 2),
    (450, 27.0, 38.3, 2), (480, 27.0, 38.3, 2), (510, 27.0, 38.3, 2),
    (540, 27.0, 39.0, 2), (570, 27.0, 39.0, 2),
]

PX, PW = 76, 536
AY, AH = 76, 212          # panel A: inference
BY, BH = 384, 182         # panel B: temperature


def build():
    b = ""
    sx = Scale(0, 570, PX, PX + PW)

    # ---------------------------------------------------- panel A: inference
    say = Scale(0, 36, AY + AH, AY)
    b += txt(PX - 68, 46, "Median inference time, milliseconds per frame", "tb")
    b += grid_y(PX, PW, say, [0, 12, 24, 36], "%d")
    b += plot_area(PX, AY, PW, AH)

    pts = [(sx(t), say(v)) for t, v, _, _ in WIN]
    b += polyline(pts, width=2.0, color=ACCENT)
    for px, py in pts:
        b += marker(px, py, "o", r=4.0, fill=WHITE, stroke=ACCENT)

    b += txt(sx(0) + 6, say(15.0) + 28, "16 ms in the first minute", "sb", "start",
             fill=ACCENT)
    b += txt(sx(570) - 6, say(27.0) - 16, "27 ms, and flat from here", "sb", "end",
             fill=ACCENT)

    # ------------------------------------------------- panel B: temperature
    sby = Scale(33, 40, BY + BH, BY)
    b += txt(PX - 68, 354, "Battery temperature, degrees Celsius", "tb")
    b += grid_y(PX, PW, sby, [33, 35, 37, 39], "%d")
    b += plot_area(PX, BY, PW, BH)

    ptsb = [(sx(t), sby(c)) for t, _, c, _ in WIN]
    b += polyline(ptsb, width=2.0, color=ALERT)
    for px, py in ptsb:
        b += marker(px, py, "d", r=4.0, fill=WHITE, stroke=ALERT)

    b += txt(sx(0) + 16, sby(33.8) + 5, "33.8", "sb", "start", fill=ALERT)
    b += txt(sx(570) - 6, sby(39.0) - 14, "39.0, still rising", "sb", "end", fill=ALERT)

    b += ticks_x(BY + BH, sx, [0, 120, 240, 360, 480], "%d")
    b += txt(PX + PW / 2, BY + BH + 52, "Elapsed seconds", "s", "middle")

    # The one instant that explains the figure, marked in both panels.
    tx = sx(120)
    for y1, y2 in ((AY - 6, AY + AH), (BY, BY + BH)):
        b += (f'  <line x1="{tx:.1f}" y1="{y1}" x2="{tx:.1f}" y2="{y2}" '
              f'class="lnd" stroke-dasharray="4 5"/>\n')
    b += txt(tx + 10, AY - 14, "the step, at two minutes", "sb")
    return svg(W, H, b)
