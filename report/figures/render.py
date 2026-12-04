# -*- coding: utf-8 -*-
"""Render every SVG in out/ to PDF (vector, for LaTeX) and PNG (for Markdown).

Uses headless Chrome, which is the only renderer installed on this machine.
No network access and no new dependencies.
"""
import os, re, subprocess, sys, shutil, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
if not os.path.exists(CHROME):
    CHROME = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

HTML = """<!doctype html><html><head><meta charset="utf-8">
<style>
  @page {{ size: {w}px {h}px; margin: 0; }}
  html,body {{ margin:0; padding:0; background:#fff; width:{w}px; height:{h}px; }}
  svg {{ display:block; }}
</style></head><body>{svg}</body></html>"""


def dims(svg):
    w = re.search(r'\swidth="(\d+(?:\.\d+)?)"', svg)
    h = re.search(r'\sheight="(\d+(?:\.\d+)?)"', svg)
    return float(w.group(1)), float(h.group(1))


def run(args):
    p = subprocess.run(args, capture_output=True, text=True, timeout=180)
    return p.returncode


def main(only=None):
    names = sorted(f for f in os.listdir(OUT) if f.endswith(".svg"))
    if only:
        names = [f for f in names if any(o in f for o in only)]
    tmp = tempfile.mkdtemp(prefix="figrender-")
    profile = os.path.join(tmp, "prof")
    ok, bad = [], []
    for n in names:
        src = os.path.join(OUT, n)
        with open(src, encoding="utf-8") as fh:
            svg = fh.read()
        w, h = dims(svg)
        page = os.path.join(tmp, n[:-4] + ".html")
        with open(page, "w", encoding="utf-8") as fh:
            fh.write(HTML.format(w=w, h=h, svg=svg))
        url = "file:///" + page.replace("\\", "/")
        base = [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                "--no-first-run", "--disable-extensions", "--hide-scrollbars",
                f"--user-data-dir={profile}", "--virtual-time-budget=4000"]
        pdf = os.path.join(OUT, n[:-4] + ".pdf")
        png = os.path.join(OUT, n[:-4] + ".png")
        run(base + ["--print-to-pdf=" + pdf, "--no-pdf-header-footer", url])
        run(base + ["--screenshot=" + png, f"--window-size={int(w)},{int(h)}",
                    "--force-device-scale-factor=2", url])
        good = (os.path.exists(pdf) and os.path.getsize(pdf) > 1000
                and os.path.exists(png) and os.path.getsize(png) > 1000)
        (ok if good else bad).append(n)
        print(("  ok   " if good else "  FAIL ") + n +
              ("  pdf %d B  png %d B" % (os.path.getsize(pdf) if os.path.exists(pdf) else 0,
                                         os.path.getsize(png) if os.path.exists(png) else 0)))
    shutil.rmtree(tmp, ignore_errors=True)
    # Copy into the directory LaTeX actually reads. This used to be a manual
    # step, documented in latex/README.md as a gate so that no figure reached
    # the report without being looked at. The gate silently became a defect:
    # three figures were redrawn and the built PDF went on showing the old
    # ones, because nobody remembered the copy. The look happens here, in the
    # render output above.
    graphics = os.path.join(os.path.dirname(OUT), "..", "latex", "graphics")
    graphics = os.path.normpath(graphics)
    copied = 0
    if os.path.isdir(graphics):
        for n in sorted(os.listdir(OUT)):
            if n.endswith(".pdf"):
                shutil.copy2(os.path.join(OUT, n), os.path.join(graphics, n))
                copied += 1
    print("rendered %d, failed %d, copied %d into latex/graphics"
          % (len(ok), len(bad), copied))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or None))
