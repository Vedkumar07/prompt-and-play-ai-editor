# Prompt & Play — YouTube Analytics Log

> Living performance ledger for **Prompt & Play**. Every time new YouTube Studio analytics arrive, append a dated snapshot here via the `yt-analytics-loop` skill and sync takeaways into [PLAYBOOK_RULES.md](PLAYBOOK_RULES.md).

---

## Snapshot 01 — 2026-12-28 (First 19 Hours After Launch)

### Performance Table

| Short | Video ID | Length | Views | Engaged Views | Stayed to Watch | Avg. View Duration | Avg. % Viewed | Likes | Comments | Shares |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Stop Buying 8GB GPUs for Local AI (RTX 4060 vs 3060)** | `OHXXbhqmBS4` | ~40s | **207** | **106** | **54.92%** | `0:18` | **45.70%** | 3 | 0 | 0 |
| **How to edit with ai for free** *(₹0 AI Editor)* | `gBCrXP7oOoM` | ~45s | 22 | 10 | **50.00%** | `0:15` | **34.26%** | 0 | 0 | 0 |

### What Worked
1. **Opening Hooks Crossed 50% Immediately:** `"Stop buying 8GB GPUs..."` (`54.92%`) and `"Stop paying ₹5,000..."` (`50.00%`) both held half of cold swipe-feed viewers past the opening 3 seconds.
2. **A-vs-B Comparison Held Longer & Got 9.4× More Reach:** Comparing two concrete cards (`RTX 4060 vs 3060`) gave viewers a clear reason to wait for the winner (`45.70%` AVD → 207 views vs 22 views).

### Drop-Off & Packaging Bottlenecks Diagnosed
1. **15-Second Multi-Tool Overload (`gBCrXP7oOoM`):** Viewers dropped sharply right around `0:15` when the script shifted from `Faster-Whisper` into `HyperFrames`, `Earshot`, and `FFmpeg`. Packing **4 tools into 45s** felt rushed and diluted the single payoff.
2. **Title Bugs & Mismatches:**
   - `OHXXbhqmBS4` had mashed hashtags (`#shortsPrompt & Play #shorts #ai`) hurting cleanliness.
   - `gBCrXP7oOoM` used a generic title (`How to edit with ai for free #shorts #animation #ai`) instead of matching the spoken ₹0/₹5,000 hook.
3. **Zero Comment / Share Trigger:** Both Shorts ended with a generic `"Follow Prompt & Play"` CTA instead of a concrete question or keyword trigger → `0 comments`, `0 shares`.

### Immediate Post-Publish Fixes (Apply in YouTube Studio Now)
- Rename `OHXXbhqmBS4` title to: `Stop Buying 8GB GPUs for Local AI (RTX 4060 vs 3060) #shorts #ai`
- Rename `gBCrXP7oOoM` title to: `I Built a ₹0 AI Editing Studio on My Laptop #shorts #ai`
- Pin a first comment on both Shorts to seed replies:
  - GPU Short: `Which GPU are you running for local AI right now? 👇`
  - ₹0 Editor Short: `Want the full free install list? Comment "SETUP" and I'll drop the links 👇`
