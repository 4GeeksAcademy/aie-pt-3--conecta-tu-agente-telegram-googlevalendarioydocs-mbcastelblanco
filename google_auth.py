#!/usr/bin/env python3
"""Generate OAuth authorization URL for Google Docs + Calendar."""

import json
import os
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

CREDENTIALS_PATH = "/root/.openclaw/credentials/google.json"
SCOPES = [
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/calendar.events",
]

with open(CREDENTIALS_PATH) as f:
    client_config = json.load(f)

flow = InstalledAppFlow.from_client_config(
    client_config,
    scopes=SCOPES,
    redirect_uri="urn:ietf:wg:oauth:2.0:oob",
)

auth_url, _ = flow.authorization_url(
    access_type="offline",
    include_granted_scopes="true",
    prompt="consent",
)

print("auth_url:" + auth_url)