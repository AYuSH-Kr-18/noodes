<div align="center">

# noodes

**Interview-driven, phased LaTeX study-note PDF builder**

Turn your syllabus, lecture slides, textbooks, YouTube lectures, previous-year papers (PYQs), and assignments into one clickable, annotatable, exam-ready PDF.

[![Version](https://img.shields.io/badge/version-1.0.0-2C7A73?style=flat-square)](plugins/noodes/.claude-plugin/plugin.json)
[![Engine](https://img.shields.io/badge/LaTeX-Tectonic%20%2B%20TikZ-3E5C76?style=flat-square)](https://tectonic-typesetting.github.io/)
[![Python](https://img.shields.io/badge/Python-3.x-5E6B2F?style=flat-square)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20macOS-555555?style=flat-square)](#requirements--setup)

[Previews](#previews) · [Why noodes](#why-noodes) · [Workflow](#4-phase-workflow) · [Style System](#style--layout-system) · [Install](#installation) · [Architecture](#repository-structure)

</div>

---

## Previews

Every generated PDF pairs clean typography, colour-coded study boxes, redrawn TikZ vector diagrams, and clickable cross-references with optional annotation margins for tablets or printing.

<table>
  <tr>
    <td width="50%" align="center">
      <img src="assets/preview-unit-page.png" alt="Sample compiled module page with wide annotation margin, TikZ diagram, source error box, and PYQ model answer" width="100%"/>
      <br/>
      <sub><b>Wide Annotation Margin &amp; Study Boxes</b> — syllabus-ordered topic tags, lecture timestamps, source-exact definitions, redrawn TikZ diagrams, flagged source fixes, and mark-scaled PYQ answers.</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/preview-video-guide.png" alt="Clickable Video Guide table generated in lecture order with Skip markers for off-syllabus portions" width="100%"/>
      <br/>
      <sub><b>Clickable Video Guide</b> — lecture topics listed in watch order with page links, indented sub-topics, and <i>Skip</i> rows for off-syllabus segments.</sub>
    </td>
  </tr>
</table>

---

## Why `noodes`?

Most AI-generated study notes dump unverified summaries in arbitrary order, ignore diagram details, silently alter textbook definitions, or skip previous-year questions. `noodes` enforces strict academic guardrails across four human-approved checkpoints:

- **Asks instead of guessing** — batches ambiguities (topic scope, conflicting definitions, unreadable scans, missing mark weights) with recommended answers before writing notes.
- **Verbatim primary definitions** — pulls definitions word-for-word from your ranked main source (`defn`), visibly labels fallback sources (`defnx`), and tags author intuition with `(own)`.
- **Transparent source error fixing** — never corrects a wrong slide or typo silently; renders what the source says alongside the verified fix in a `srcfix` box and logs it in the phase report.
- **Vector TikZ diagrams, double-checked** — redraws every diagram in TikZ with full labels and values, then renders pages to PNG and inspects them twice to eliminate overlaps or margin overflows.
- **PYQs & assignments sized to marks** — includes exact verbatim paper/assignment prompts paired with full model answers (~1 page for 5 marks, 2+ pages with diagrams/tables for 9–12 marks) and a clickable **Question Index**.
- **Strict syllabus order & scope** — always outputs units `1 → N` in syllabus order; omits topics in neither the syllabus nor your main source (and marks them `Skip` in the Video Guide).
- **Privacy by default** — never places personal details (name, roll number, email, college ID) on the cover or pages unless explicitly requested.

---

## 4-Phase Workflow

`noodes` stops after every phase, summarizes what was done, and waits for your explicit approval before moving forward.

```mermaid
flowchart LR
    P1["Phase 1: Context"] -->|Approve| P2["Phase 2: Questions & Style"]
    P2 -->|Approve| P3["Phase 3: Generate Units"]
    P3 -->|Approve| P4["Phase 4: Review Loop"]
    P4 -->|Send screenshots or pages| P4
    P4 -->|Approved| Done(["Final Study Notes PDF"])
```

| Phase | What Happens | Gate / Output |
| :--- | :--- | :--- |
| **1. Context** | Checks dependencies via `setup.sh`, interviews you for course metadata, syllabus, ranked definition sources, mark schemes, and resources (local PDFs/slides/PPTX + YouTube URLs via `fetch_video.py`). Builds a full topic-to-source coverage matrix. | Writes `context.md` with coverage gaps, source errors, and open questions; **stops for approval**. |
| **2. Questions & Style** | Resolves all open questions in one batch. Compiles `style-samples.pdf` (16 single-page previews via `make_style_samples.py`) so you pick font, accent colour, box style, annotation layout, and extras visually. | Applies choices via `make_style.py` and presents unit/section/PYQ plan; **stops for approval**. |
| **3. Generate** | Writes `m1.tex … mN.tex` one unit at a time, compiles with `build.sh` (0 undefined refs, overfull check), renders figure pages with `render.py` for a **2-pass visual diagram check**, then generates Cover, Contents, Video Guide, and Question Index via `make_matter.py`. | Copies `main.pdf` to final path; reports page count, flagged errors, and web URLs; **stops for review**. |
| **4. Review Loop** | Send screenshots, page numbers, or figure captions (`Fig. u.n`). Fixes each target, scans neighbouring figures on the same page for the same issue, re-renders with a fresh prefix, and updates the PDF. | Repeats until you mark the PDF final. |

---

## Style & Layout System

In Phase 2, `make_style_samples.py` builds a sample PDF where every page isolates one visual variable (`F1`–`F5`, `C1`–`C5`, `B1`–`B2`, `L1`–`L4`), then `make_style.py` writes `style-opts.tex` and `style.tex`.

### Typography, Colours, Boxes & Layouts

| Category | Flag | Options |
| :--- | :--- | :--- |
| **Fonts (`F1`–`F5`)** | `--font` | `fira` *(default — Fira Sans + Fira Math)* · `source` *(Source Sans Pro)* · `charter` *(XCharter serif)* · `palatino` *(newpxtext + newpxmath)* · `lmodern` *(Latin Modern)* |
| **Accents (`C1`–`C5` + Hex)** | `--accent` | `teal` (`#2C7A73`, *default*) · `slate` (`#3E5C76`) · `maroon` (`#8C4A4A`) · `olive` (`#5E6B2F`) · `grey` (`#555555`) · or any 6-digit hex |
| **Box Styles (`B1`–`B2`)** | `--boxes` | `filled` *(soft tinted fills & framed boxes, default)* · `minimal` *(clean left accent rule)* |
| **Annotation Space (`L1`–`L4`)** | `--layout` | `wide` *(13 cm text + wide right margin, default for tablets)* · `outer` *(alternating wide outer margins for two-sided print)* · `standard` *(2.3 cm margins, fewest pages)* · `ruled` *(standard margins + 5 ruled note lines after each topic)* |
| **Optional Extras** | `matter.json` | Per-unit **Quick Revision** summary boxes · **Video Guide** timestamp table · **Question Index** *(all enabled by default)* |

<table>
  <tr>
    <td width="50%" align="center">
      <img src="assets/style-minimal.png" alt="Option B2 minimal box style with left rule only" width="100%"/>
      <br/>
      <sub><b>Option B2 — Minimal Boxes</b> (<code>--boxes minimal</code>): lightweight left rule styling for clean, ink-friendly reading.</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/style-ruled.png" alt="Option L4 standard margins with ruled notes area after every topic" width="100%"/>
      <br/>
      <sub><b>Option L4 — Ruled Notes Layout</b> (<code>--layout ruled</code>): full-width content with a 5-line handwritten notes block after each section.</sub>
    </td>
  </tr>
</table>

<details>
<summary><b>Included LaTeX Environments &amp; Macros</b> (defined in <code>template/preamble.tex</code>)</summary>

| Environment / Macro | Purpose |
| :--- | :--- |
| `\begin{defn}[: Title]` | Word-for-word definition from your designated primary source (`\SourceShort`). |
| `\begin{defnx}[Definition (src): Title]` | Visibly tagged definition from a secondary textbook or cited web source. |
| `\begin{keypt}[Title]` | Highlighted takeaway or exam tip box. |
| `\begin{srcfix} \srcsays … \correct … \end{srcfix}` | Transparently shows an error in slides/notes followed by the verified correction. |
| `\begin{pyq}{label}{Paper • Qn • Marks} … \tcblower \ans … \end{pyq}` | Verbatim PYQ prompt with dashed divider, mark-scaled model answer, and hyperref target for Question Index. |
| `\begin{asg}{label}{An • Qn} … \tcblower \ans … \end{asg}` | Assignment question and worked solution, indexed alongside PYQs. |
| `\begin{summary}[Quick revision]` | End-of-unit bullet summary box. |
| `\topictag{…} \vid{…}` &amp; `\srcnote{…}` | Topic coverage badge, right-aligned lecture timestamp, and inline source attribution (e.g., `(own)`). |
| `\figcap{Fig. u.n: …}` &amp; `\topicend` | Styled figure caption and optional ruled annotation block (`\topicend`). |

</details>

---

## Installation

### Option A — Plugin Marketplace

```text
/plugin marketplace add AYuSH-Kr-18/noodes
/plugin install noodes@noodes
```

Update anytime with:

```text
/plugin marketplace update noodes
```

**Usage:** Open your course folder and invoke `/noodes:noodes` (typing `/noodes` brings it up), or simply ask to build study notes from your syllabus and materials.

### Option B — Standalone `SKILL.md` Setup

Any AI coding agent that supports the `SKILL.md` skill format can use `noodes` directly:

```bash
git clone https://github.com/AYuSH-Kr-18/noodes.git
ln -s "$PWD/noodes/plugins/noodes/skills/noodes" ~/.agents/skills/noodes
```

*(Adjust the target skills directory for your agent if needed.)*

---

## Requirements & Setup

- **OS:** Linux or macOS
- **System tools:** `python3` and **poppler** (`pdftoppm`, `pdftotext`, `pdfunite`)
- **TeX engine:** **Tectonic** (XeTeX-based; downloads required LaTeX packages automatically on first compile)
- **Video lectures (optional):** **yt-dlp** (for downloading lecture metadata, chapters, and auto/manual subtitles)

On first run, `noodes` executes `scripts/setup.sh` to verify your toolchain. If `tectonic` or `yt-dlp` is missing, run:

```bash
bash plugins/noodes/skills/noodes/scripts/setup.sh --install
```

This safely installs **Tectonic** into `~/.local/bin` and **yt-dlp** into an isolated virtualenv at `~/.local/share/noodes/venv`. Install poppler via your OS package manager (`sudo pacman -S poppler`, `sudo apt install poppler-utils`, or `brew install poppler`).

---

## Repository Structure

<details>
<summary><b>Browse files in <code>noodes</code></b></summary>

```text
noodes/
├── .claude-plugin/
│   └── marketplace.json                        # Plugin marketplace manifest
├── assets/                                     # README preview renders
├── plugins/noodes/
│   ├── .claude-plugin/plugin.json              # Plugin metadata (v1.0.0)
│   └── skills/noodes/
│       ├── SKILL.md                            # 4-phase workflow instructions & guardrails
│       ├── references/
│       │   ├── context-template.md             # Phase 1 context.md matrix & tracking schema
│       │   ├── diagram-checklist.md            # Two-pass TikZ redraw & PNG verification checklist
│       │   └── latex-pitfalls.md               # Tectonic, XeTeX, font & TikZ troubleshooting notes
│       ├── scripts/
│       │   ├── setup.sh                        # Dependency checker & safe installer (Tectonic + yt-dlp)
│       │   ├── fetch_video.py                  # YouTube metadata, chapters & per-minute transcript fetcher
│       │   ├── make_style_samples.py           # Generates 16-page style-samples.pdf + PNG previews
│       │   ├── make_style.py                   # Writes style-opts.tex & style.tex from chosen flags
│       │   ├── make_matter.py                  # Builds front.tex (cover/TOC/Video Guide) & back.tex (Question Index)
│       │   ├── build.sh                        # Compiles main.tex via Tectonic; checks refs & overfull hboxes
│       │   ├── render.py                       # Renders target PDF pages or figure matches to PNG
│       │   └── repfig.py                       # Helper to swap a TikZ figure block by caption
│       └── template/
│           ├── main.tex                        # Top-level LaTeX report entry point
│           └── preamble.tex                    # Study boxes, typography, headers, TikZ styles & macros
└── README.md
```

</details>
