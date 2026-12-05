#!/usr/bin/env python3
"""Render PDF pages to PNG for visual checking.

usage: render.py PDF OUT_PREFIX  PAGE|"Fig. 2.1:"|"text" ...  [--dpi 110]
Each target is a page number or a text snippet (the first page containing it).
Prints the PNG path for every target; always use a NEW out prefix per round so old renders never mask new ones.
"""
import argparse, subprocess, sys
ap = argparse.ArgumentParser()
ap.add_argument("pdf"); ap.add_argument("prefix"); ap.add_argument("targets", nargs="+"); ap.add_argument("--dpi", default="110")
a = ap.parse_args()
pages = subprocess.run(["pdftotext", "-layout", a.pdf, "-"], capture_output=True, text=True, check=True).stdout.split("\f")
for t in a.targets:
    if t.isdigit():
        p = int(t)
    else:
        hits = [i + 1 for i, x in enumerate(pages) if t in x]
        if not hits:
            print("NOT FOUND:", t); continue
        p = hits[0]
    out = "%s-p%03d" % (a.prefix, p)
    subprocess.run(["pdftoppm", "-r", a.dpi, "-png", "-singlefile", "-f", str(p), "-l", str(p), a.pdf, out], check=True)
    print("%s -> %s.png" % (t, out))
