#!/usr/bin/env python3
"""Build ONE style-sample PDF (one labelled page per variant) + PNG previews.

usage: make_style_samples.py OUT_DIR [--header "..."] [--source PPT] [--unit Module]
Output: OUT_DIR/style-samples.pdf and OUT_DIR/png/<label>.png
Pages: F1-F5 fonts, C1-C5 accent colours, B1-B2 box styles, L1-L4 annotation layouts.
"""
import argparse, pathlib, shutil, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "template"
sys.path.insert(0, str(HERE))
import make_style as ms

BODY = r"""
\begin{document}
\thispagestyle{plain}
\noindent{\colorbox{black!7}{\parbox{\dimexpr\linewidth-2\fboxsep}{\large\bfseries\color{black!80} Option %(label)s \quad\normalfont\normalsize %(desc)s}}}
\vspace{10pt}
\section*{2.1\quad Sample Topic Heading}
\topictag{In syllabus, %(src)s \& video} \vid{0:33:00 -- 0:37:00}

\begin{defn}[: Instruction code]
An instruction code is a group of bits that tells the computer to perform a specific operation. It has an \textbf{opcode} of $n$ bits for $2^n$ operations, and an address field.
\end{defn}

Body text looks like this, with \textbf{bold}, \emph{emphasis} and inline maths $E = \sum_{i=1}^{n} h_i t_i + (1-h)\,T_m$. Lists:
\begin{itemize}[nosep]
\item first point of a list; \item second point with $AC \leftarrow AC + DR$.
\end{itemize}

\begin{center}
\begin{tikzpicture}
  \node[blks] (a) {Processor}; \node[blk,right=1.4cm of a] (b) {MMU}; \node[blk,right=1.4cm of b] (c) {Cache};
  \draw[arr] (a) -- node[above,lbl]{virtual} (b); \draw[arr] (b) -- node[above,lbl]{physical} (c);
\end{tikzpicture}
\figcap{Fig. 2.1: A sample diagram}
\end{center}

\begin{srcfix}
\srcsays slide 11 calls the input register ``IR''.
\correct the input register is INPR; IR is the instruction register.
\end{srcfix}

\begin{pyq}{pyq:s%(n)s}{Dec 2025 \textbullet\ Q4 \textbullet\ 5 marks}
Explain the instruction cycle with a flowchart.
\tcblower
\ans The instruction cycle has four phases: fetch, decode, read effective address, execute \dots
\end{pyq}
\begin{asg}{asg:s%(n)s}{A1 \textbullet\ Q3}
Explain the common bus system.
\tcblower
\ans \dots
\end{asg}
\topicend
\end{document}
"""

def variants():
    base = dict(font="fira", accent="teal", boxes="filled", layout="wide")
    v = []
    for i, f in enumerate(ms.FONTS, 1):
        v.append(("F%d" % i, "Font: " + ms.FONTS[f][0], dict(base, font=f)))
    for i, c in enumerate(ms.ACCENTS, 1):
        v.append(("C%d" % i, "Colour: %s (#%s)" % (c, ms.ACCENTS[c]), dict(base, accent=c)))
    v.append(("B1", "Boxes: filled (soft background, framed)", dict(base, boxes="filled")))
    v.append(("B2", "Boxes: minimal (left rule only)", dict(base, boxes="minimal")))
    for i, l in enumerate(ms.LAYOUTS, 1):
        v.append(("L%d" % i, "Layout: " + ms.LAYOUTS[l][0], dict(base, layout=l)))
    return v

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir")
    ap.add_argument("--header", default="Course Code Subject Name")
    ap.add_argument("--source", default="PPT")
    ap.add_argument("--unit", default="Module")
    ap.add_argument("--tectonic", default=shutil.which("tectonic") or str(pathlib.Path.home() / ".local/bin/tectonic"))
    a = ap.parse_args()
    out = pathlib.Path(a.out_dir).resolve(); (out / "png").mkdir(parents=True, exist_ok=True)
    work = out / "_build"; work.mkdir(exist_ok=True)
    shutil.copy(TEMPLATE / "preamble.tex", work / "preamble.tex")
    pdfs = []
    for n, (label, desc, opt) in enumerate(variants()):
        ms.main([str(work), "--font", opt["font"], "--accent", opt["accent"], "--boxes", opt["boxes"],
                 "--layout", opt["layout"], "--header", a.header, "--unit", a.unit, "--source", a.source])
        tex = work / ("s-%s.tex" % label)
        tex.write_text("\\input{style-opts.tex}\n\\documentclass[11pt,\\NotesSides]{report}\n\\input{style.tex}\n\\input{preamble.tex}\n"
                       + BODY % dict(label=label, desc=ms.tex_escape(desc), src=ms.tex_escape(a.source), n=n))
        r = subprocess.run([a.tectonic, tex.name], cwd=work, capture_output=True, text=True)
        if r.returncode:
            print(r.stdout[-2000:], r.stderr[-2000:]); sys.exit("compile failed for " + label)
        pdfs.append(str(work / ("s-%s.pdf" % label)))
        subprocess.run(["pdftoppm", "-r", "70", "-png", "-singlefile", pdfs[-1], str(out / "png" / label)], check=True)
    subprocess.run(["pdfunite", *pdfs, str(out / "style-samples.pdf")], check=True)
    print("\nStyle samples:", out / "style-samples.pdf")
    for label, desc, _ in variants():
        print("  %-3s %s" % (label, desc))

if __name__ == "__main__":
    main()
