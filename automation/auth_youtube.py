"""One-time OAuth 2.0 setup for YouTube Data API v3 comment auto-replies.

Usage:
    /home/ved-kumar/Documents/AI_EDITOR/.venv/bin/python automation/auth_youtube.py
"""
import base64
import os
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CLIENT_SECRET = os.path.join(BASE_DIR, "client_secret.json")
TOKEN_FILE = os.path.join(BASE_DIR, "token.json")


def main():
    if not os.path.exists(CLIENT_SECRET):
        raise FileNotFoundError(
            f"Missing {CLIENT_SECRET}.\n"
            "Follow automation/README.md to download your free Desktop OAuth client JSON "
            "from Google Cloud Console and save it as automation/client_secret.json."
        )

    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
    creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
    with open(TOKEN_FILE, "w", encoding="utf-8") as f:
        f.write(creds.to_json())

    print(f"\nSaved OAuth token to: {TOKEN_FILE} (gitignored, safe!)")
    b64 = base64.b64encode(creds.to_json().encode("utf-8")).decode("ascii")
    print("\nOptional — for 24/7 free GitHub Actions automation:")
    print("Add a repository secret named YOUTUBE_TOKEN_B64 with this value:")
    print(b64[:48] + "... (run `base64 -w0 automation/token.json` when ready to copy)")


if __name__ == "__main__":
    main()
