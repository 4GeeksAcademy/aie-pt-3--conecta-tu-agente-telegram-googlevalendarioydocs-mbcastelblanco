#!/usr/bin/env python3
"""OAuth via localhost server — compatible with Google's new OAuth policies."""

import json, os, sys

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

# This launches a local server on localhost:8080 and opens the browser
creds = flow.run_local_server(port=8080, open_browser=False)

# Save token
with open(TOKEN_PATH, "w") as f:
    f.write(creds.to_json())

print("\n✅ Token guardado en:", TOKEN_PATH)
print("   Email:", creds.id_token.get("email", "desconocido") if creds.id_token else "N/A")