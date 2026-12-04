# -*- coding: utf-8 -*-
"""Figure 5.4 - What the second phase adds, and where the boundary holds it.

Four components, all of them on the server, none of them on the live path.
The shaded box inside the handset is the same live path Figure 5.1 draws, and
nothing in this figure reaches into it: both arrows that leave the handset
leave after a set has ended.

The profile and session service is drawn quietly because it is not one of the
four. It is the server Figure 5.1 already specifies, and it is here so that
the planner has something to read.

The guard sits between the generator and the reply, in the one position where
it cannot be bypassed. Drawing it inline and not beside the generator is
the whole of NFR-S7.

Handset above, server below, for the same reason as Figures 5.1 and 5.2.
Inside the server the three components that form the answering chain are one
column, so the reply can leave the guard and nothing else.
"""
from kit import *

NAME = "fig-5-4-second-phase-components"

W, H = 640, 730

LANE = 624                 # the outside lane the reply comes back along


def frame(x, y, w, h, name, sub):
    """A package drawn with its name at the top, so contents never cover it."""
    out = f'  <rect x="{x}" y="{y}" width="88" height="22" class="boxq"/>\n'
    out += f'  <rect x="{x}" y="{y+22}" width="{w}" height="{h}" class="boxq"/>\n'
    out += txt(x + 16, y + 48, name, "h")
    out += txt(x + 16, y + 70, sub, "s")
    return out


def build():
    b = ""

    # ------------------------------------------------------- the handset ---
    b += frame(40, 62, 568, 272, "Handset", "unchanged by the second phase")
    b += box(56, 152, 536, 60, "Perception, assessment, cue",
             "the live path, bounded at 300 ms by 3.4.1", cls="boxw")
    b += box(56, 226, 536, 48, "Session records", "the store of 7.6")
    b += box(56, 286, 536, 48, "History and sync client")

    # -------------------------------------------------------- the server ---
    b += frame(40, 408, 568, 276, "FORMA server", "the four additions, and what they read")
    b += box(56, 498, 264, 46, "Profile and session service",
             "already specified in 5.1", cls="boxq")
    b += box(56, 594, 264, 46, "Programme planner")

    b += box(336, 498, 264, 46, "Retrieval index", "the provenance of 6.4.2")
    b += box(336, 570, 264, 46, "Coaching generator")
    b += box(336, 642, 264, 46, "Guard", "inspects what was produced", cls="boxw")

    b += line(468, 544, 468, 570, cls="lnm", marker="am")
    b += line(468, 616, 468, 642, cls="lnm", marker="am")

    # ------------------------------------------------- across the boundary ---
    b += line(200, 334, 200, 430, cls="lnm", marker="am")
    b += txt(212, 376, "derived records only", "e")

    b += line(440, 334, 440, 430, cls="lnm", marker="am")
    b += txt(428, 400, "a fault code and its", "e", "end")
    b += txt(428, 420, "measured values, after the set", "e", "end")

    # The reply, out through the guard and back along the outside.
    b += path(f"M 600 665 L {LANE} 665 L {LANE} 32 L 300 32 L 300 62",
              cls="lnm", marker="am")
    b += txt(610, 24, "the only reply path, and it leaves through the guard",
             "e", "end")
    return svg(W, H, b)
