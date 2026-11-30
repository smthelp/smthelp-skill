#!/usr/bin/env bash
# Upload out/* into a NEW subfolder of a Drive folder the account can write to. Needs gws with Google credentials.
# Usage (inside batch dir): upload_drive.sh <parent_folder_id> "<subfolder name>"  -> drive_links.json
set -e; P=$1; N=$2
FID=$(gws drive files create --json "{\"name\":\"$N\",\"mimeType\":\"application/vnd.google-apps.folder\",\"parents\":[\"$P\"]}" --params '{"fields":"id"}' | python3 -c "import sys,json;print(json.load(sys.stdin)['id'])")
mkdir -p .up; cd out
for f in *; do gws drive files create --json "{\"name\":\"$f\",\"parents\":[\"$FID\"]}" --upload "$f" --params '{"fields":"id,name,webViewLink"}' > "../.up/$f.json" 2>&1 &
  while [ "$(jobs -r | wc -l)" -ge 4 ]; do sleep 1; done; done; wait; cd ..
python3 - "$FID" <<'PY'
import json,glob,sys
out={}
for p in glob.glob('.up/*.json'):
    try: j=json.load(open(p)); out[j['name']]=j['webViewLink']
    except Exception: print('FAIL',p)
json.dump({'folder':sys.argv[1],'files':out},open('drive_links.json','w'),indent=1); print('uploaded',len(out))
PY
# Replace a delivered file in place (keeps its link): gws drive files update --params '{"fileId":"<id>"}' --upload <file>
