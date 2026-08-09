#!/usr/bin/env python3
"""Generate OAuth URL with localhost redirect — user pastes back the full redirect URL."""

import json
from urllib.parse import urlparse, parse_qs
from google_auth_oauthlib.flow import InstalledAppFlow

CREDENTIALS_PATH = "/root/.openclaw/credentials/google.json"
TOKEN_PATH = "/root/.openclaw/credentials/google_token.json"
SCOPES = [
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/calendar.events",
]

flow = InstalledAppFlow.from_client_config(
    json.load(open(CREDENTIALS_PATH)),
    scopes=SCOPES,
)

auth_url, _ = flow.authorization_url(
    access_type="offline",
    include_granted_scopes="true",
    prompt="consent",
)

print("auth_url:" + auth_url)
print()
print("redirect_uri: http://localhost")