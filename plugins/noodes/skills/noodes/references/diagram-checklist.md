# Diagram checklist: redraw, then check twice

Every diagram in the main source (and any diagram the video draws for a syllabus topic) is redrawn in TikZ. Screenshots or pasted images are not a substitute.

## While drawing
- Open the source slide as a PNG and copy **every** element: boxes, labels, arrows and their directions, bit numbers, values, select lines, legends.
- Use the shared styles from the preamble: `blk`, `blks`, `reg`, `arr`, `darr`, `ctl`, `dec`, `term`, `lbl`, `cell`.
- Use absolute coordinates (`x=1cm,y=1cm`) for anything with more than ~5 nodes; it is easier to fix spacing later.
- Give a label space that fits its **longest** text. A label between two boxes needs gap ≥ label width + 0.3 cm, otherwise split it over two lines (`align=center`, `virtual\\address`).
- Labels under narrow fields (bit-field diagrams) go on two lines or the field gets wider; never let neighbouring labels touch.
- Flowcharts with columns of unequal height: give the widest box a fixed `minimum width` and wrap long text over lines; leave ≥ 0.35 cm vertical gap so arrows are visible.
- Arrows must start and end on box edges and enter boxes perpendicular to the edge (use `|-` / `-|` plus a short final segment, e.g. `|- ($(b.north)+(0,0.45)$) -- (b.north)`).
- Width limit: 13 cm (wide layouts) or ~16.4 cm (standard). Check `build.sh` overfull output after every figure.
- Caption every figure right after the picture: `\figcap{Fig. u.n: …}`.

## Pass 1 (right after building the unit)
Render the page (`render.py … "Fig. u.n:"`), open the PNG and check:
1. Text overlapping text, lines or box borders (labels sitting on arrows count).
2. Boxes overlapping or touching other boxes.
3. Arrowheads: right direction, visible, not hidden under a box, entering at a sensible point.
4. Anything running into the margin or off the page.
5. Faithfulness: compare side by side with the source slide; every label present and correct. A source mistake goes in a `srcfix` box, the figure shows the corrected version.
6. Readability at tablet size: nothing smaller than `\scriptsize`.

## Pass 2 (after fixes)
Render again with a **new file prefix**, re-check items 1–6 on the fixed figure **and on every other figure on the same page** (fixes shift things). Only then mark the figure done.

## Common fixes
| Problem | Fix |
|---|---|
| Edge label overlaps boxes | widen the gap, or 2-line label with `align=center` |
| Field label collides with neighbour | widen the field, 2-line label |
| Tall box collides with the column next to it | wrap text, fixed `minimum width`, move it down |
| Diagonal arrows crossing a header | start arrows at the table's right edge, aim inside the target box |
| Text in margin | reduce `x` spacing, `font=\footnotesize` for labels, or `\resizebox{\linewidth}{!}{…}` as a last resort |
