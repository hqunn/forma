# -*- coding: utf-8 -*-
"""Shared visual language for the FORMA report figures.

One stylesheet, one geometry helper set. Every figure in docs/report/figures/
is produced through this module so that the whole figure list reads as one
set rather than fifteen separate drawings.
"""

INK    = "#16323D"   # primary ink: borders, headings
MUTED  = "#4A646F"   # secondary text
HAIR   = "#C7D6DC"   # hairlines, dividers, inactive edges
FILL   = "#F2F7F9"   # ordinary box fill
WARM   = "#FDF0EB"   # fill for anything on the deadline path
ACCENT = "#2E7D8F"   # teal: live path, emphasis
ALERT  = "#E8663C"   # orange: the hard deadline, faults
GREEN  = "#3E9E7A"
WHITE  = "#FFFFFF"

FONT = "Segoe UI, Calibri, Helvetica Neue, Arial, sans-serif"
MONO = "Consolas, DejaVu Sans Mono, Courier New, monospace"

STYLE = f"""
  text {{ font-family: {FONT}; fill: {INK}; }}
  .t    {{ font-size: 16px; }}
  .tb   {{ font-size: 16px; font-weight: 600; }}
  .s    {{ font-size: 14px; fill: {MUTED}; }}
  .sb   {{ font-size: 14px; font-weight: 600; fill: {MUTED}; }}
  .e    {{ font-size: 14px; fill: {MUTED}; }}
  .h    {{ font-size: 18px; font-weight: 600; }}
  .m    {{ font-family: {MONO}; font-size: 13.5px; }}
  .mb   {{ font-family: {MONO}; font-size: 13.5px; font-weight: 600; }}
  .cap  {{ font-size: 14px; fill: {MUTED}; font-style: italic; }}
  .box  {{ fill: {FILL};  stroke: {INK};    stroke-width: 1.4; }}
  .boxw {{ fill: {WARM};  stroke: {ALERT};  stroke-width: 1.4; }}
  .boxp {{ fill: {WHITE}; stroke: {INK};    stroke-width: 1.4; }}
  .boxq {{ fill: {WHITE}; stroke: {HAIR};   stroke-width: 1.4; }}
  .boxd {{ fill: none;    stroke: {MUTED};  stroke-width: 1.2; stroke-dasharray: 5 4; }}
  .boxk {{ fill: {INK};   stroke: {INK};    stroke-width: 1.4; }}
  .reg  {{ fill: none;    stroke: {HAIR};   stroke-width: 1.2; }}
  .ln   {{ stroke: {INK};   stroke-width: 1.4; fill: none; }}
  .lnm  {{ stroke: {MUTED}; stroke-width: 1.2; fill: none; }}
  .lnh  {{ stroke: {HAIR};  stroke-width: 1.2; fill: none; }}
  .lna  {{ stroke: {ALERT}; stroke-width: 1.6; fill: none; }}
  .lnd  {{ stroke: {MUTED}; stroke-width: 1.2; fill: none; stroke-dasharray: 5 4; }}
  .life {{ stroke: {HAIR};  stroke-width: 1.2; stroke-dasharray: 4 4; }}
"""


def svg(w, h, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}">\n'
        f'  <style>{STYLE}  </style>\n'
        f'  <defs>\n'
        f'    <marker id="a" viewBox="0 0 10 10" refX="9.2" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0.8 L10,5 L0,9.2 z" fill="{INK}"/></marker>\n'
        f'    <marker id="am" viewBox="0 0 10 10" refX="9.2" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0.8 L10,5 L0,9.2 z" fill="{MUTED}"/></marker>\n'
        f'    <marker id="aa" viewBox="0 0 10 10" refX="9.2" refY="5" markerWidth="7" '
        f'markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0,0.8 L10,5 L0,9.2 z" fill="{ALERT}"/></marker>\n'
        f'    <marker id="ao" viewBox="0 0 10 10" refX="9.6" refY="5" markerWidth="8" '
        f'markerHeight="8" orient="auto-start-reverse">'
        f'<path d="M0.5,0.8 L10,5 L0.5,9.2" fill="none" stroke="{MUTED}" stroke-width="1.5"/></marker>\n'
        f'    <marker id="tri" viewBox="0 0 10 10" refX="9.6" refY="5" markerWidth="11" '
        f'markerHeight="11" orient="auto-start-reverse">'
        f'<path d="M0.5,0.6 L10,5 L0.5,9.4 z" fill="{WHITE}" stroke="{INK}" stroke-width="1.2"/></marker>\n'
        f'  </defs>\n'
        f'  <rect x="0" y="0" width="{w}" height="{h}" fill="{WHITE}"/>\n'
        f'{body}\n</svg>\n'
    )


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def txt(x, y, s, cls="t", anchor="start", fill=None):
    # An inline style, not a fill attribute. The stylesheet sets a fill on
    # `text`, and a CSS rule beats a presentation attribute, so `fill="..."`
    # was discarded in every figure that used it.
    f = f' style="fill:{fill}"' if fill else ""
    return (f'  <text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}"{f}>'
            f'{esc(s)}</text>\n')


def lines(x, y, rows, cls="t", anchor="start", dy=18, fill=None):
    """Several lines of text sharing a left edge."""
    out = ""
    for i, r in enumerate(rows):
        out += txt(x, y + i * dy, r, cls, anchor, fill)
    return out


def box(x, y, w, h, title=None, sub=None, cls="box", r=4, tcls="tb", scls="s"):
    out = f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{cls}"/>\n'
    cx = x + w / 2
    if title is not None and sub:
        out += txt(cx, y + h / 2 - 3, title, tcls, "middle")
        out += txt(cx, y + h / 2 + 15, sub, scls, "middle")
    elif title is not None:
        out += txt(cx, y + h / 2 + 5, title, tcls, "middle")
    return out


def line(x1, y1, x2, y2, cls="ln", marker="a", dash=None):
    m = f' marker-end="url(#{marker})"' if marker else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"{m}{d}/>\n'


def path(d, cls="ln", marker="a"):
    m = f' marker-end="url(#{marker})"' if marker else ""
    return f'  <path d="{d}" class="{cls}"{m}/>\n'


def ell(cx, cy, rx, ry, cls="boxp"):
    return f'  <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="{cls}"/>\n'


def usecase(cx, cy, rx, ry, idlabel, name, two=None):
    """A UML use-case oval with an id above the name."""
    out = ell(cx, cy, rx, ry)
    if two:
        out += txt(cx, cy - 14, idlabel, "sb", "middle")
        out += txt(cx, cy + 3, name, "tb", "middle")
        out += txt(cx, cy + 20, two, "tb", "middle")
    else:
        out += txt(cx, cy - 7, idlabel, "sb", "middle")
        out += txt(cx, cy + 12, name, "tb", "middle")
    return out


def actor(x, y, label, scale=1.0):
    """UML stick actor; (x, y) is the top of the head."""
    s = scale
    out = (f'  <g stroke="{INK}" stroke-width="1.5" fill="none">\n'
           f'    <circle cx="{x}" cy="{y + 8*s}" r="{8*s}" fill="{WHITE}"/>\n'
           f'    <line x1="{x}" y1="{y + 16*s}" x2="{x}" y2="{y + 40*s}"/>\n'
           f'    <line x1="{x - 13*s}" y1="{y + 24*s}" x2="{x + 13*s}" y2="{y + 24*s}"/>\n'
           f'    <line x1="{x}" y1="{y + 40*s}" x2="{x - 11*s}" y2="{y + 58*s}"/>\n'
           f'    <line x1="{x}" y1="{y + 40*s}" x2="{x + 11*s}" y2="{y + 58*s}"/>\n'
           f'  </g>\n')
    out += txt(x, y + 76 * s, label, "tb", "middle")
    return out


def diamond(cx, cy, w, h, cls="boxp"):
    return (f'  <path d="M{cx} {cy-h/2} L{cx+w/2} {cy} L{cx} {cy+h/2} '
            f'L{cx-w/2} {cy} z" class="{cls}"/>\n')


def pill(x, y, w, h, label, cls="boxp", tcls="tb"):
    return box(x, y, w, h, label, cls=cls, r=h / 2, tcls=tcls)


def caption(x, y, s):
    return txt(x, y, s, "cap")


def ell_edge(x0, y0, cx, cy, rx, ry):
    """Point on the ellipse (cx,cy,rx,ry) along the ray toward (x0,y0)."""
    import math
    dx, dy = x0 - cx, y0 - cy
    s = 1.0 / math.sqrt((dx / rx) ** 2 + (dy / ry) ** 2)
    return round(cx + dx * s, 1), round(cy + dy * s, 1)


def assoc(ax, ay, cx, cy, rx, ry, cls="lnm"):
    """UML association: a plain line, no arrowhead, stopping at the oval."""
    px, py = ell_edge(ax, ay, cx, cy, rx, ry)
    return line(ax, ay, px, py, cls=cls, marker=None)


def package(x, y, w, h, name, sub=None, cls="boxp", tw=86, th=22):
    """UML package: a tab above a body."""
    out = f'  <rect x="{x}" y="{y}" width="{tw}" height="{th}" class="{cls}"/>\n'
    out += f'  <rect x="{x}" y="{y+th}" width="{w}" height="{h}" class="{cls}"/>\n'
    out += txt(x + w / 2, y + th + h / 2 + (0 if sub else 5) - (8 if sub else 0),
               name, "tb", "middle")
    if sub:
        out += txt(x + w / 2, y + th + h / 2 + 14, sub, "s", "middle")
    return out


def node(x, y, w, h, stereo, name, cls="boxp"):
    """UML node, drawn flat with a stereotype line above the name."""
    out = f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" class="{cls}"/>\n'
    out += txt(x + 16, y + 24, "«" + stereo + "»", "s")
    out += txt(x + 16, y + 44, name, "tb")
    return out


def uml_h(stereo, rows, head=34, rh=20, pad=10):
    h = head + (18 if stereo else 0)
    if rows:
        h += pad * 2 + rh * len(rows)
    return h


def uml_class(x, y, w, name, stereo=None, rows=None, cls="boxp", rh=20):
    """UML class box: name compartment above an operations compartment."""
    head = 34 + (18 if stereo else 0)
    h = uml_h(stereo, rows, rh=rh)
    out = f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" class="{cls}"/>\n'
    if stereo:
        out += txt(x + w / 2, y + 20, "«" + stereo + "»", "s", "middle")
        out += txt(x + w / 2, y + 42, name, "tb", "middle")
    else:
        out += txt(x + w / 2, y + 23, name, "tb", "middle")
    if rows:
        out += (f'  <line x1="{x}" y1="{y+head}" x2="{x+w}" y2="{y+head}" '
                f'stroke="{INK}" stroke-width="1.2"/>\n')
        for i, r in enumerate(rows):
            out += txt(x + 12, y + head + 10 + 14 + i * rh, r, "m")
    return out, h


def dot(cx, cy, r=5, fill=None):
    return f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill or INK}"/>\n'


def start_node(cx, cy, r=11):
    return dot(cx, cy, r)


def end_node(cx, cy, r=13):
    return (f'  <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" '
            f'stroke-width="1.6"/>\n' + dot(cx, cy, r - 5))


# ----------------------------------------------------------------- charts ---
# Three figures in Chapter 9 plot measurements rather than structure. They are
# drawn with the same ink, hairlines and type as every other figure, so the
# report reads as one set. Grid rules are solid hairlines; a dashed rule in
# these plots always means a declared bound and never a gridline.


class Scale:
    """Linear map from a data range onto a pixel range."""

    def __init__(self, lo, hi, p0, p1):
        self.lo, self.hi, self.p0, self.p1 = lo, hi, p0, p1

    def __call__(self, v):
        if self.hi == self.lo:
            return self.p0
        return self.p0 + (v - self.lo) * (self.p1 - self.p0) / (self.hi - self.lo)


def plot_area(x, y, w, h):
    """The two rules that bound a plot. No box, no fill."""
    return (f'  <line x1="{x}" y1="{y}" x2="{x}" y2="{y+h}" class="lnh"/>\n'
            f'  <line x1="{x}" y1="{y+h}" x2="{x+w}" y2="{y+h}" class="lnh"/>\n')


def grid_y(x, w, sy, values, fmt="%g", label=True, pad=10):
    """Horizontal hairline per value, with the value set to the left."""
    out = ""
    for v in values:
        py = round(sy(v), 1)
        out += f'  <line x1="{x}" y1="{py}" x2="{x+w}" y2="{py}" class="lnh"/>\n'
        if label:
            out += txt(x - pad, py + 4, fmt % v, "s", "end")
    return out


def ticks_x(y, sx, values, fmt="%g", dy=20):
    out = ""
    for v in values:
        out += txt(round(sx(v), 1), y + dy, fmt % v, "s", "middle")
    return out


def rule(x, w, sy, v, label, cls="lna", anchor="end", dx=-6, dy=-7):
    """A declared bound: dashed, labelled, and never confusable with a grid."""
    py = round(sy(v), 1)
    out = (f'  <line x1="{x}" y1="{py}" x2="{x+w}" y2="{py}" class="{cls}" '
           f'stroke-dasharray="6 4"/>\n')
    px = x + w + dx if anchor == "start" else x + w + dx
    out += txt(px, py + dy, label, "sb", anchor,
               fill=ALERT if cls == "lna" else None)
    return out


def polyline(pts, cls="ln", width=2.0, color=None):
    """A series. Breaks wherever the data has no value."""
    out = ""
    run = []
    for p in list(pts) + [None]:
        if p is None:
            if len(run) > 1:
                d = " ".join("%.1f,%.1f" % q for q in run)
                c = f' stroke="{color}"' if color else ""
                out += (f'  <polyline points="{d}" fill="none" class="{cls}"{c} '
                        f'stroke-width="{width}" stroke-linejoin="round" '
                        f'stroke-linecap="round"/>\n')
            run = []
        else:
            run.append(p)
    return out


def marker(cx, cy, kind="o", r=4.5, fill=None, stroke=None):
    """A data point. The shape carries identity alongside the colour, so a
    reader who cannot separate the two hues still reads two series."""
    f, s = fill or WHITE, stroke or INK
    if kind == "o":
        return (f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{f}" '
                f'stroke="{s}" stroke-width="1.6"/>\n')
    if kind == "s":
        return (f'  <rect x="{cx-r:.1f}" y="{cy-r:.1f}" width="{2*r}" '
                f'height="{2*r}" fill="{f}" stroke="{s}" stroke-width="1.6"/>\n')
    if kind == "d":
        return (f'  <path d="M{cx:.1f} {cy-r-0.7:.1f} L{cx+r+0.7:.1f} {cy:.1f} '
                f'L{cx:.1f} {cy+r+0.7:.1f} L{cx-r-0.7:.1f} {cy:.1f} z" '
                f'fill="{f}" stroke="{s}" stroke-width="1.6"/>\n')
    raise ValueError(kind)


def legend(x, y, items, gap=186):
    """Identity is never carried by colour alone: every entry pairs its mark
    with its name, and the marks differ in shape as well as in hue."""
    out = ""
    for i, (kind, color, name) in enumerate(items):
        px = x + i * gap
        out += marker(px, y - 4, kind, fill=color, stroke=color)
        out += txt(px + 14, y, name, "t")
    return out
