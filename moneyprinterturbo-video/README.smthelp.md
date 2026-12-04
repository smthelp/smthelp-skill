# MoneyPrinterTurbo Video — Southern Machinery Local Adapter

> This directory is a **verbatim copy** of the official MoneyPrinterTurbo Agent Skill
> (`harry0703/MoneyPrinterTurbo/docs/skill/`, skill version 1.3.2), kept in the
> `smthelp/smthelp-skill` repository for team-wide availability.
>
> Do **not** modify `SKILL.md` or `mpt_agent.py` — upstream owns them. Keep local
> Southern Machinery conventions in this file only.

## Source & provenance

| Item | Value |
|---|---|
| Upstream | https://github.com/harry0703/MoneyPrinterTurbo |
| Skill source | `docs/skill/SKILL.md` + `docs/skill/mpt_agent.py` |
| Upstream skill version | 1.3.2 |
| License (upstream) | MIT |
| Retrieved | 2026-12-04 |
| Selection | Ranked #1 among open-source text-to-video tools (147,465 stars, pushed 2026-12-03, MIT) |

## Why this tool for Southern Machinery

- Purpose-built for **text → finished short video** (script, footage, subtitles, voice-over, BGM), which matches product marketing short-video output.
- Default flow can use **Edge TTS with no API key**; only script generation + stock footage need credentials.
- Has an **official Agent Skill** — installable as-is, no wrapper needed.
- MIT licensed, actively maintained (last push 2026-12-03), Python 3.11+.
- Produces a local MP4 file that can be handed to any upload path.

## Local conventions (Southern Machinery)

1. **Language**: default Chinese output; English/Japanese versions need an explicit `--subject` in that language plus a matching Edge TTS voice.
2. **Aspect ratio**: marketing short video → `9:16` portrait by default; whole-line/product catalog explainer → `16:9` when requested.
3. **Content source**: product facts must come from an approved Southern Machinery whitepaper/design guideline. Apply `smthelp-brand-voice`: keep SMT/THT/PCB/CPH/Feeder/Nozzle in English; no invented specs; any unconfirmed value stays `待确认`.
4. **Do not disclose** API keys, `config.toml`, or credential fragments in replies or artifacts.
5. **Output delivery**: report the absolute MP4 path. Upload to `file.autoinsertion.com` only when credentials/a supported upload endpoint are available; otherwise stop and report the blocker.

## Credential requirements (verified 2026-12-04)

| Purpose | Key | Status on this machine |
|---|---|---|
| Script / keyword generation | `MPT_LLM_API_KEY` (+ provider/base/model) | **not set** |
| Stock footage | `MPT_PEXELS_API_KEY` | **not set** |
| Voice-over | Edge TTS | free, no key required |
| AI-generated footage (optional) | Volcengine Ark / OFox / Metaso MiniMax / MuAPI / useapi / Infistar / Jalapeno | **not set**, several are pay-per-clip |

The helper exits with code 10 (`MPT_NEEDS_INPUT`) listing only the missing fields. Request them from the user in one batch; never fabricate or reuse unrelated keys.

## Install into WorkBuddy

```powershell
# Point the WorkBuddy skill directory at this repo folder (junction, no copy drift)
New-Item -ItemType Junction -Path "$env:USERPROFILE\.workbuddy\skills\moneyprinterturbo-video" -Target "F:\smthelp-skill-repo\moneyprinterturbo-video"
```

Restart WorkBuddy after creating the junction — skills are scanned at startup.

## Usage (from the official SKILL.md)

Set the terminal working directory to this folder, then:

```bash
uv run --no-project --python 3.11 python mpt_agent.py --subject "<video topic or script>"
```

Foreground command, timeout ≥ 20 minutes. On success the helper emits `MPT_RESULT` with `VIDEO_FILE=<absolute path>/final-1.mp4`.
