# Prompt & Play — AI Video Editing Studio

Self-improving, local-first AI video editing studio & YouTube Shorts growth system for **Prompt & Play**.

## Repository Layout
- `AGENTS.md` — Living studio rule book (editing hard rules, style rules, QA gate >= 9.7/10).
- `channel/ANALYTICS_LOG.md` — Dated YouTube Studio performance ledger (views, stayed-to-watch %, AVD %, drop-offs).
- `channel/PLAYBOOK_RULES.md` — Data-driven creator guardrails automatically consulted before every new Short/video.
- `.agents/skills/` — Installed & custom Antigravity skills:
  - `yt-analytics-loop` — Ingests YouTube Studio reports, diagnoses drop-offs, and updates `PLAYBOOK_RULES.md` + `AGENTS.md`.
  - `video-qa-critic` — Pre-delivery automated + independent critic gate (`tools/qa_critic.py`, >= 9.7/10, 0 blockers).
  - `faster-whisper` — Free local word-level transcription (`tools/transcribe_whisper.py`).
  - `yt-package`, `yt-script`, `yt-retention`, `yt-shorts`, `yt-seo`, `yt-audit`, `yt-chapters`, `yt-comment`, `yt-edit`, `yt-plan`, `yt-viral`.
  - `hyperframes`, `short-form-edit`, `edit-video`, `earshot`, `claude-video-effects`, `video-use`.
- `tools/` — Local Python scripts (`qa_critic.py`, `transcribe_whisper.py`). Large third-party clones & AI checkpoints (SadTalker, `.venv`, raw footage, rendered MP4s) are excluded via `.gitignore`.
- `output/branding/` — Channel logo, vibrant Pixar 3D avatar, banner, and thumbnails.
- `output/*_project/` — Editable HyperFrames HTML/GSAP compositions.

## Continuous Growth Loop
1. Publish video/Short on **Prompt & Play**.
2. Paste YouTube Studio analytics after 18–48 hours.
3. The `yt-analytics-loop` skill logs metrics → updates `channel/PLAYBOOK_RULES.md` → commits changes → applies the new rules automatically to the next upload.
