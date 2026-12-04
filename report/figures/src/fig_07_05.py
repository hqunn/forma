# -*- coding: utf-8 -*-
"""Figure 7.5 - The session record, and what it deliberately does not hold.

One record per set, written locally when the set ends. There is no database:
the record is a document, so it is drawn as one, with the four repeating parts
owned by the root, not joined to it.

Two claims are the reason the figure exists. `spec_version` is what makes an
old record readable once a threshold has moved, so it is marked. And the
absence at the foot is the whole of NFR-S2: no frame, no still image and no
landmark sequence is in this structure, which is why synchronising it cannot
leak the movement.

The four parts are a two-by-two grid rather than a row. In a row they need a
canvas four field names wide, and a field name set at four points is not a
field name.

Field names are those the client writes, in SessionViewModel.writeSetRecord.
"""
from kit import *

NAME = "fig-7-5-data-model"

W, H = 640, 728

ROOTX, ROOTY, ROOTW = 24, 40, 330
CW = 290
LCX, RCX = 161, 479          # the two part columns, by centre
LANE = 320                   # the lane the lower pair hangs from


def build():
    b = ""

    root_rows = [
        "record_id",
        "written, started_at, ended_at",
        "duration_s",
        "exercise, spec_id",
        "spec_version",
        "reps  |  hold_s",
        "reps_with_fault, cues_spoken",
        "suppressed : map<reason, count>",
        "pose_rate, fps",
    ]
    svg_, rh = uml_class(ROOTX, ROOTY, ROOTW, "SessionRecord",
                         stereo="document", rows=root_rows, cls="box")
    b += svg_
    b += txt(ROOTX, ROOTY - 14, "One JSON file per set", "s")

    # The one field the rest of the record's future depends on. uml_class puts
    # row i at y + head + 24 + i*rh, and head is 52 when a stereotype is
    # present, so the band is painted over the row already there rather than
    # adding a second copy of it lower down.
    base = ROOTY + 52 + 24 + 4 * 20
    b += (f'  <rect x="{ROOTX+4}" y="{base-15}" width="{ROOTW-8}" height="20" '
          f'rx="3" fill="{WARM}"/>\n')
    b += txt(ROOTX + 12, base, "spec_version", "mb", fill=ALERT)
    b += line(ROOTX + ROOTW, base - 5, 380, base - 5, cls="lna")
    b += txt(390, base - 12, "what makes an old", "sb", fill=ALERT)
    b += txt(390, base + 6, "record readable after", "s")
    b += txt(390, base + 24, "a threshold moves", "s")

    # The four owned collections, two by two.
    parts = [
        ("RepetitionRow", "reps_detail", "1..*",
         ["rep", "raised : [code]", "extremes : map<code,", "  value>"]),
        ("FaultEntry", "faults", "0..*",
         ["code, rep, phase", "since_ms", "value, threshold", "declared, mirrored"]),
        ("CueEntry", "cues", "0..*",
         ["code", "confirmed_ms", "selected_ms", "dispatched_ms, total_ms"]),
        ("MeasuredRange", "measured", "0..*",
         ["code", "min, max, threshold", "measured_frames", "unmeasured_frames"]),
    ]
    places = [(LCX, 332, 316), (RCX, 332, 316), (LCX, 510, 494), (RCX, 510, 494)]

    rootc = ROOTX + ROOTW / 2
    b += path(f"M{rootc} {ROOTY+rh} V 304 H {LCX}", cls="ln", marker=None)
    b += path(f"M{rootc} {ROOTY+rh} V 304 H {RCX}", cls="ln", marker=None)
    b += path(f"M{LANE} 304 V 482 H {LCX}", cls="ln", marker=None)
    b += path(f"M{LANE} 304 V 482 H {RCX}", cls="ln", marker=None)

    for (name, field, mult, rows), (cx, py, dy) in zip(parts, places):
        svg2, _ = uml_class(cx - CW / 2, py, CW, name, rows=rows, cls="boxp")
        b += svg2
        b += diamond(cx, dy, 18, 22, cls="boxk")
        b += line(cx, dy + 11, cx, py, cls="ln", marker=None)
        b += txt(cx + 16, dy + 5, mult, "sb")
        b += txt(cx + 56, dy + 5, field, "mb")

    # What is not in the structure, which is the privacy claim.
    b += txt(24, 670, "What this structure cannot hold", "h")
    b += txt(24, 698, "No frame, no still image, no landmark sequence, and no "
             "derived geometry beyond", "e")
    b += txt(24, 718, "the values measured against each threshold. That is "
             "NFR-S2.", "e")
    return svg(W, H, b)
