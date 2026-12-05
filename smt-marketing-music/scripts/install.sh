#!/usr/bin/env bash
# Install ACE-Step 1.5 (MIT) for SMT marketing music.
# usage: install.sh [/workspace/tools/acestep]   (GPU host: also works, patches are no-ops there)
set -euo pipefail
D="${1:-/workspace/tools/acestep}"; HERE="$(cd "$(dirname "$0")/.." && pwd)"
[ -d "$D/.git" ] || git clone --depth 1 https://github.com/ACE-Music/ACE-Step-1.5.git "$D"
cd "$D"
git apply --check "$HERE/patches/acestep-cpu-lowmem.patch" 2>/dev/null && git apply "$HERE/patches/acestep-cpu-lowmem.patch" || echo "patch already applied or upstream changed"
python3 -m venv .venv
if command -v nvidia-smi >/dev/null 2>&1; then
  .venv/bin/pip install -q torch torchaudio torchvision --index-url https://download.pytorch.org/whl/cu128
else
  .venv/bin/pip install -q torch==2.10.0 torchaudio==2.10.0 torchvision==0.25.0 --index-url https://download.pytorch.org/whl/cpu
fi
grep -v -E "^(torch|torchvision|torchaudio|--extra|flash-attn|triton|mlx|gradio|tensorboard|lightning|lycoris|torchcodec)" requirements.txt | grep -v "^#" > /tmp/ace-req.txt
echo "torchao>=0.16.0,<0.17.0" >> /tmp/ace-req.txt
.venv/bin/pip install -q -r /tmp/ace-req.txt "huggingface-hub>=0.34.0,<1.0"
.venv/bin/pip install -q -e . --no-deps
.venv/bin/python - <<'PY'
from huggingface_hub import snapshot_download
snapshot_download('ACE-Music/Ace-Step1.5', local_dir='checkpoints', allow_patterns=['Qwen3-Embedding-0.6B/*','acestep-v15-turbo/*','vae/*','config.json'])
PY
cp "$HERE/scripts/hark_gen.py" "$HERE/scripts/hark_space_gen.py" "$D/"
python3 -m venv .venv-client && .venv-client/bin/pip install -q gradio_client   # optional: HF Space GPU route
echo "ACE-Step installed in $D"
