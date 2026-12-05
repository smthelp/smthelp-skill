#!/usr/bin/env bash
# Upload a file to file.autoinsertion.com (WebDAV /dav/<dir> = web /public/<dir>).
# Hark: the vault secret "file.autoinsertion.com WebDAV 账号" is injected on the wire, no -u needed.
# Elsewhere: export SMFILE_AUTH=user:pass
# usage: upload_webdav.sh <local> "SMT%20Audio/<name>.mp4"
set -euo pipefail
L="$1"; R="$2"; A=(); [ -n "${SMFILE_AUTH:-}" ] && A=(-u "$SMFILE_AUTH")
curl -s "${A[@]}" -T "$L" "https://file.autoinsertion.com/dav/$R" -w "PUT -> %{http_code}, %{size_upload} bytes\n"
curl -s -o /dev/null -I -w "public -> %{http_code} %{size_download}\n" "https://file.autoinsertion.com/public/$R"
