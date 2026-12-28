---
name: faster-whisper
description: Free, local, word-level video/audio transcription using SYSTRAN/faster-whisper (CTranslate2). Always use this instead of ElevenLabs Scribe for transcribing raw footage, generating word-level timestamps, SRT captions, and takes transcripts.
---

# Faster-Whisper Transcription (Free Local Replacement for ElevenLabs)

Use this skill whenever any editing workflow (`video-use`, `herk-edit-kit`, `claude-video-effects`) asks for transcription or word-level timestamps. **Skip ElevenLabs Scribe completely** — transcribe locally with `faster-whisper`.

## How to run

Use the workspace helper script with the workspace virtual environment:

```bash
/home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python /home/ved-kumar/Documents/AI_EDITOR/tools/transcribe_whisper.py "<input_video_or_audio>" --out-dir "<output_dir>" --model medium
```

### Options
- `--model`: `tiny`, `base`, `small`, `medium` (default, good balance for Hinglish/English), `large-v3` (highest accuracy; uses ~4-5 GB VRAM on RTX 3060 with `int8_float16`).
- `--language`: omit for auto-detect, or pass `en` / `hi`.
- `--device`: `auto` (default — uses CUDA if available, otherwise CPU), `cuda`, or `cpu`.

### Outputs
1. `<stem>_words.json` — word-level verbatim timestamps (`word`, `start`, `end`, `probability`) suitable for snapping cuts and syncing effects.
2. `<stem>.srt` — standard subtitle file.
3. `<stem>_transcript.txt` — timestamped segment transcript.

## Source Repository
Cloned at `/home/ved-kumar/Documents/AI_EDITOR/tools/faster-whisper`.
