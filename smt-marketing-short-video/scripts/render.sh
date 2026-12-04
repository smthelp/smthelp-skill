#!/usr/bin/env bash
# Render a narrated, subtitled short from a script file + a folder of branded frames/clips.
# usage: render.sh <script.txt> <materials_dir> [aspect 9:16|16:9|1:1] [voice]
# Output: $MPT_HOME/storage/tasks/<uuid>/final-1.mp4 (path printed at the end)
set -euo pipefail
SCRIPT="$1"; MAT="$2"; ASPECT="${3:-9:16}"; VOICE="${4:-en-US-AndrewNeural-Male}"
D="${MPT_DIR:-/workspace/tools/mpt}"; . "$D/.venv/bin/activate"; export MPT_HOME="${MPT_HOME:-$D/home}"
M=$(ls "$MAT"/*.{jpg,png,mp4} 2>/dev/null | sort | paste -sd,)
TID=$(python3 -c "import uuid;print(uuid.uuid4())")
mpt cli --video-script "$(cat "$SCRIPT")" --video-language "${LANG_CODE:-en-US}" \
  --video-source local --video-materials "$M" --video-aspect "$ASPECT" \
  --video-concat-mode sequential --image-motion zoom --video-transition-mode fade-in \
  --video-clip-duration "${CLIP_SEC:-7}" --voice-name "$VOICE" --bgm-type none \
  --subtitle-enabled --font-name BeVietnamPro-Bold.ttf --subtitle-position custom --custom-position 80 \
  --font-size 54 --stroke-width 2 --subtitle-background-enabled --task-id "$TID"
ls -la "$MPT_HOME/storage/tasks/$TID/"*.mp4
