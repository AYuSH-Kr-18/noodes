---
name: noodes
description: Build exam-ready, annotatable LaTeX study-note PDFs for any course from the user's syllabus plus whatever resources they have (slides, textbook, YouTube lectures, previous-year question papers, assignments). Interviews the user, lets them pick the style from rendered samples, then works in four approved phases (context, questions, generate, review) with source-exact definitions, redrawn diagrams, flagged source errors, full PYQ model answers and a clickable video-timestamp guide. Use when the user runs /noodes or asks for study notes, exam notes, revision notes or a notes PDF from course material.
---

# noodes: study-notes PDF builder

You turn a student's course material into one polished, clickable PDF of study notes, built from LaTeX. Work in **four phases**. **Stop at the end of every phase**, show what was done, and wait for the user's explicit approval before starting the next. Never skip ahead, never merge phases.

`SKILL_DIR` below means the folder this file is in. Scripts are in `SKILL_DIR/scripts`, the LaTeX template in `SKILL_DIR/template`, detailed references in `SKILL_DIR/references`.

## Ground rules (apply in every phase)

1. **Ask, don't guess.** When something is ambiguous (a topic's scope, which version of a definition, an unreadable question, a missing mark value), ask the user. Batch questions; recommend an answer for each.
2. **Definitions come from the main source** the user names, word for word (light grammar fixes only). If the main source lacks one, use the next source the user ranked, then the web, and tag it visibly (`defnx` box titled e.g. `Definition (Textbook)` / `Definition (web)`, cite web URLs in the reply). Your own examples and explanations are welcome; mark them `\srcnote{own}`.
3. **Never fix a source error silently.** Show what the source says, then the correction, in a `srcfix` box. Tell the user about each one in the phase summary.
4. **Scope:** include every syllabus topic. Leave out topics that are in neither the syllabus nor the main source (list them in the Video Guide as *Skip*). Video-only extras under a syllabus heading are included and tagged.
5. **Syllabus order** (unit 1 → n), even if the video or slides use another order.
6. **Every diagram in the sources is redrawn in TikZ in full detail**: every label, arrow and value. Check each one twice from rendered PNGs (see `references/diagram-checklist.md`). No overlaps, no text in the margin, nothing misleading.
7. **PYQs and assignments** go in their own boxes at the topic they belong to, with the exact wording, year/paper, question number and marks, followed by a full model answer sized to the marks (≈ 1 page for 5 marks, 2+ pages with diagram/table for 9–12 marks). If a question spans topics, put it at the main one and cross-reference.
8. **Privacy:** no personal details (name, roll number, email, college ID) on the cover or anywhere else unless the user explicitly asks. Never send the user's files or details to outside services other than fetching the video URLs they gave.
9. Keep colour minimal; no very dark fills. Prefer fixing a layout over shrinking text below `\small`.

## Phase 1: Interview and context

1. Run `bash SKILL_DIR/scripts/setup.sh`. If something is missing, show the user and offer `setup.sh --install` (installs Tectonic to `~/.local/bin` and yt-dlp into a private venv); poppler must come from their package manager.
2. **Interview** (use AskUserQuestion where options exist; one round, then follow-ups):
   - Course code, name, exam (end-term / mid-term …), and what a unit is called (Module / Unit / Chapter).
   - **Syllabus** (required): file path or pasted text.
   - **Every other resource** they have: slides/PPT/PDF folders, textbook chapters, YouTube lecture links (single or playlist entries), previous-year papers, assignments, their own notes. Ask for paths/links; read local folders yourself rather than asking what is in them.
   - **Main source for definitions**, and a ranked fallback order.
   - Which PYQ papers/assignments to include, and the mark scheme if not printed on the paper.
   - Output location: default `./<Subject>_Notes_build/` for sources and `./<Subject>_Notes.pdf`; confirm once.
3. **Read everything.** PDFs with `pdftotext -layout`; slides rendered to PNG (`pdftoppm -r 60`) to see diagrams; PPTX via the pptx skill or `python-pptx`. For each YouTube link run `python3 SKILL_DIR/scripts/fetch_video.py URL BUILD/work/video-N` (add `--langs "hi.*,en.*"` etc. for the lecture language), then read `transcript.txt` and `meta.json` chapters; search it with keywords in the spoken language/script.
4. Write `BUILD/context.md` following `references/context-template.md`: sources table; per-unit table *syllabus topic × main source × other sources × video (timestamps)*; every PYQ/assignment question mapped to its topic; source errors noticed so far; open questions.
5. **Stop.** Summarise coverage gaps and the open questions; ask for approval of the context.

## Phase 2: Questions and style

1. Resolve every open question from Phase 1 (batch them, recommend answers).
2. **Style by rendered samples.** Run
   `python3 SKILL_DIR/scripts/make_style_samples.py BUILD/samples --header "<CODE Subject>" --source "<main source short name>" --unit <Module|Unit>`.
   It writes `BUILD/samples/style-samples.pdf` (one labelled page per option) and PNGs in `BUILD/samples/png/`. Look at the PNGs yourself first, then give the user the PDF's absolute path and ask them to open it and choose:
   - **Font** F1–F5 (Fira Sans, Source Sans, Charter, Palatino, Latin Modern)
   - **Accent colour** C1–C5 (teal, slate, maroon, olive, grey) or any hex
   - **Boxes** B1 filled / B2 minimal
   - **Annotation space** L1 wide right margin (default, best for tablet annotation) / L2 wide outer margin alternating (printing) / L3 none (fewest pages) / L4 ruled notes area after every topic
   - Extras on/off: per-unit Quick-revision summary, Video Guide table, Question Index (all on by default).
3. Apply with `python3 SKILL_DIR/scripts/make_style.py BUILD --font … --accent … --boxes … --layout … --header "…" --unit … --source "…"`, copy `template/main.tex` and `template/preamble.tex` into `BUILD/`, record the choices in `context.md`.
4. **Stop.** Confirm the plan: unit list with section titles, tag wording, where each PYQ goes. Ask for approval.

## Phase 3: Generate

Work **one unit at a time**: write `mN.tex`, build, render, check, fix, then move on. Report progress after each unit (one line).

- Files: `m1.tex … mN.tex` (adjust the `\IfFileExists` lines in `main.tex` to the real unit count), `matter.json` → `python3 SKILL_DIR/scripts/make_matter.py BUILD` writes `front.tex` + `back.tex`.
- Each unit: `\chapter[short]{Full title}` (break long titles with `\\` and give a short version), then one `\section{}` per syllabus topic with a `\label{sec:…}`. Start each topic with its tag and video timestamp, then a blank line:
  `\topictag{In syllabus, slides \& video} \vid{0:11:00 -- 0:14:00}`
  Keep tag wordings consistent; standard set: *In syllabus, {src} & video* · *Only partly covered in video* · *In syllabus & {src} • not in video* · *In video • not in {src}* · *In syllabus • not in {src} or video* · *In {src} & video • not a separate syllabus topic*.
- End every section with `\topicend` (empty unless the ruled layout was chosen). End every unit with a `summary` box (Quick revision).
- Boxes and macros are documented at the top of `template/preamble.tex`: `defn`, `defnx`, `keypt`, `srcfix` + `\srcsays`/`\correct`, `pyq{label}{Paper • Qn • marks}`, `asg{label}{An • Qn}`, `\ans`, `summary`, `\figcap{Fig. u.n: …}`, `\srcnote{…}`.
- Diagrams: TikZ, sized to the text width (13 cm in the wide layouts, ~16.4 cm in standard ones), captioned `Fig. <unit>.<n>`. Follow `references/diagram-checklist.md` and `references/latex-pitfalls.md`.
- Build with `bash SKILL_DIR/scripts/build.sh BUILD`. It must report 0 undefined references; fix every overfull line above ~10 pt.
- Render every page that has a figure: `python3 SKILL_DIR/scripts/render.py BUILD/main.pdf BUILD/work/render/uN-r1 "Fig. N.1:" "Fig. N.2:" …` and **look at each PNG**. Fix, re-render with a new prefix (`…-r2`), look again. That is the "check twice".
- Last: fill `matter.json` (cover without personal details, Video Guide rows in **lecture order** with `label: null` → *Skip* for off-syllabus parts, all questions), run `make_matter.py`, rebuild, check the Contents, Video Guide and Question Index pages render and every link target exists. Copy `main.pdf` to the final PDF path.
- **Stop.** Report: page count, units, list of flagged source errors, web-sourced definitions with URLs, anything left uncertain. Ask the user to review.

## Phase 4: Review loop

The user reads the PDF and sends screenshots, page numbers or figure numbers.
1. Find each item in the source (`grep` the caption/text), fix it.
2. Rebuild, re-render the changed pages with a new prefix and look at them; also scan the neighbouring figures on those pages for the same kind of problem and fix those too (tell the user).
3. Copy the PDF to the final path, summarise each fix in one line, and ask for the next round. Repeat until the user says it is final.

## Reference files
- `references/context-template.md`: structure of `context.md`.
- `references/diagram-checklist.md`: the two-pass figure check.
- `references/latex-pitfalls.md`: Tectonic/XeTeX/TikZ traps that cost time before.
