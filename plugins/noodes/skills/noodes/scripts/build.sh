#!/usr/bin/env bash
# Compile BUILD_DIR/main.tex with tectonic and print a health report.
# usage: build.sh BUILD_DIR [--strict]
set -u
D="$1"; T="$(command -v tectonic || echo "$HOME/.local/bin/tectonic")"
cd "$D" || exit 2
"$T" --keep-logs main.tex > build.out 2>&1; RC=$?
if [ $RC -ne 0 ]; then echo "BUILD FAILED"; grep -n -A4 "^!\|error:" build.out | head -40; exit 1; fi
echo "built: $D/main.pdf ($(pdfinfo main.pdf 2>/dev/null | awk '/^Pages/{print $2}') pages)"
U=$(grep -c "undefined" main.log); echo "undefined refs/citations: $U"
python3 - <<'PY'
import re
for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\) (.*?lines? [\d-]+)", open("main.log", errors="ignore").read()):
    if float(m.group(1)) > 5: print("  overfull %6.1fpt  %s" % (float(m.group(1)), m.group(2)))
PY
