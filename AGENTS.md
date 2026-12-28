# AI Video Editor Rule Book

This workspace is configured as an AI video editing studio following the 5-step workflow: **Setup → Skills → Rule Book → Plan & Storyboard → Edit & QA (9.7+/10)**.

## Workspace Layout
- `raw footage/` — Drop cut or raw camera footage here (keep original resolution & fps).
- `references/` — Drop reference videos showing your preferred editing style.
- `references/NOTES.txt` — Write timestamps + what you like (e.g., `Ref 2, 00:45-01:20: motion graphics`).
- `B-rolls/` — Optional B-roll clips (always prefer free local B-rolls before any paid AI shots).
- `channel/` — Living YouTube analytics (`ANALYTICS_LOG.md`) and data-driven growth playbook (`PLAYBOOK_RULES.md`).
- `output/` — Final rendered videos, storyboards, plans, subtitles, thumbnails, and QA reports.
- `tools/` — Cloned editing repositories and helper scripts.
- `.agents/skills/` — Installed skills discovered automatically by Antigravity.

## Installed Skill Suites (6 Repos)
1. **Transcription (`faster-whisper`)** — Free local word-level transcription via `tools/transcribe_whisper.py` (using `.venv/bin/python`). **Skip ElevenLabs Scribe.**
2. **Cutting & Pipeline (`video-use`)** — Word-boundary cutting, silence/retake removal, ffmpeg segment concat, overlays, subtitles.
3. **Editing Rules & Workflows (`herk-edit-kit`)** — `edit-video`, `short-form-edit`, `cut-mistakes`, `cut-silences`, `video-storytelling`, `style-library`, `gsap`, `hyperframes-video-beats`.
4. **Motion Graphics (`hyperframes`)** — Animated HTML/GSAP text, cards, charts, overlays, and captions (`hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `style-sampling`).
5. **Video Effects (`claude-video-effects`)** — 56 face-tracked talking-head effects including text behind face (non-commercial license).
6. **Sound Effects (`earshot`)** — `earshot` and `real-sound` for whooshes, pops, clicks, foley, ambience, and audio QA.
7. **Analytics & Growth Loop (`yt-analytics-loop`)** — Logs every YouTube Studio analytics update into `channel/ANALYTICS_LOG.md`, diagnoses drop-offs, and keeps `channel/PLAYBOOK_RULES.md` enforced on every future edit.
8. **Neural Talking Avatar (`tools/sadtalker/`)** — Local RTX 3060 512px FP16 SadTalker + `rembg` cutout for expressive talking Pixar character animation.

## Mandatory Workflow Rules
1. **Ask clarifying questions first** before creating a plan or touching any footage.
2. **Present a storyboard + full editing plan first** and wait for explicit user approval (`proceed`) before rendering.
3. **Skip ElevenLabs** — always transcribe locally with `faster-whisper`.
4. **Quality Gate (9.7+/10)** — Self-review and run an independent critic check on frames, audio sync, captions, and pacing. Do not deliver until score >= 9.7/10 with zero blockers.
5. **Production Hard Rules** — Apply subtitles LAST after overlays; 30ms audio fades on segment cuts; never cut inside a word; pad cut edges; keep source files untouched.
6. **Analytics-First Planning (`yt-analytics-loop`)** — Always read `channel/PLAYBOOK_RULES.md` before scripting, storyboarding, or titling any new video. For Shorts: target **25–30 seconds max**, focus on **1–2 tools or a clear A-vs-B comparison** (never pack 4 tools into 45s), match title cleanly to the spoken hook (no mashed hashtags), and end with a **specific comment-trigger question/keyword CTA** instead of a generic "follow".

## Personal Style Rules
> *Living rule book — we will refine colours, fonts, and style from reference videos and add a new rule after every feedback/fix.*

- **Brand / Accent Colours:** Derive from the reference video(s) and/or sample from the shoot background and lighting; confirm during the storyboard phase.
- **Fonts:** Derive from the reference video(s) and modern clean defaults (propose font pairings in the storyboard before rendering).
- **Captions / Subtitles Style & Language:** **English** (on-screen text, graphics, and captions in English).
- **Formats & Pacing:** Supports both **YouTube long-form (16:9)** and **Shorts/Reels (9:16)**. Current focus: **Long-form (16:9)**. Match pacing to the reference video and confirm in the storyboard.
- **Never Do (Hard No's):**
  - Never place text or motion graphics over the speaker's face.
  - Never spend money on paid AI shots without asking and stating the cost first (always prefer local `B-rolls/` first).
  - Never modify or overwrite source files in `raw footage/`.
  - Never make motion-graphics scenes feel like static PowerPoint slides: every scene must have continuous life (animated SVG signal paths/pulses, live counters/typing/progress bars, bold editorial contrast shifts between acts, and visual punchlines/GIFs on comedic beats).
  - Never apply continuous slow CSS `scale` tweens to text-bearing DOM containers (causes subpixel font jitter/shaky text in Chromium renders).
  - Always run `tools/qa_critic.py` (`.agents/skills/video-qa-critic/SKILL.md`) before delivering any render and fix every BLOCKER (shaky text, dull audio, PPT monotony) until automated + critic score >= 9.7/10.
  - Never reuse the same color palette, 3D stage, music groove, or visual template across different Shorts or videos — every video must have its own distinct visual universe, distinct sound palette, and lively animated character presence (never freeze a static avatar image in a box when the character is supposed to talk and react).
  - Add new rules here whenever a fix or preference comes up during review.
