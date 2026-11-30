#!/usr/bin/env bash
# One-time / after sandbox reset. Installs python deps and the fonts libass needs (static CJK font; variable fonts fail in libass).
set -e
pip install -q edge-tts numpy pillow 2>/dev/null || pip install -q --user edge-tts numpy pillow
FD=${FONTS_DIR:-/workspace/work/fonts_ass}; mkdir -p "$FD"
[ -f "$FD/NotoSansCJKsc-Bold.otf" ] || curl -sfL -o "$FD/NotoSansCJKsc-Bold.otf" https://github.com/notofonts/noto-cjk/raw/main/Sans/OTF/SimplifiedChinese/NotoSansCJKsc-Bold.otf
SK=$(cd "$(dirname "$0")/.." && pwd); RB="$SK/../smt-product-video-rebrand/assets/fonts"
for f in Inter-Bold.ttf; do [ -f "$FD/$f" ] || cp "$RB/$f" "$FD/" 2>/dev/null || true; done
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok: fonts in $FD"
