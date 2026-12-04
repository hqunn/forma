# -*- coding: utf-8 -*-
"""Emit every figure source in src/ as an SVG in out/."""
import importlib.util, io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SRC, OUT = os.path.join(HERE, "src"), os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

only = sys.argv[1:]
built = []
n = 0
for f in sorted(os.listdir(SRC)):
    if not f.endswith(".py"):
        continue
    if only and not any(o in f for o in only):
        continue
    spec = importlib.util.spec_from_file_location(f[:-3], os.path.join(SRC, f))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = os.path.join(OUT, mod.NAME + ".svg")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(mod.build())
    print("  %-34s %6d B" % (mod.NAME + ".svg", os.path.getsize(out)))
    built.append(mod.NAME)
    n += 1
print("built %d" % n)

# A figure is set at \textwidth, which is 455.2pt in this report, and the text
# block is 657.9pt tall. Two things follow, and both are gates.
#
# Width. A canvas W wide prints an Spx label at S*TEXTWIDTH/W points. The
# figure is measured against 430pt rather than the true 455, so the number
# reported here is the pessimistic one. Body text is 12pt and a footnote 10pt;
# under 9pt a printed figure stops being readable, which is the whole of the
# supervisor's instruction of 25/11 about figures.
#
# Height. A figure is placed with [H], so it goes where the text puts it and
# cannot float away. A figure tall enough to need a page of its own therefore
# empties the page before it: the heading and its opening sentence are set,
# the figure will not fit under them, and the rest of that page stays blank.
# The cap below is what leaves room for a heading, a short paragraph and the
# caption on the same page, so that no figure can hollow out the page above
# it. A figure that will not fit under it is one to redraw or to split, not
# one to shrink on the page, because shrinking it on the page undoes the
# width gate above.
TEXTWIDTH = 430.0
TRUEWIDTH = 455.24
FLOOR = 9.0
HEIGHT_CAP = 520.0
bad, tall = [], []
for name in built:
    path = os.path.join(OUT, name + ".svg")
    body = io.open(path, encoding="utf-8").read()
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)', body)
    if not m:
        continue
    width, height = float(m.group(1)), float(m.group(2))
    sizes = [float(v) for v in re.findall(r"font-size:\s*([\d.]+)px", body)]
    used = set(re.findall(r'class="([a-z]+)"', body))
    decl = dict(re.findall(r"\.([a-z]+)\s*{[^}]*?font-size:\s*([\d.]+)px", body))
    for cls, size in decl.items():
        if cls in used:
            sizes.append(float(size))
    if not sizes:
        continue
    pt = min(sizes) * TEXTWIDTH / width
    tall_pt = height * TRUEWIDTH / width
    mark = "" if pt >= FLOOR else "  TOO SMALL"
    if tall_pt > HEIGHT_CAP:
        mark += "  TOO TALL"
    print("  %-34s %4.0f px wide, smallest text %4.1f pt, prints %3.0f pt tall%s"
          % (name, width, pt, tall_pt, mark))
    if pt < FLOOR:
        bad.append((name, pt))
    if tall_pt > HEIGHT_CAP:
        tall.append((name, tall_pt))

if bad:
    print("")
    print("%d figure(s) would print under %.0f pt:" % (len(bad), FLOOR))
    for name, pt in bad:
        print("  %-34s %.1f pt" % (name, pt))
if tall:
    print("")
    print("%d figure(s) would print over %.0f pt tall and empty the page "
          "above them:" % (len(tall), HEIGHT_CAP))
    for name, h in tall:
        print("  %-34s %.0f pt" % (name, h))
if bad or tall:
    sys.exit(1)
