---
name: yt-analytics-loop
description: Log YouTube Studio analytics reports, diagnose retention drop-offs and packaging gaps, update channel/PLAYBOOK_RULES.md and AGENTS.md automatically, and enforce data-backed rules on every future Short and video. Use whenever the user shares YouTube analytics, views, retention stats, stayed-to-watch percentages, or asks to learn from past video performance — and ALWAYS consult channel/PLAYBOOK_RULES.md before scripting or storyboarding any new video.
---

# YouTube Analytics Feedback Loop (`yt-analytics-loop`)

Turns every YouTube Studio analytics update into concrete, measurable upgrades for the next video.

## When to Run

1. **Ingest Mode (User shares analytics / retention / Studio summary):**
   Run Steps 1–4 below immediately whenever the user pastes YouTube Studio numbers, screenshots, or performance notes.
2. **Pre-Production Mode (Before creating ANY new Short or long-form video):**
   Read `channel/PLAYBOOK_RULES.md` and the latest snapshot in `channel/ANALYTICS_LOG.md` BEFORE writing a script, voiceover, storyboard, or title. Never violate an active numeric guardrail without asking the user first.

## Workflow (Ingest Mode)

### Step 1: Log Exact Numbers (`channel/ANALYTICS_LOG.md`)
Append a new dated snapshot section (`## Snapshot NN — YYYY-MM-DD`) recording:
- Video title, YouTube ID/URL, duration
- Views, Engaged views, Stayed-to-watch %, Avg. view duration (`mm:ss` and `%`), Likes, Comments, Shares
- Exact retention drop-off timestamps and what happened on screen at that second

Never fabricate or round away real metrics.

### Step 2: Compare & Diagnose
Compare the new upload(s) against previous snapshots in `channel/ANALYTICS_LOG.md`:
- **Hook check (`Stayed to Watch`):** `< 50%` = weak opening frame/line; `50–65%` = solid baseline, tighten 0–2s visual punch; `> 70%` = winning hook formula (document & reuse structure, never reuse visual template).
- **Retention check (`Avg. % Viewed`):** Look for the exact drop-off second. If drop-off happens at `0:12–0:18`, cut total tool/point count (max 1–2 ideas in 25–30s) and add a 12-second visual re-hook/proof moment.
- **Engagement check (`Likes / Comments / Shares`):** If comments = `0`, enforce a specific question or keyword CTA in the final 3 seconds + a pinned first comment.
- **Title/CTR hygiene:** Flag vague titles, mobile truncation (>40 chars), or mashed hashtags (`#shortsChannelName`).

### Step 3: Update Living Rules (`channel/PLAYBOOK_RULES.md` + `AGENTS.md`)
- Update numeric guardrails, winning archetypes, and milestone targets in `channel/PLAYBOOK_RULES.md`.
- If a learning is a permanent studio-wide constraint (e.g., Shorts max length `25–30s`, mandatory comment-trigger CTA), add or refine the rule in `AGENTS.md` too.

### Step 4: Output Concrete Action Plan + Git Sync Check
Respond concisely with:
1. **What worked & what caused drop-off** (citing exact numbers).
2. **Immediate quick fixes** for live videos (title cleanup, pinned comments).
3. **Updated rules saved** (clickable links to `channel/ANALYTICS_LOG.md`, `channel/PLAYBOOK_RULES.md`, and `AGENTS.md`).
4. **Next Short recommendation** tailored to the latest winning pattern (25–30s, 1–2 focused points, comment CTA) — and offer to commit & push the updated studio repo if Git remote is configured.
