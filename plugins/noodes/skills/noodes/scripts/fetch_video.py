#!/usr/bin/env python3
"""Fetch a YouTube lecture's metadata + subtitles and condense them per minute.

usage: fetch_video.py URL OUT_DIR [--langs "en.*,hi.*"]
Writes OUT_DIR/meta.json (title, channel, duration, chapters, url) and
OUT_DIR/transcript.txt  lines like  "[1:17] text spoken in that minute".
Auto-generated captions are used when no manual ones exist. Timestamps are +-1 min.
"""
import argparse, glob, json, os, pathlib, re, subprocess, sys
YTDLP = os.path.expanduser("~/.local/share/noodes/venv/bin/yt-dlp")

def hms(sec):
    sec = int(sec); return "%d:%02d:%02d" % (sec // 3600, sec // 60 % 60, sec % 60)

def condense(vtt):
    per = {}
    t = 0
    for ln in open(vtt, encoding="utf8").read().split("\n"):
        m = re.match(r"(\d+):(\d+):(\d+)\.\d+ -->", ln) or re.match(r"(\d+):(\d+)\.\d+ -->", ln)
        if m:
            g = [int(x) for x in m.groups()]; t = g[0] * 3600 + g[1] * 60 + g[2] if len(g) == 3 else g[0] * 60 + g[1]
            continue
        if not ln.strip() or ln.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")) or "-->" in ln:
            continue
        txt = re.sub(r"<[^>]+>", "", ln).strip()
        if not txt:
            continue
        lst = per.setdefault(t // 60, [])
        if txt not in lst and not any(txt in x for x in lst[-3:]):
            lst.append(txt)
    return "\n".join("[%d:%02d] %s" % (k // 60, k % 60, " ".join(v)) for k, v in sorted(per.items()))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url"); ap.add_argument("out_dir")
    ap.add_argument("--langs", default="en.*,hi.*", help="subtitle language patterns, first match wins")
    a = ap.parse_args()
    if not os.path.exists(YTDLP):
        sys.exit("yt-dlp missing: run scripts/setup.sh --install")
    out = pathlib.Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    info = json.loads(subprocess.run([YTDLP, "-J", "--no-warnings", a.url], capture_output=True, text=True, check=True).stdout)
    meta = dict(title=info.get("title"), channel=info.get("channel") or info.get("uploader"), url=a.url,
                duration=hms(info.get("duration") or 0),
                chapters=[dict(start=hms(c["start_time"]), title=c["title"]) for c in (info.get("chapters") or [])])
    (out / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False))
    for lang in a.langs.split(","):
        subprocess.run([YTDLP, "--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs", lang,
                        "--sub-format", "vtt", "-o", str(out / "subs"), a.url], capture_output=True, text=True)
        vtts = sorted(glob.glob(str(out / "subs*.vtt")))
        if vtts:
            break
    if not vtts:
        sys.exit("No subtitles found (tried %s). Ask the user for a transcript or another video." % a.langs)
    (out / "transcript.txt").write_text(condense(vtts[0]), encoding="utf8")
    print(json.dumps(meta, indent=1, ensure_ascii=False))
    print("transcript:", out / "transcript.txt", "(from %s)" % os.path.basename(vtts[0]))

if __name__ == "__main__":
    main()
