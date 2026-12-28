#!/usr/bin/env python3
"""Objective pre-delivery Video QA Critic: detects text jitter, PPT monotony, and dull audio."""

import argparse
import json
import re
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image


def check_html_text_jitter(html_path: Path) -> list[str]:
    issues = []
    if not html_path or not html_path.exists():
        return issues
    src = html_path.read_text(errors="ignore")
    # Detect continuous scale/y camera drift applied to text-bearing wrappers
    if re.search(r"fromTo\([^)]*cam[^)]*scale\s*:\s*0\.9\d[^)]*scale\s*:\s*1\.0\d", src):
        issues.append("BLOCKER [SHAKY_TEXT]: Continuous slow CSS `scale` on scene camera wrapper causes Chromium subpixel font jitter on all text.")
    if re.search(r"scale\s*:\s*1\.0[1-4]\d*.*duration\s*:\s*(?:dur|[1-9]\d)", src):
        issues.append("BLOCKER [SHAKY_TEXT]: Long-duration fractional `scale` tween detected on DOM container (causes visible glyph wobble).")
    return issues


def check_audio_energy(video_path: Path) -> dict:
    # Extract 16kHz mono float32 audio
    raw = subprocess.check_output([
        "ffmpeg", "-nostdin", "-i", str(video_path),
        "-f", "f32le", "-ac", "1", "-ar", "16000", "-",
    ], stderr=subprocess.DEVNULL)
    y = np.frombuffer(raw, dtype=np.float32)
    sr = 16000
    # Active speech frames (RMS > -35 dB)
    hop = 1600
    rms_list = []
    centroids = []
    presence_ratios = []
    freqs = np.fft.rfftfreq(2048, d=1.0 / sr)
    low_mask = (freqs >= 100) & (freqs <= 700)
    pres_mask = (freqs >= 2200) & (freqs <= 7500)

    for i in range(0, len(y) - 2048, hop):
        frame = y[i:i + 2048]
        rms = float(np.sqrt(np.mean(frame ** 2)) + 1e-9)
        if rms > 0.02:
            rms_list.append(20 * np.log10(rms))
            mag = np.abs(np.fft.rfft(frame * np.hanning(2048)))
            mag_sum = float(np.sum(mag) + 1e-9)
            centroids.append(float(np.sum(freqs * mag) / mag_sum))
            low_e = float(np.sum(mag[low_mask] ** 2) + 1e-9)
            pres_e = float(np.sum(mag[pres_mask] ** 2) + 1e-9)
            presence_ratios.append(10 * np.log10(pres_e / low_e))

    mean_centroid = float(np.mean(centroids)) if centroids else 0.0
    mean_pres_db = float(np.mean(presence_ratios)) if presence_ratios else -40.0
    mean_rms_db = float(np.mean(rms_list)) if rms_list else -40.0
    blockers = []
    if mean_centroid < 1350:
        blockers.append(f"BLOCKER [DULL_AUDIO]: Mean speech spectral centroid is {mean_centroid:.0f} Hz (< 1350 Hz) — voice/mix sounds muffled and low-energy.")
    if mean_pres_db < -11.0:
        blockers.append(f"BLOCKER [DULL_AUDIO]: Presence-to-low ratio is {mean_pres_db:.1f} dB (< -11 dB) — lacks broadcast crispness/air.")
    return {
        "mean_speech_rms_db": round(mean_rms_db, 1),
        "mean_spectral_centroid_hz": round(mean_centroid, 1),
        "presence_to_low_db": round(mean_pres_db, 1),
        "blockers": blockers,
    }


def check_visual_variety(video_path: Path, work_dir: Path) -> dict:
    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(video_path),
    ]).decode().strip())

    sample_dir = work_dir / "qa_samples"
    sample_dir.mkdir(parents=True, exist_ok=True)
    times = np.linspace(5, max(10, dur - 5), 14)
    lumas = []
    stds = []
    for idx, t in enumerate(times):
        out_jpg = sample_dir / f"s_{idx:02d}.jpg"
        subprocess.check_call([
            "ffmpeg", "-y", "-ss", f"{t:.2f}", "-i", str(video_path),
            "-vf", "scale=480:-1", "-frames:v", "1", "-loglevel", "error", str(out_jpg),
        ])
        arr = np.asarray(Image.open(out_jpg).convert("L"), dtype=np.float32)
        lumas.append(float(np.mean(arr)))
        stds.append(float(np.std(arr)))

    luma_range = float(max(lumas) - min(lumas))
    dark_frac = sum(1 for l in lumas if l < 45) / len(lumas)
    blockers = []
    if dark_frac > 0.80 and luma_range < 35:
        blockers.append(f"BLOCKER [PPT_MONOTONY]: {dark_frac*100:.0f}% of sampled scenes have nearly identical dark luma (range {luma_range:.1f}/255) — feels monotonous like a single-theme PPT deck.")
    return {
        "mean_luma_per_sample": [round(x, 1) for x in lumas],
        "luma_range": round(luma_range, 1),
        "dark_scene_ratio": round(dark_frac, 2),
        "blockers": blockers,
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("video", type=Path)
    p.add_argument("--html", type=Path, default=None)
    args = p.parse_args()

    work = args.video.parent / "work" / "qa_audit"
    work.mkdir(parents=True, exist_ok=True)

    html_issues = check_html_text_jitter(args.html)
    audio = check_audio_energy(args.video)
    visual = check_visual_variety(args.video, work)

    all_blockers = html_issues + audio["blockers"] + visual["blockers"]
    score = max(1.0, round(10.0 - 1.5 * len(all_blockers), 1))
    report = {
        "video": str(args.video),
        "passed": len(all_blockers) == 0 and score >= 9.7,
        "automated_score": score,
        "blocker_count": len(all_blockers),
        "blockers": all_blockers,
        "audio": audio,
        "visual": visual,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
