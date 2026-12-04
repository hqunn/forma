# -*- coding: utf-8 -*-
"""Figure 7.6 - The entities the second phase stores.

Four tables, and every one of them is fixed by a requirement that already
exists. The identifier is minted on the device because FR-16 says a repeated
synchronisation must not duplicate; the specification version travels with the
session because FR-18 says a restored record has to stay interpretable; and
Deletion is a table of its own because FR-17 says a deletion made offline must
not be undone by the next synchronisation.

Session.payload is the document drawn in Figure 7.5, unchanged. That is the
point of the pair: the record format is the contract, and where it is stored
is not.

The rows are positioned from the heights the boxes report rather than from
constants. Profile grew three columns when 4.8 settled what an identity is,
and the elbows between the tables had been pinned to where its bottom edge
used to be.
"""
from kit import *

NAME = "fig-7-6-entities"

W, H = 640, 712

PX, PW = 190, 250         # Profile
SX, SW = 24, 250          # Session
DX, DW = 366, 250         # Deletion
EX, EW = 24, 240          # Exercise
PY = 36


def build():
    b = ""
    b += txt(24, 22,
             "The second-phase store: SQLite behind FastAPI, decided in 4.3.3",
             "sb")

    prof, ph = uml_class(PX, PY, PW, "Profile", stereo="table", rows=[
        "profile_id  PK",
        "email  UQ",
        "email_verified_at",
        "password_verifier",
        "provider_subject  UQ",
        "created_at",
    ])

    SY = PY + ph + 76
    sess, sh = uml_class(SX, SY, SW, "Session", stereo="table", rows=[
        "session_id  PK",
        "profile_id  FK",
        "started_at, ended_at",
        "spec_id, spec_version  FK",
        "payload",
        "synced_at",
    ])
    dele, dh = uml_class(DX, SY, DW, "Deletion", stereo="table", rows=[
        "session_id  PK",
        "profile_id  FK",
        "deleted_at",
    ])

    EY = SY + sh + 64
    exer, eh = uml_class(EX, EY, EW, "Exercise", stereo="table", rows=[
        "spec_id, version  PK",
        "name, kind",
        "published_at",
    ])
    b += prof + sess + dele + exer

    scx = SX + SW / 2
    dcx = DX + DW / 2
    ecx = EX + 72                      # left of centre, so the label clears
    mid = PY + ph + 36                 # the row the two elbows share
    lx, rx = PX + 72, PX + 180         # where each elbow leaves Profile

    # Profile 1 : * Session
    b += path("M %d %d L %d %d L %d %d L %d %d"
              % (lx, PY + ph, lx, mid, scx, mid, scx, SY),
              cls="lnm", marker=None)
    b += txt((scx + lx) / 2, mid - 8, "owns", "e", "middle")
    b += txt((scx + lx) / 2, mid + 18, "1 : *", "e", "middle")

    # Profile 1 : * Deletion
    b += path("M %d %d L %d %d L %d %d L %d %d"
              % (rx, PY + ph, rx, mid, dcx, mid, dcx, SY),
              cls="lnm", marker=None)
    b += txt((dcx + rx) / 2, mid - 8, "records", "e", "middle")
    b += txt((dcx + rx) / 2, mid + 18, "1 : *", "e", "middle")

    # Session * : 1 Exercise
    b += line(ecx, SY + sh, ecx, EY, cls="lnm", marker=None)
    b += txt(ecx + 12, SY + sh + 22, "scored under", "e")
    b += txt(ecx + 12, SY + sh + 42, "* : 1", "e")

    # A Deletion removes a Session that may already be gone, so the edge is
    # dashed: the row it names is not guaranteed to be there when it arrives.
    dy = SY + dh / 2
    b += line(DX, dy, SX + SW, dy, cls="lnd", marker=None)
    b += txt((DX + SX + SW) / 2, dy - 10, "removes", "e", "middle")
    b += txt((DX + SX + SW) / 2, dy + 18, "1 : 0..1", "e", "middle")

    return svg(W, H, b)
