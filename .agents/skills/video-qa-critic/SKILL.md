---
name: video-qa-critic
description: Mandatory pre-delivery Video Quality Critic that objectively audits rendered MP4s for shaky/jittery text, boring/monotonous PPT visuals, dull/muffled audio, and pacing defects before any video is delivered to the user. Must score >= 9.7/10 with zero blockers.
---

# Video QA Critic (Pre-Delivery Quality Gate)

**NEVER deliver a rendered video without running this critic first.**
Visual spot-checks on 5 isolated still frames are NOT enough — they miss text wobble, dull audio, and repetitive slide layouts.

## Mandatory Automated Audit (`tools/qa_critic.py`)

Run this command on every rendered MP4 before presenting it to the user:

```bash
/home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python /home/ved-kumar/Documents/AI_EDITOR/tools/qa_critic.py "<rendered.mp4>" --html "<composition/index.html>"
```

### What `qa_critic.py` Checks (Hard Blockers)
1. **Shaky / Jittery Text Detection (BLOCKER):**
   - Scans HTML/JS for continuous `scale` or fractional `y`/`x` tweens applied to text-bearing containers (which cause Chromium subpixel glyph wobble!).
   - Extracts consecutive frames (`Δt = 1/30s`) across scenes and flags high-frequency edge-jitter on static text regions.
2. **Audio Brightness & Energy Audit (BLOCKER):**
   - Measures integrated loudness (`LUFS`), peak (`dBFS`), **spectral centroid (Hz)**, and **high-frequency energy ratio (2.5–8 kHz vs 100–800 Hz)** on speech segments.
   - Flags `DULL_AUDIO` if voice sounds muffled/flat (spectral centroid < 1,350 Hz or presence band too weak) or if background energy is flat/lifeless.
3. **Visual Variety & Anti-PPT Audit (BLOCKER):**
   - Samples frames every 10 seconds across the entire video.
   - Measures mean luma, color/palette contrast shifts between acts, and structural similarity (`SSIM`/MAD) between consecutive acts.
   - Flags `PPT_MONOTONY` if >80% of acts share the exact same background luma/layout without contrast shifts or visual rhythm changes.
4. **Independent Subagent Critic Pass:**
   - After `qa_critic.py` passes with **0 blockers**, spawn an independent `research` subagent with fresh eyes to inspect the QA report + contact sheet and assign an honest score out of 10.
   - Only deliver when score **>= 9.7/10** with **zero blockers**.
