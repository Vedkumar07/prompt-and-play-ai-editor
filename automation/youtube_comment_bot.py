"""Free YouTube Comment Keyword Auto-Replier (YouTube Data API v3).

Features:
- 100% free within YouTube Data API v3's 10,000 daily quota units.
- Detects whole-word keyword triggers (e.g. "RALLY") on configured videos or latest uploads.
- Rotates natural human reply variations to stay spam-safe.
- Skips comments you already replied to (both via local state AND live thread inspection).
- Supports --dry-run to preview matches safely before posting.

Usage:
    /home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python automation/youtube_comment_bot.py --dry-run
    /home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python automation/youtube_comment_bot.py
"""
import argparse
import base64
import hashlib
import json
import os
import re
import time
from datetime import datetime, timezone

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TOKEN_FILE = os.path.join(BASE_DIR, "token.json")
TRIGGERS_FILE = os.path.join(BASE_DIR, "comment_triggers.json")
STATE_FILE = os.path.join(BASE_DIR, "replied_ids.json")


def load_credentials():
    """Load OAuth credentials from automation/token.json or YOUTUBE_TOKEN_B64 env var."""
    creds = None
    env_b64 = os.environ.get("YOUTUBE_TOKEN_B64", "").strip()
    if env_b64:
        token_json = base64.b64decode(env_b64).decode("utf-8")
        creds = Credentials.from_authorized_user_info(json.loads(token_json), SCOPES)
    elif os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    else:
        raise FileNotFoundError(
            f"No OAuth token found at {TOKEN_FILE} (and YOUTUBE_TOKEN_B64 not set).\n"
            "Run: /home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python automation/auth_youtube.py"
        )

    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        if not env_b64:
            with open(TOKEN_FILE, "w", encoding="utf-8") as f:
                f.write(creds.to_json())
    return creds


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"replied": {}}


def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def get_my_channel_info(yt):
    resp = yt.channels().list(part="id,contentDetails,snippet", mine=True).execute()
    items = resp.get("items", [])
    if not items:
        raise RuntimeError("No YouTube channel found for the authorized Google account.")
    ch = items[0]
    return (
        ch["id"],
        ch["snippet"]["title"],
        ch["contentDetails"]["relatedPlaylists"]["uploads"],
    )


def get_recent_video_ids(yt, uploads_playlist_id, limit=10):
    resp = yt.playlistItems().list(
        part="contentDetails",
        playlistId=uploads_playlist_id,
        maxResults=min(limit, 50),
    ).execute()
    return [it["contentDetails"]["videoId"] for it in resp.get("items", [])]


def matches_keywords(text, keywords):
    clean = text.lower()
    for kw in keywords:
        if re.search(rf"\b{re.escape(kw.lower())}\b", clean):
            return kw
    return None


def pick_reply(comment_id, replies):
    idx = int(hashlib.sha256(comment_id.encode("utf-8")).hexdigest(), 16) % len(replies)
    return replies[idx]


def main():
    ap = argparse.ArgumentParser(description="YouTube Comment Keyword Auto-Replier")
    ap.add_argument("--dry-run", action="store_true", help="Preview matching comments without posting replies")
    ap.add_argument("--max-replies", type=int, default=15, help="Safety cap on replies per run (default: 15)")
    args = ap.parse_args()

    with open(TRIGGERS_FILE, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    state = load_state()
    replied_map = state.setdefault("replied", {})

    creds = load_credentials()
    yt = build("youtube", "v3", credentials=creds)

    my_channel_id, my_channel_name, uploads_pid = get_my_channel_info(yt)
    print(f"[{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}] Connected to channel: {my_channel_name} ({my_channel_id})")

    recent_videos = get_recent_video_ids(yt, uploads_pid, cfg.get("check_latest_videos", 10))
    print(f"Scanning {len(recent_videos)} recent video(s)...")

    replies_sent = 0
    for trig in cfg.get("triggers", []):
        target_vid = trig.get("video_id", "*")
        video_ids = recent_videos if target_vid == "*" else [target_vid]
        keywords = trig.get("keywords", [])
        reply_pool = trig.get("replies", [])
        if not keywords or not reply_pool:
            continue

        for vid in video_ids:
            if replies_sent >= args.max_replies:
                break
            try:
                resp = yt.commentThreads().list(
                    part="snippet,replies",
                    videoId=vid,
                    maxResults=min(cfg.get("max_comments_per_video", 50), 100),
                    order="time",
                    textFormat="plainText",
                ).execute()
            except HttpError as e:
                print(f"  [WARN] Could not read comments for video {vid}: {e}")
                continue

            for item in resp.get("items", []):
                if replies_sent >= args.max_replies:
                    break
                top = item["snippet"]["topLevelComment"]
                cid = top["id"]
                snip = top["snippet"]
                author = snip.get("authorDisplayName", "viewer")
                author_ch = snip.get("authorChannelId", {}).get("value", "")
                text = snip.get("textDisplay", "")

                # Skip our own comments or already-replied IDs
                if author_ch == my_channel_id or cid in replied_map:
                    continue

                # Also skip if our channel already replied manually in this thread!
                existing_replies = item.get("replies", {}).get("comments", [])
                already_manual = any(
                    r["snippet"].get("authorChannelId", {}).get("value") == my_channel_id
                    for r in existing_replies
                )
                if already_manual:
                    replied_map[cid] = {"video": vid, "author": author, "mode": "manual_detected"}
                    continue

                hit = matches_keywords(text, keywords)
                if not hit:
                    continue

                reply_text = pick_reply(cid, reply_pool)
                print(f"  [MATCH '{hit}'] video={vid} | {author}: {text!r}")

                if args.dry_run:
                    print(f"    -> [DRY RUN] Would reply: {reply_text[:90]}...")
                    replies_sent += 1
                    continue

                try:
                    yt.comments().insert(
                        part="snippet",
                        body={
                            "snippet": {
                                "parentId": cid,
                                "textOriginal": reply_text,
                            }
                        },
                    ).execute()
                    replied_map[cid] = {
                        "video": vid,
                        "author": author,
                        "keyword": hit,
                        "replied_at": datetime.now(timezone.utc).isoformat(),
                    }
                    replies_sent += 1
                    print(f"    -> Replied cleanly to {author}!")
                    time.sleep(1.5)  # Polite pacing
                except HttpError as e:
                    print(f"    -> [ERROR] Failed to reply to {cid}: {e}")

    if not args.dry_run:
        save_state(state)
    print(f"Done. Total replies {'previewed' if args.dry_run else 'posted'}: {replies_sent}")


if __name__ == "__main__":
    main()
