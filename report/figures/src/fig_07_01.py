# -*- coding: utf-8 -*-
"""Figure 7.1 - Class diagram of the two client modules.

Drawn with the module boundary visible, because the boundary is the design
claim: every type that decides anything about the movement is on the left,
where no Android type can be referenced, and the right holds only conversion,
sequencing and timing. The single edge between the modules points right to
left, which is the direction the build permits.

The boxes carry names and no member lists. Tables 7.1 to 7.3 beside the
figure give every type its role in a sentence, so printing the signatures
twice bought nothing and cost the width that made the drawing readable.
The three groups in the drawing are the three tables, in order.
"""
from kit import *

NAME = "fig-7-1-classes"

W, H = 640, 566

AFX, AFW = 16, 396          # the assessment frame
CAX, CBX, CW = 32, 232, 172  # its two columns
PFX, PFW = 440, 184         # the app frame
PCX, PCW = 456, 156
FY, FH = 56, 448


def build():
    boxes, edges = [], ""

    def put(x, y, w, name, stereo=None):
        svg_, h = uml_class(x, y, w, name, stereo=stereo, rows=None)
        boxes.append(svg_)
        return (x, y, w, h)

    def cx(p):
        return p[0] + p[2] / 2

    def down(a, bb, cls="ln"):
        return line(cx(a), a[1] + a[3], cx(bb), bb[1], cls=cls)

    # ------------------------------------------------------- the frames ---
    b = f'  <rect x="{AFX}" y="{FY}" width="{AFW}" height="{FH}" rx="8" class="reg"/>\n'
    b += txt(CAX, 84, "assessment", "h")
    b += txt(CAX, 104, "Plain Kotlin. No Android type is reachable.", "s")
    b += f'  <rect x="{PFX}" y="{FY}" width="{PFW}" height="{FH}" rx="8" class="reg"/>\n'
    b += txt(PCX, 84, "app", "h")
    b += txt(PCX, 104, "Android. Judges nothing.", "s")

    b += txt(CAX, 140, "the specification", "sb")
    b += txt(CBX, 140, "the live assessment", "sb")
    b += txt(PCX, 140, "the client", "sb")

    # ------------------------------------- assessment, the specification ---
    SPEC = put(CAX, 149, CW, "ExerciseSpec", stereo="data")
    LOAD = put(CAX, 217, CW, "SpecLoader", stereo="object")
    MEAS = put(CAX, 285, CW, "Measurements", stereo="object")
    LAND = put(CAX, 353, CW, "Landmarks", stereo="object")

    # ------------------------------------ assessment, the live assessment ---
    SESS = put(CBX, 158, CW, "AssessmentSession")
    SEG = put(CBX, 226, CW, "Segmenter")
    EVAL = put(CBX, 294, CW, "FaultEvaluator")
    TRIG = put(CBX, 362, CW, "TriggerPolicy")
    CAL = put(CBX, 416, CW, "RepOutcome", stereo="data")

    # ---------------------------------------------------------- the app ---
    VM = put(PCX, 158, PCW, "SessionViewModel")
    ENG = put(PCX, 212, PCW, "PoseEngine")
    ADA = put(PCX, 266, PCW, "FrameAdapter", stereo="object")
    boxes.append(txt(PCX, 344, "audio output", "sb"))
    put(PCX, 354, PCW, "CuePlayer")
    put(PCX, 402, PCW, "Narrator")
    put(PCX, 450, PCW, "StageTones")

    # What one frame does inside the assessment module, in order.
    edges += down(SESS, SEG)
    edges += down(SEG, EVAL)
    edges += down(EVAL, TRIG)

    # What those four read. Each pair shares a centre line.
    for a, c in ((SPEC, SESS), (LOAD, SEG), (MEAS, EVAL), (LAND, TRIG)):
        y = c[1] + c[3] / 2
        edges += line(a[0] + a[2], y, c[0], y, cls="lnd")
    edges += line(cx(LAND), LAND[1], cx(MEAS), MEAS[1] + MEAS[3], cls="lnd")

    # The session emits one of these at every closing boundary, so the edge
    # leaves the session and not the policy above it.
    edges += path(f"M {CBX} 186 L 216 186 L 216 442 L {CBX} 442", cls="lnd")

    # Sequencing inside the Android module.
    edges += down(VM, ENG)
    edges += down(ENG, ADA)

    # The one edge between the modules, pointing from the dependent module to
    # the one it depends on, which is right to left. There is no edge in the
    # other direction: nothing in assessment can name an Android type.
    edges += line(PCX, 175, CBX + CW, 175, cls="lnd")
    edges += txt(AFX, 530,
                 "The one edge between the modules points left: the client "
                 "uses the library,", "e")
    edges += txt(AFX, 548, "and nothing in the library can name an Android "
                 "type.", "e")

    return svg(W, H, b + edges + "".join(boxes))
