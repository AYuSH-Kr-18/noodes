#!/usr/bin/env bash
# noodes toolchain check / install (Linux & macOS). Safe to re-run.
set -u
ok(){ printf '  [ok] %s\n' "$1"; }; miss(){ printf '  [missing] %s\n' "$1"; MISSING=1; }
MISSING=0
echo "noodes setup:"
TECTONIC="$(command -v tectonic || true)"; [ -z "$TECTONIC" ] && [ -x "$HOME/.local/bin/tectonic" ] && TECTONIC="$HOME/.local/bin/tectonic"
if [ -n "$TECTONIC" ]; then ok "tectonic ($TECTONIC)"
elif [ "${1:-}" = "--install" ]; then
  mkdir -p "$HOME/.local/bin" && cd "$HOME/.local/bin" && curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh && ok "tectonic installed to ~/.local/bin" || miss "tectonic (install failed)"
else miss "tectonic  -> run: setup.sh --install"; fi
for t in pdftoppm pdftotext pdfunite; do command -v $t >/dev/null && ok "$t" || miss "$t (install poppler: 'sudo pacman -S poppler' / 'sudo apt install poppler-utils' / 'brew install poppler')"; done
command -v python3 >/dev/null && ok "python3" || miss "python3"
VENV="$HOME/.local/share/noodes/venv"
if [ -x "$VENV/bin/yt-dlp" ]; then ok "yt-dlp ($VENV)"
elif [ "${1:-}" = "--install" ]; then
  python3 -m venv "$VENV" && "$VENV/bin/pip" -q install -U yt-dlp && ok "yt-dlp installed in $VENV" || miss "yt-dlp (venv install failed)"
else miss "yt-dlp (only needed for YouTube inputs) -> run: setup.sh --install"; fi
exit $MISSING
