#!/usr/bin/env python3
"""Extract text from customer attachments into an _extract directory.

PDF: delegates to workbuddy-pdf CLI (`-f md-plain`).
HTML/MD: native read.
PPTX: uses python-pptx if available, otherwise emits a clear instruction.
PPT: emits a clear instruction to use workbuddy-pptx.

Chinese filenames are copied to ASCII-safe names before invoking the CLI.

Usage:
  python3 extract_attachments.py --src DIR --out DIR [--pdf-cli PATH]
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

SUPPORTED = {".pdf", ".md", ".markdown", ".html", ".htm", ".pptx", ".ppt"}


def ascii_copy(src: Path, work: Path, index: int) -> Path:
    """Return an ASCII-safe path for the CLI; copy when needed."""
    try:
        src.name.encode("ascii")
        return src
    except UnicodeEncodeError:
        target = work / f"input_{index:02d}{src.suffix.lower()}"
        shutil.copy2(src, target)
        return target


def find_pdf_cli(explicit: str | None) -> str | None:
    if explicit:
        return explicit
    for candidate in (
        shutil.which("workbuddy-pdf"),
        str(Path.home() / ".workbuddy/external-packages/pdf-cli/workbuddy-pdf"),
    ):
        if candidate and Path(candidate).exists():
            return candidate
    return None


def extract_pdf(src: Path, out: Path, work: Path, index: int, cli: str | None) -> dict:
    result = {"source": src.name, "status": "pending", "output": str(out)}
    if not cli:
        result["status"] = "skipped"
        result["note"] = "workbuddy-pdf CLI unavailable; use the workbuddy-pdf skill manually"
        return result
    safe = ascii_copy(src, work, index)
    cmd = [cli, str(safe), str(out), "-f", "md-plain", "-q"]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    except Exception as exc:  # noqa: BLE001
        result["status"] = "error"
        result["note"] = str(exc)
        return result
    if proc.returncode == 0 and out.exists() and out.stat().st_size > 0:
        result["status"] = "ok"
        result["bytes"] = out.stat().st_size
    else:
        result["status"] = "error"
        result["note"] = (proc.stderr or proc.stdout or "").strip()[:300]
    return result


def extract_text(src: Path, out: Path) -> dict:
    text = src.read_text(encoding="utf-8", errors="replace")
    if src.suffix.lower() in {".html", ".htm"}:
        text = re.sub(r"<script[\s\S]*?</script>", "", text, flags=re.I)
        text = re.sub(r"<style[\s\S]*?</style>", "", text, flags=re.I)
        text = re.sub(r"<[^>]+>", "\n", text)
    out.write_text(text, encoding="utf-8")
    return {"source": src.name, "status": "ok", "output": str(out), "bytes": out.stat().st_size}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True, help="Directory containing attachments")
    parser.add_argument("--out", required=True, help="Extraction output directory")
    parser.add_argument("--pdf-cli", default=None, help="Path to workbuddy-pdf executable")
    args = parser.parse_args()

    src_dir = Path(args.src).resolve()
    out_dir = Path(args.out).resolve()
    work_dir = out_dir / "_work"
    out_dir.mkdir(parents=True, exist_ok=True)
    work_dir.mkdir(parents=True, exist_ok=True)

    cli = find_pdf_cli(args.pdf_cli)
    report: list[dict] = []
    files = sorted(p for p in src_dir.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED)
    for i, src in enumerate(files, 1):
        stem = re.sub(r"[^A-Za-z0-9_-]+", "_", src.stem)[:60] or f"file_{i:02d}"
        if src.suffix.lower() == ".pdf":
            report.append(extract_pdf(src, out_dir / f"{stem}.md", work_dir, i, cli))
        elif src.suffix.lower() in {".pptx", ".ppt"}:
            report.append(
                {
                    "source": src.name,
                    "status": "manual",
                    "note": "Route PPT/PPTX through workbuddy-pptx material parsing",
                }
            )
        else:
            report.append(extract_text(src, out_dir / f"{stem}.txt"))

    (out_dir / "extraction-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for item in report:
        print(item["status"].upper(), item["source"], item.get("bytes", item.get("note", "")))
    return 0


if __name__ == "__main__":
    sys.exit(main())
