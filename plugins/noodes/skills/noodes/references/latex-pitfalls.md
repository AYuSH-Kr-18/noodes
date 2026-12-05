# LaTeX / Tectonic pitfalls (learned the hard way)

## Toolchain
- Compile with Tectonic (XeTeX): `scripts/build.sh BUILD` (runs `tectonic --keep-logs main.tex`; reruns for references are automatic). First run downloads packages, so it needs internet.
- `main.tex` reads `style-opts.tex` before `\documentclass` and `style.tex` after it; both come from `make_style.py`. Regenerate them instead of editing by hand.

## Fonts
- Fira Math (font F1) lacks `\vdots`, `\checkmark`, `\triangle`. Use `\dots`, `\checkmarktext`, or draw with TikZ. Check the log for "Missing character" warnings after every unit: `grep "Missing character" main.log`.
- Other fonts use `mathastext` or their own math; keep maths simple (no exotic symbols) and grep the log the same way.

## TikZ
- Node names must not contain a dot: `i2.8` is read as node `i2` + anchor `8`. Use `[count=\n]` in `\foreach` for names.
- Don't put `\ifnum` inside option values (e.g. `fill=...`); pass the value in the `\foreach` list (`\foreach \x/\c in {0/white,1/softbg}`).
- `pgfmath` cannot compare strings; precompute in the foreach list.
- Rotated nodes rotate their anchors too (`north` of a `rotate=90` node points left).
- `\newcommand` inside a tikzpicture is fine, but don't redefine a name that already exists.
- Replace a whole figure with `scripts/repfig.py`: `repfig(text, "Fig. 2.9:", new_tikz)` swaps the tikzpicture just before that caption.

## Text and layout
- Text width is 13 cm in the wide-margin layouts: a render that looks fine can still poke into the margin, so trust `build.sh`'s overfull list.
- Leave a blank line after the tag line (`\topictag{…} \vid{…}`), otherwise the next paragraph joins it.
- Long chapter titles: `\chapter[Short title]{Long\\title}`.
- Tables: use `tabularx` with `X` columns, or `p{}` widths that add up to less than `\linewidth`. Long tables use `longtable`.
- `\label` right after `\section{…}`; PYQ/assignment labels are the first argument of the box (`pyq:25q4`, `asg:a1q3`).

## Shell
- zsh's `echo` interprets `\n`, `\c`, so it corrupts LaTeX. Write files with Python, heredocs (`<<'EOF'`) or the Write/Edit tools.
- Never `rm` render folders in bulk; render to a new prefix each round instead.
