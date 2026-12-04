# -*- coding: utf-8 -*-
"""Figure 6.1 - The repetition driver, with the band that stops it chattering.

Two measured repetitions of the squat, plotted as the evaluator sees them:
one scalar, the knee angle, from which every statement about where the trainee
is in the movement is derived.

The figure exists for the claim in 6.3 that one threshold is not enough. A
single line crossed by this signal would be crossed several times at each
turning point. Two lines, with the signal required to travel the distance
between them, change the state once. The shaded band is that distance.

The breaks in the line are frames on which the driver could not be measured,
which is the unmeasurable path of 6.5.1 and not a drawing artefact. There are
25 of them in the 226 frames shown.

Data: data/sets/out/SQ-CLEAN/frames.csv, frames 155 to 380, scored by the
replay harness of 9.3.2 against bodyweight-squat.json v0.5.0.
"""
from kit import *

NAME = "fig-6-1-rep-driver"

W, H = 640, 520

ENTER, EXIT = 145.0, 156.0          # the declared hysteresis bounds
PX, PY, PW, PH = 80, 88, 532, 300

# (seconds from the start of the window, knee angle in degrees or None)
TRACE = [
    (0.000, 134.62), (0.033, None), (0.066, 151.86), (0.100, 158.14), (0.133, 159.15), (0.166, 159.73),
    (0.200, 160.82), (0.233, 161.09), (0.266, 161.31), (0.300, 161.49), (0.333, 161.49), (0.366, 161.13),
    (0.400, 160.93), (0.433, 160.89), (0.466, 160.89), (0.500, 160.76), (0.533, 160.76), (0.566, 159.96),
    (0.600, 159.76), (0.633, 159.68), (0.666, 159.29), (0.700, 159.29), (0.733, 159.32), (0.766, 159.94),
    (0.800, 160.22), (0.833, 160.22), (0.866, 160.05), (0.900, 159.72), (0.933, None), (0.966, None),
    (1.000, None), (1.033, None), (1.066, 157.99), (1.100, 154.63), (1.133, None), (1.166, 151.91),
    (1.200, 133.20), (1.233, 122.45), (1.266, 121.86), (1.300, 115.93), (1.333, 105.63), (1.366, 97.81),
    (1.400, 94.56), (1.433, 90.62), (1.466, 85.26), (1.500, 81.40), (1.533, 73.95), (1.566, 69.72),
    (1.600, 69.39), (1.633, 69.03), (1.666, 68.70), (1.700, 66.93), (1.733, 63.70), (1.766, 61.52),
    (1.800, 55.83), (1.833, 54.43), (1.866, 52.61), (1.900, 49.30), (1.933, 47.37), (1.966, 45.81),
    (2.000, None), (2.033, None), (2.066, 44.50), (2.100, 40.49), (2.133, 39.61), (2.166, 38.96),
    (2.200, 37.82), (2.233, 36.78), (2.266, 36.05), (2.300, 35.70), (2.333, 35.48), (2.366, 34.96),
    (2.400, 34.62), (2.433, 34.26), (2.466, 34.11), (2.500, 34.11), (2.533, 34.46), (2.566, 34.52),
    (2.600, 35.02), (2.633, 35.25), (2.666, 35.98), (2.700, 38.36), (2.733, 40.58), (2.766, 42.97),
    (2.800, 43.16), (2.833, 46.76), (2.866, 50.06), (2.900, 54.45), (2.933, 57.17), (2.966, 59.15),
    (3.000, 62.63), (3.033, 64.57), (3.066, 64.82), (3.100, 65.75), (3.133, 68.65), (3.166, 69.75),
    (3.200, 74.53), (3.233, 77.58), (3.266, 83.57), (3.300, 89.24), (3.333, 94.96), (3.366, 97.68),
    (3.400, 102.05), (3.433, 105.03), (3.466, 116.18), (3.500, 117.43), (3.533, None), (3.566, 131.64),
    (3.600, 146.89), (3.633, 149.88), (3.666, 161.19), (3.700, 170.28), (3.733, 174.09), (3.766, 175.24),
    (3.800, 176.84), (3.833, 176.84), (3.866, 176.47), (3.900, 176.47), (3.933, 177.10), (3.966, 177.33),
    (4.000, 177.10), (4.033, 176.89), (4.066, 176.20), (4.100, 176.04), (4.133, 176.04), (4.166, 176.01),
    (4.200, 176.00), (4.233, 175.48), (4.266, 175.32), (4.300, 175.20), (4.333, 175.13), (4.366, 174.93),
    (4.400, 174.19), (4.433, 170.49), (4.466, 167.63), (4.500, 164.03), (4.533, 161.45), (4.566, 157.24),
    (4.600, None), (4.633, 152.45), (4.666, 144.27), (4.700, 137.66), (4.733, 126.50), (4.766, 119.88),
    (4.800, 117.62), (4.833, 105.80), (4.866, 100.57), (4.900, 95.28), (4.933, 93.36), (4.966, 89.58),
    (5.000, 78.67), (5.033, 72.64), (5.066, 71.18), (5.100, 70.28), (5.133, 70.28), (5.166, 65.00),
    (5.200, 61.14), (5.233, None), (5.266, None), (5.300, 58.17), (5.333, 55.96), (5.366, None),
    (5.400, None), (5.433, None), (5.466, None), (5.500, None), (5.533, 50.57), (5.566, 38.32),
    (5.600, 36.46), (5.633, 34.68), (5.666, 33.74), (5.700, 33.59), (5.733, 32.86), (5.766, 32.52),
    (5.800, 32.42), (5.833, 32.38), (5.866, 32.38), (5.900, 32.13), (5.933, 32.13), (5.966, 31.99),
    (6.000, 31.99), (6.033, 33.34), (6.066, 34.08), (6.100, 34.91), (6.133, None), (6.166, None),
    (6.200, None), (6.233, None), (6.266, None), (6.300, None), (6.333, None), (6.366, None),
    (6.400, 36.21), (6.433, 55.02), (6.466, 57.35), (6.500, 57.39), (6.533, 60.38), (6.566, 64.43),
    (6.600, 66.31), (6.633, 71.10), (6.666, 76.72), (6.700, 84.18), (6.733, 93.15), (6.766, 96.12),
    (6.800, 103.42), (6.833, 108.07), (6.866, 116.51), (6.900, 126.40), (6.933, 132.92), (6.966, 140.02),
    (7.000, 154.10), (7.033, 158.23), (7.066, 161.64), (7.100, 162.48), (7.133, 166.92), (7.166, 169.15),
    (7.200, 169.15), (7.233, 168.15), (7.266, 167.00), (7.300, 167.00), (7.333, 167.36), (7.366, 173.38),
    (7.400, 173.79), (7.433, 174.27), (7.466, 174.27), (7.500, 173.81),
]

# Where the segmenter completed a repetition and the count advanced.
COMPLETED = [(0.1, 1), (3.666, 2), (7.033, 3)]


def build():
    b = ""
    sx = Scale(0, TRACE[-1][0], PX, PX + PW)
    sy = Scale(20, 190, PY + PH, PY)

    b += txt(PX - 72, 42, "Knee angle, degrees", "tb")
    b += txt(PX - 72, 64,
             "Hip to knee to ankle, the mean of the two sides, median-filtered "
             "over three frames.", "s")

    b += grid_y(PX, PW, sy, [20, 60, 100, 140, 180], "%d")
    b += plot_area(PX, PY, PW, PH)

    # The band the signal has to cross before the state may change back.
    yt, yb = sy(EXIT), sy(ENTER)
    b += (f'  <rect x="{PX}" y="{yt:.1f}" width="{PW}" height="{yb-yt:.1f}" '
          f'fill="{WARM}"/>\n')
    for v, lab in ((EXIT, "completes at 156"), (ENTER, "enters at 145")):
        py = sy(v)
        b += (f'  <line x1="{PX}" y1="{py:.1f}" x2="{PX+PW}" y2="{py:.1f}" '
              f'class="lna" stroke-dasharray="6 4"/>\n')
    b += txt(sx(1.55), sy(EXIT) - 10, "completes at 156 deg", "sb", "start",
             fill=ALERT)
    b += txt(sx(1.55), sy(ENTER) + 19, "enters at 145 deg", "sb", "start",
             fill=ALERT)
    b += txt(PX + PW - 8, (yt + yb) / 2 + 5, "the hysteresis band", "sb", "end",
             fill=ALERT)

    b += polyline([(sx(t), sy(d)) if d is not None else None for t, d in TRACE],
                  width=2.0, color=ACCENT)

    # Each completion, marked where the count actually advanced.
    for i, (t, n) in enumerate(COMPLETED):
        px = sx(t)
        b += (f'  <line x1="{px:.1f}" y1="{PY}" x2="{px:.1f}" y2="{PY+PH}" '
              f'class="lnd" stroke-dasharray="4 5"/>\n')
        b += marker(px, sy(EXIT), "s", r=5.0, fill=ACCENT, stroke=ACCENT)
        # Alternate rows, because two completions can fall close enough on a
        # narrow canvas for their labels to meet.
        ly = PY + 20 + (i % 2) * 22
        if px > PX + PW * 0.72:
            b += txt(px - 10, ly, "count becomes %d" % n, "sb", "end")
        else:
            b += txt(px + 10, ly, "count becomes %d" % n, "sb")

    # What the shape of the trace is, named on the trace itself.
    for t, lab in ((1.30, "descending"), (2.45, "turning"), (3.70, "ascending")):
        b += txt(sx(t), sy(25), lab, "s", "middle")

    b += ticks_x(PY + PH, sx, [0, 1, 2, 3, 4, 5, 6, 7], "%d")
    b += txt(PX + PW / 2, PY + PH + 48, "Seconds", "s", "middle")
    return svg(W, H, b)
