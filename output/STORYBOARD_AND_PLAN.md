# Storyboard & Full Editing Plan — BMAD CI Pipeline Explainer

## 1. Project Overview & Goals
- **Source Audio/Video:** `raw footage/bmad.mp4` (1920×1080, 29.97 fps, 4m 45s raw → **~3m 55s** after tightening 45+ dead pauses)
- **Demo B-Roll:**
  - `raw footage/demo/Screencast From 2026-12-25 03-00-00.webm` (2m 49s → trimmed & sped up to highlight `values-staging.yaml` drift edit, PR failure, and `Render failure report`)
  - `raw footage/demo/Screencast From 2026-12-25 03-03-11.webm` (46s → trimmed & zoomed to highlight the automated GitHub Actions PR Diagnosis Comment)
- **Reference Diagrams Used:**
  - `Screenshot From 2026-12-25 03-26-17.png` — 4 BMAD Stages (`Analysis → Planning → Solutioning → Implementation → Claude Code`)
  - `Screenshot From 2026-12-25 03-26-32.png` — Full CI Pipeline & Failure Diagnosis Loop (`Gitea → 5-Stage CI → ACR / Failure Diagnosis Branch → Re-run CI`)
- **Reference Style (`38:21–44:00` of reference video):**
  - Large rounded-corner **Main Stage Card** for crisp digital animations and cropped demo views.
  - Small rounded **Portrait Speaker Card** on the right (~5–10% of total runtime — only on opening hook, midpoint pivot, and final takeaway).
  - Floating bottom-center **Chapter Pill** announcing each section.
- **Screen Ratio Target:** **90–95% animated graphics + cropped demo B-roll / 5–10% speaker face**.

---

## 2. Audio & Voice Mastering Plan (Making the Voice Sound Lively & Studio-Grade)
1. **Silence Tightening (Word-Boundary Safe):**
   - Trim 45+ dead-air gaps (>0.38s) down to tight natural breaths (~0.18–0.22s), snapping strictly to `faster-whisper` word boundaries with 60–80ms padding and 30ms audio crossfades (zero clicks/pops).
   - No major retakes found in the 746-word transcript — every sentence is clean and preserved.
2. **Studio Voice Processing (`ffmpeg`):**
   - High-pass filter (`80Hz`) to remove room rumble.
   - Gentle FFT spectral noise reduction (`afftdn`).
   - Presence & warmth EQ (subtle low-mid warmth + crisp `3.5kHz` clarity boost so the voice sounds awake and forward).
   - Dynamic compression (`acompressor`) to even out quiet/loud syllables for higher perceived energy.
   - Two-pass loudness normalization (`loudnorm` to `-14 LUFS` YouTube standard).
3. **Sound Design (`earshot`):**
   - Subtle UI pops, whooshes, stage ticks, and alert chimes synced to animation entrances and stage transitions.
   - Soft dark-tech ambient pulse bed mixed quietly (-24 to -26 dB under voice) so the video feels polished and energetic without distracting from speech.

---

## 3. Visual System & Typography
- **Palette:**
  - Canvas: Deep Charcoal `#0B0D12` with subtle ambient radial indigo glow (`#1E1B4B` / `#8B5CF6`).
  - Cards: Elevated dark glass `#141824` with `1px` crisp borders (`rgba(255,255,255,0.10)`).
  - Accents:
    - **Violet (`#8B5CF6`)** — Repo Context / `.md` files / Speaker card border
    - **Amber (`#F59E0B`)** — BMAD Agents & AI Reasoning
    - **Emerald (`#22C55E`)** — Deterministic Pass / Verified / ACR Push
    - **Rose (`#EF4444`)** — Failure / Drift / Hallucination Risk
- **Fonts:** `Inter` / `Plus Jakarta Sans` (clean bold English headings & captions) + `JetBrains Mono` (code, YAML, file names, CI logs).
- **Captions:** Clean, high-contrast English captions at the bottom title-safe zone, applied **LAST** in the render pipeline so nothing ever covers them.

---

## 4. 7-Act Storyboard (Synced to Transcript)

| Act | Raw Time (Approx. Tightened) | Face On-Screen? | Visuals & Animation Beats |
| :--- | :--- | :--- | :--- |
| **1. Hook & The Problem** | `0:00–1:03` (`0:00–0:50`) | Small right PiP for first ~10s only, then **0% face** | Opening title card (`BMAD in CI Pipeline`) + floating chapter pill. Smooth expand to full-stage: `Prompt → Loop → Ship` card; Personal Project (green) vs. Production Team (`Senior → Mid → Intern` diverging outputs); bold warning card for unguarded LLM full repo access. |
| **2. Context Engineering (`.md`)** | `1:03–2:05` (`0:50–1:40`) | **0% face** | Animated volatile RAM/thread bar filling up and going blank → transforms into a clean repo file tree locking `.md` files in place (`DETERMINISTIC INPUT`). Instructor-guided agent checklist lights up step-by-step: `Ask Questions → Plan → Check Side Effects → Implement`. |
| **3. The 4 BMAD Stages + GTA 6 Example** | `2:05–2:58` (`1:40–2:22`) | **0% face** | Persistent horizontal world panning smoothly across the **4 stages from `Screenshot 03-26-17.png`**: **1) Analysis** (Mary, Paige → Product Brief) → **2) Planning** (John, Sally → PRD + UX) → **3) Solutioning** (Winston, John → Arch + Stories + Readiness) → **4) Implementation** (Amelia → Build & Review → `Claude Code runs here`). Followed by a split comparison card for the **GTA 6** example (Rush → Shaky Beta vs. Plan First → Solid Beta). |
| **4. CI Pipeline Architecture** | `2:58–3:35` (`2:22–2:52`) | Small right PiP for ~8s pivot question, then **0% face** | Animated flowchart from **`Screenshot 03-26-32.png`**: `Developer Changes → Push/PR in Gitea → Checkout Streamlit + FastAPI → Checkout SERA/BMAD SharedRepo (.bmad-shared)`. Camera pushes into the **5-Stage CI Box**, lighting up each stage on cue: `1. Config Drift → 2. Install Deps → 3. Compile + Import → 4. Unit Tests → 5. Docker Build`. Green `Pass → Push/Pull ACR` branch vs. Red `Fail` branch crossing out "2,000 raw log lines → hallucination". |
| **5. Failure Diagnosis Branch + Demo Part 1** | `3:35–4:06` (`2:52–3:18`) | **0% face** | Animated `explain-failure.py` flow: Sensitive Log Collection → Deterministic Failure Rules → Structured Report → **BMAD Agent Runner** (Dev/Review skill + source context) → **Ollama Explanation**. Seamlessly transitions into **cropped Demo Part 1** (`03-00-00.webm`, Ubuntu dock & tabs removed, sped up with zoom callouts on `values-staging.yaml`, `BILLING_API_URL: null`, failed `Tests and configuration drift`, and `Render failure report`). |
| **6. Automated PR Report + Demo Part 2** | `4:06–4:15` (`3:18–3:28`) | **0% face** | **Cropped & zoomed Demo Part 2** (`03-03-11.webm`) showing the live GitHub Actions PR comment (`Stage → Observations → Inferences → Likely Cause & Confidence: High → Exact File & Line → Suggested Fix`), paired with the `Developer Updates Code & Re-runs CI` loop arrow from `Screenshot 03-26-32.png`. |
| **7. 3 DevOps Value Pillars & Outro** | `4:15–4:45` (`3:28–3:55`) | Small right PiP for final ~10s takeaway | 3 crisp animated value cards: **1) Context in Repo**, **2) Deterministic Security**, **3) Faster MTTR & Lower Token Burn**. Final closing lockup with speaker PiP: *"Put your context in the repo. Gate it in CI. Keep the human on the merge button."* |

---

## 5. Verification & Quality Gate (9.7+/10)
Before delivering the final MP4 in `output/`:
- Run HyperFrames composition checks (`npx hyperframes check --json`).
- Inspect rendered still frames across every act (checking text legibility, zero overlap, zero face coverage, clean cropping of demo screencasts, caption alignment).
- Verify audio levels (`-14 LUFS`), zero cut pops, and A/V sync across every segment.
- Run an independent critic review and fix any issues until score **≥ 9.7/10** with zero blockers.
