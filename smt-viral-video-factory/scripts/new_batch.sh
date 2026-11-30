#!/usr/bin/env bash
# Create a batch folder from templates: new_batch.sh <batch_dir>
set -e; SK=$(cd "$(dirname "$0")/.." && pwd); D=$1; mkdir -p "$D/tts"
cp -n "$SK/templates/project.example.json" "$D/project.json"; cp -n "$SK/templates/specs_template.py" "$D/specs.py"
echo "edit $D/project.json and $D/specs.py, then: cd $D && python3 $SK/scripts/tts.py && python3 $SK/scripts/cards.py && python3 $SK/scripts/build.py plan"
