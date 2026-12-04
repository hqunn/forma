# -*- coding: utf-8 -*-
"""Figure 6.2 - Why the plank confirms over thirty frames.

A threshold alone is not a fault. The sag measurement in a clean hold sits
close enough to its own edge to cross it, and a rule that cued on the crossing
would correct a trainee who is holding the position correctly.

The upper panel is the worst case in the clean recording: 22 consecutive
frames above the threshold, the longest unbroken run in the whole hold. The
lower panel is why thirty is the number. It is above the longest drift the
clean hold produced and far below the run a real fault produces, so it has
room on both sides and was not chosen by preference.

Data: data/sets/out/PL-CLEAN and PL-SAG, frames.csv, PL_HIP_SAG against the
threshold plank.json declares. Frames 271 to 345 of the clean hold.
"""
from kit import *

NAME = "fig-6-2-confirmation"

W, H = 640, 620

THR = 0.02
WINDOW = 30
PX, PW = 80, 532
AY, AH = 132, 196                     # panel A: the excerpt
BY, BH = 470, 128                     # panel B: the run lengths

EXCERPT = [
    0.0202, 0.0199, 0.0198, 0.0198, 0.0190, 0.0194, 0.0194, 0.0202, 0.0200, 0.0199,
    0.0199, 0.0202, 0.0204, 0.0218, 0.0271, 0.0277, 0.0202, 0.0208, 0.0203, 0.0197,
    0.0200, 0.0200, 0.0196, 0.0251, 0.0255, 0.0190, 0.0258, 0.0268, 0.0260, 0.0260,
    0.0270, 0.0265, 0.0271, 0.0267, 0.0265, 0.0254, 0.0254, 0.0253, 0.0258, 0.0255,
    0.0249, 0.0256, 0.0257, 0.0254, 0.0250, 0.0248, 0.0243, 0.0249, 0.0178, 0.0238,
    0.0230, 0.0234, 0.0261, 0.0257, 0.0253, 0.0259, 0.0194, 0.0259, 0.0253, 0.0186,
    0.0177, 0.0170, 0.0144, 0.0141, 0.0138, 0.0121, 0.0113, 0.0092, 0.0089, 0.0087,
    0.0076, 0.0078, 0.0083, 0.0076,
]
RUN_LO, RUN_HI = 26, 48


def build():
    b = ""

    # ------------------------------- panel A: the drift, as it was measured
    sx = Scale(0, len(EXCERPT) - 1, PX, PX + PW)
    sy = Scale(0.004, 0.032, AY + AH, AY)

    b += txt(PX - 76, 44, "Hip offset from the shoulder-to-ankle line, clean hold", "tb")
    b += txt(PX - 76, 66,
             "Normalised image units. Above the threshold is a sagging hip.", "s")

    b += grid_y(PX, PW, sy, [0.008, 0.016, 0.024, 0.032], "%.3f")
    b += plot_area(PX, AY, PW, AH)

    # The run that would have cued, had the rule been the threshold alone.
    x0, x1 = sx(RUN_LO), sx(RUN_HI)
    b += (f'  <rect x="{x0:.1f}" y="{AY}" width="{x1-x0:.1f}" height="{AH}" '
          f'fill="{WARM}"/>\n')

    ty = sy(THR)
    b += (f'  <line x1="{PX}" y1="{ty:.1f}" x2="{PX+PW}" y2="{ty:.1f}" '
          f'class="lna" stroke-dasharray="6 4"/>\n')
    b += txt(PX + PW - 6, ty + 20, "threshold, +0.02", "sb", "end", fill=ALERT)

    b += polyline([(sx(i), sy(v)) for i, v in enumerate(EXCERPT)],
                  width=1.8, color=ACCENT)

    b += txt((x0 + x1) / 2, AY - 30, "22 frames above the threshold", "tb", "middle")
    b += txt((x0 + x1) / 2, AY - 12, "and no fault is raised", "s", "middle")
    b += (f'  <line x1="{x0:.1f}" y1="{AY-6}" x2="{x1:.1f}" y2="{AY-6}" '
          f'class="lnm" marker-start="url(#am)" marker-end="url(#am)"/>\n')

    b += ticks_x(AY + AH, sx, [0, 20, 40, 60], "%d")
    b += txt(PX + PW / 2, AY + AH + 48, "Frame of the excerpt", "s", "middle")

    # ------------------------------ panel B: where thirty sits between them
    b += txt(PX - 76, 434, "Longest unbroken run past the threshold, frames", "tb")

    bx = Scale(0, 300, PX, PX + PW)
    b += plot_area(PX, BY, PW, BH)
    b += ticks_x(BY + BH, bx, [0, 60, 120, 180, 240, 300], "%d")

    bars = [
        (22, "clean hold, the drift above", ACCENT, "o"),
        (279, "deliberate sag, PL-SAG", ALERT, "d"),
    ]
    for i, (v, lab, col, _k) in enumerate(bars):
        y = BY + 14 + i * 58
        w = bx(v) - PX
        b += (f'  <rect x="{PX}" y="{y}" width="{w:.1f}" height="22" '
              f'rx="3" fill="{col}"/>\n')
        # A bar that nearly fills the plot has no room beside it, so its value
        # goes inside; a short one keeps its value clear of the window rule.
        if w > PW * 0.55:
            b += txt(PX + w - 10, y + 16, "%d" % v, "tb", "end", fill=WHITE)
        else:
            b += txt(max(bx(v), bx(WINDOW)) + 14, y + 16, "%d" % v, "tb", "start")
        b += txt(PX, y + 40, lab, "s", "start")

    wx = bx(WINDOW)
    b += (f'  <line x1="{wx:.1f}" y1="{BY-8}" x2="{wx:.1f}" y2="{BY+BH+4}" '
          f'class="lna" stroke-dasharray="6 4"/>\n')
    b += txt(wx + 10, BY - 16, "the confirmation window, 30 frames", "sb",
             fill=ALERT)
    return svg(W, H, b)
