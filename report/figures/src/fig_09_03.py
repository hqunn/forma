# -*- coding: utf-8 -*-
"""Figure 9.3 - Why the depth fault separates.

Twenty repetitions, one point each, at the value the rule actually measured.
Table 9.6 reports that the fault was raised on 10 of 10 shallow repetitions
and on none of the 10 clean ones; this is the measurement behind that row, and
it shows the thing a precision figure cannot: how much room there was.

The threshold is drawn where it sits, inside a band containing no observation
from either set. A rule placed anywhere in that band would produce the same
verdicts.

Data: data/sets/out/SQ-CLEAN and SQ-SHALLOW, summary.json, the per-repetition
value of SQ_DEPTH_INSUFFICIENT. Measure: hip y minus knee y in normalised
image coordinates, where y increases downward, so a more positive value is a
deeper squat.
"""
from kit import *

NAME = "fig-9-3-depth-separation"

W, H = 640, 480

CLEAN = [0.01754, 0.01624, 0.03047, 0.03802, 0.01600,
         0.01825, 0.01187, 0.02446, 0.02649, 0.03665]
SHALLOW = [-0.10100, -0.09502, -0.09371, -0.08297, -0.10334,
           -0.10087, -0.10117, -0.10390, -0.11220, -0.10273]
THRESH = -0.0209

PX, PY, PW, PH = 112, 88, 496, 290


def build():
    b = ""
    sx = Scale(1, 10, PX + 46, PX + PW - 46)
    sy = Scale(-0.13, 0.06, PY + PH, PY)

    b += txt(PX - 110, 46, "Measured hip height above the knee, per repetition", "tb")
    b += txt(PX - 110, 68, "Normalised image units. Higher is deeper.", "s")

    b += grid_y(PX, PW, sy, [-0.12, -0.08, -0.04, 0.00, 0.04], "%.2f")
    b += plot_area(PX, PY, PW, PH)

    # The band with nothing in it. This is the figure's claim.
    ytop, ybot = sy(min(CLEAN)), sy(max(SHALLOW))
    b += (f'  <rect x="{PX}" y="{ytop:.1f}" width="{PW}" '
          f'height="{ybot-ytop:.1f}" fill="{FILL}"/>\n')
    b += (f'  <line x1="{PX}" y1="{ytop:.1f}" x2="{PX+PW}" y2="{ytop:.1f}" '
          f'class="lnh"/>\n')
    b += (f'  <line x1="{PX}" y1="{ybot:.1f}" x2="{PX+PW}" y2="{ybot:.1f}" '
          f'class="lnh"/>\n')

    # The gap, measured and annotated on the axis it is measured along.
    gx = PX + PW - 20
    b += (f'  <line x1="{gx}" y1="{ytop:.1f}" x2="{gx}" y2="{ybot:.1f}" '
          f'class="lnm" marker-start="url(#am)" marker-end="url(#am)"/>\n')
    b += txt(gx - 12, (ytop + ybot) / 2 - 8, "0.095", "sb", "end")
    b += txt(gx - 12, (ytop + ybot) / 2 + 10, "with nothing in it", "s", "end")

    ty = sy(THRESH)
    b += (f'  <line x1="{PX}" y1="{ty:.1f}" x2="{PX+PW}" y2="{ty:.1f}" '
          f'class="lna" stroke-dasharray="6 4"/>\n')
    b += txt(PX + 14, ty - 9, "threshold, -0.0209", "sb", "start", fill=ALERT)

    for i, v in enumerate(CLEAN):
        b += marker(sx(i + 1), sy(v), "o", r=5.0, fill=WHITE, stroke=ACCENT)
    for i, v in enumerate(SHALLOW):
        b += marker(sx(i + 1), sy(v), "d", r=5.0, fill=WHITE, stroke=ALERT)

    b += txt(PX - 16, sy(0.0245) + 5, "clean", "tb", "end", fill=ACCENT)
    b += txt(PX - 16, sy(0.0245) + 23, "10 of 10 passed", "s", "end")
    b += txt(PX - 16, sy(-0.1016) - 6, "shallow", "tb", "end", fill=ALERT)
    b += txt(PX - 16, sy(-0.1016) + 12, "10 of 10 raised", "s", "end")

    b += ticks_x(PY + PH, sx, range(1, 11), "%d")
    b += txt(PX + PW / 2, PY + PH + 52, "Repetition", "s", "middle")

    b += legend(PX, 494, [("o", ACCENT, "SQ-CLEAN, clean repetitions"),
                          ("d", ALERT, "SQ-SHALLOW, deliberately shallow")],
                gap=330)
    return svg(W, H, b)
