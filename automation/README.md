# Free YouTube Comment Auto-Replier (`Prompt & Play`)

Automatically detects keyword comments (like `RALLY`) on your YouTube Shorts & videos and replies with rotating human-sounding responses using the official **YouTube Data API v3** (100% free within Google's 10,000 daily quota units).

## One-Time Setup (~3 Minutes)

1. **Create a free Google Cloud project:**
   - Go to https://console.cloud.google.com/
   - Create a new project (e.g. `prompt-and-play-bot`).
2. **Enable YouTube Data API v3:**
   - Open **APIs & Services -> Library**, search **`YouTube Data API v3`**, and click **Enable**.
3. **Configure OAuth Consent Screen:**
   - Go to **APIs & Services -> OAuth consent screen** (or **Google Auth Platform -> Audience**).
   - Choose **External**, fill in app name (`Prompt & Play Bot`) and your email.
   - Under **Test users**, add the **exact Google email** that owns your `Prompt & Play` YouTube channel.
4. **Create Desktop OAuth Credentials:**
   - Go to **Clients / Credentials -> Create Credentials -> OAuth client ID**.
   - Application type: **Desktop app** -> Create -> **Download JSON**.
   - Save the downloaded file as:
     `/home/ved-kumar/Documents/AI_EDITOR/automation/client_secret.json`
     *(This file is already in `.gitignore` so it will never be committed to GitHub.)*
5. **Authorize once locally:**
   ```bash
   /home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python automation/auth_youtube.py
   ```
   Sign in with your YouTube channel account -> saves `automation/token.json` (also gitignored).
6. **Test safely with `--dry-run`:**
   ```bash
   /home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python automation/youtube_comment_bot.py --dry-run
   ```
7. **Run live:**
   ```bash
   /home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python automation/youtube_comment_bot.py
   ```

## Adding New Keyword Triggers for Future Shorts
Edit `automation/comment_triggers.json` and add a new object to `"triggers"` (e.g. `"keywords": ["gpu"]` or `"keywords": ["tools"]`). Leave `"video_id": "*"` to scan your latest 10 uploads automatically, or put a specific YouTube video ID.

## Running Automatically Every 15 Minutes (Pick Either)
- **Option A — 24/7 Free Cloud (GitHub Actions):**
  1. Run `base64 -w0 automation/token.json` and copy the output.
  2. In your GitHub repo (`Settings -> Secrets and variables -> Actions`), add a repository secret named `YOUTUBE_TOKEN_B64`.
  3. Enable the workflow `.github/workflows/youtube_comment_bot.yml` (runs every 15 minutes even when your laptop is off!).
- **Option B — Local Cron / Antigravity `/schedule`:**
  Run `youtube_comment_bot.py` on a recurring schedule right on your Linux machine.
