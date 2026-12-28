#!/usr/bin/env python3
"""Local word-level transcription using SYSTRAN/faster-whisper (free alternative to ElevenLabs)."""

import argparse
import json
import subprocess
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel


def load_audio_ffmpeg(path: Path, sr: int = 16000) -> np.ndarray:
    cmd = [
        "ffmpeg", "-nostdin", "-threads", "0", "-i", str(path),
        "-f", "s16le", "-ac", "1", "-acodec", "pcm_s16le", "-ar", str(sr), "-",
    ]
    out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL)
    return np.frombuffer(out, np.int16).flatten().astype(np.float32) / 32768.0


def fmt_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, rem = divmod(ms, 3600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Transcribe audio/video with faster-whisper.")
    parser.add_argument("input", help="Path to input video or audio file")
    parser.add_argument("--out-dir", default=None, help="Output directory (defaults to input parent)")
    parser.add_argument("--model", default="medium", help="Whisper model size (default: medium)")
    parser.add_argument("--language", default=None, help="Language code (e.g. en, hi) or auto")
    parser.add_argument("--device", default="auto", choices=["auto", "cuda", "cpu"])
    parser.add_argument("--compute-type", default="auto", help="Compute type (default: auto)")
    args = parser.parse_args()

    inp = Path(args.input).resolve()
    out_dir = Path(args.out_dir).resolve() if args.out_dir else inp.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    device = args.device
    compute_type = args.compute_type
    if device == "auto":
        try:
            import ctranslate2
            device = "cuda" if ctranslate2.get_cuda_device_count() > 0 else "cpu"
        except Exception:
            device = "cpu"
    if compute_type == "auto":
        compute_type = "float16" if device == "cuda" else "int8"

    print(f"Loading faster-whisper model={args.model} device={device} compute_type={compute_type}...")
    model = WhisperModel(args.model, device=device, compute_type=compute_type)
    audio = load_audio_ffmpeg(inp, sr=16000)
    segments, info = model.transcribe(
        audio,
        language=args.language,
        word_timestamps=True,
        vad_filter=True,
    )
    print(f"Detected language: {info.language} (prob={info.language_probability:.2f})")

    words_out = []
    srt_lines = []
    txt_lines = []

    for idx, seg in enumerate(segments, start=1):
        txt_lines.append(f"[{seg.start:07.2f} -> {seg.end:07.2f}] {seg.text.strip()}")
        srt_lines.append(f"{idx}\n{fmt_srt_time(seg.start)} --> {fmt_srt_time(seg.end)}\n{seg.text.strip()}\n")
        if seg.words:
            for w in seg.words:
                words_out.append({
                    "word": w.word.strip(),
                    "start": round(w.start, 3),
                    "end": round(w.end, 3),
                    "probability": round(w.probability, 3),
                })

    stem = inp.stem
    (out_dir / f"{stem}_words.json").write_text(json.dumps({"language": info.language, "words": words_out}, indent=2))
    (out_dir / f"{stem}.srt").write_text("\n".join(srt_lines))
    (out_dir / f"{stem}_transcript.txt").write_text("\n".join(txt_lines) + "\n")
    print(f"Saved {len(words_out)} words to {out_dir / f'{stem}_words.json'}")


if __name__ == "__main__":
    main()
