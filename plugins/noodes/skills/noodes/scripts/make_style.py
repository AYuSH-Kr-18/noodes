#!/usr/bin/env python3
"""Write style-opts.tex + style.tex for a noodes build folder.

usage: make_style.py BUILD_DIR --font fira --accent teal --boxes filled --layout wide \
         --header "BCS 503 Computer Architecture" --unit Module --source PPT
"""
import argparse, pathlib, re, sys

FONTS = {
 "fira": ("Fira Sans (sans-serif) + Fira Math", r"""\usepackage{amsmath}
\usepackage[sfdefault,lining]{FiraSans}
\usepackage{unicode-math}
\setmathfont{FiraMath-Regular.otf}
\setmathrm{FiraSans}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold,ItalicFont=*-Italic]
\setmathsf{FiraSans}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-SemiBold,ItalicFont=*-Italic]
\setmonofont{FiraMono}[Extension=.otf,UprightFont=*-Regular,BoldFont=*-Bold,Scale=0.92]
% Fira Math has no \vdots, \checkmark, \triangle: use \dots, \checkmarktext, TikZ."""),
 "source": ("Source Sans Pro (sans-serif)", r"""\usepackage{amsmath,amssymb}
\usepackage[default]{sourcesanspro}
\usepackage[italic]{mathastext}"""),
 "charter": ("Charter (serif)", r"""\usepackage{amsmath,amssymb}
\usepackage[osf=false]{XCharter}
\usepackage[italic]{mathastext}"""),
 "palatino": ("Palatino (serif)", r"""\usepackage{amsmath}
\usepackage{newpxtext,newpxmath}"""),
 "lmodern": ("Latin Modern (classic LaTeX serif)", r"""\usepackage{amsmath,amssymb}
\usepackage{lmodern}"""),
}
ACCENTS = {"teal": "2C7A73", "slate": "3E5C76", "maroon": "8C4A4A", "olive": "5E6B2F", "grey": "555555"}
WIDE = r"""\usepackage[a4paper,%s=1.8cm,%s=6.2cm,top=2.2cm,bottom=2.2cm,
  marginparwidth=4.8cm,marginparsep=0.5cm,headsep=0.7cm]{geometry}
\newcommand{\NotesHeadOffset}{\fancyhfoffset[RO,LE]{\dimexpr\marginparwidth+\marginparsep\relax}}"""
STD = r"""\usepackage[a4paper,left=2.3cm,right=2.3cm,top=2.2cm,bottom=2.2cm,headsep=0.7cm]{geometry}
\newcommand{\NotesHeadOffset}{}"""
LAYOUTS = {  # name: (description, class sides, geometry, ruled)
 "wide":     ("Wide right margin for annotation (13 cm text)", "oneside", WIDE % ("left", "right"), False),
 "outer":    ("Wide outer margin, alternating sides (for printing)", "twoside,openany", WIDE % ("inner", "outer"), False),
 "standard": ("Standard margins, no extra space (fewer pages)", "oneside", STD, False),
 "ruled":    ("Standard margins + ruled notes area after every topic", "oneside", STD, True),
}

def tex_escape(s):
    return re.sub(r"([&%$#_{}])", r"\\\1", s)

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("build_dir")
    ap.add_argument("--font", default="fira", choices=FONTS)
    ap.add_argument("--accent", default="teal", help="name (%s) or 6-digit hex" % ", ".join(ACCENTS))
    ap.add_argument("--boxes", default="filled", choices=["filled", "minimal"])
    ap.add_argument("--layout", default="wide", choices=LAYOUTS)
    ap.add_argument("--header", default="Study Notes", help="running header text, e.g. course code + name")
    ap.add_argument("--unit", default="Module", help="Module / Unit / Chapter")
    ap.add_argument("--source", default="PPT", help="short name of the main definitions source, e.g. PPT, Slides, Textbook")
    a = ap.parse_args(argv)
    hexv = ACCENTS.get(a.accent.lower(), a.accent.lstrip("#"))
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", hexv):
        sys.exit("accent must be one of %s or a hex colour" % list(ACCENTS))
    d = pathlib.Path(a.build_dir); d.mkdir(parents=True, exist_ok=True)
    desc, sides, geom, ruled = LAYOUTS[a.layout]
    (d / "style-opts.tex").write_text("\\def\\NotesSides{%s}\n" % sides)
    (d / "style.tex").write_text("\n".join([
        "%% noodes style: font=%s accent=%s boxes=%s layout=%s" % (a.font, hexv, a.boxes, a.layout),
        "% Regenerate with make_style.py rather than editing by hand.",
        geom, FONTS[a.font][1],
        "\\usepackage{xcolor}\\definecolor{accent}{HTML}{%s}" % hexv.upper(),
        "\\newif\\ifNotesRuled\\NotesRuled%s" % ("true" if ruled else "false"),
        "\\newif\\ifNotesMinimalBoxes\\NotesMinimalBoxes%s" % ("true" if a.boxes == "minimal" else "false"),
        "\\newcommand{\\NotesHeader}{%s}" % tex_escape(a.header),
        "\\newcommand{\\UnitName}{%s}" % tex_escape(a.unit),
        "\\newcommand{\\SourceShort}{%s}" % tex_escape(a.source),
        ""]))
    print("wrote", d / "style.tex", "|", FONTS[a.font][0], "| #" + hexv, "|", a.boxes, "|", desc)

if __name__ == "__main__":
    main()
