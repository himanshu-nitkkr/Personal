"""Gmail OAuth, fetch, and labeling.

All network calls go to Google's Gmail API only. No email content leaves
the machine for any other destination.
"""

from __future__ import annotations

import base64
import os
from dataclasses import dataclass
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Iterable

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]


@dataclass
class Email:
    id: str
    thread_id: str
    sender: str
    subject: str
    snippet: str
    body: str
    date: str  # RFC 2822 string from the Date header
    label_ids: list[str]


class GmailClient:
    def __init__(self, config_dir: Path):
        self.config_dir = config_dir
        self.credentials_path = config_dir / "credentials.json"
        self.token_path = config_dir / "token.json"
        self._service = None
        self._label_cache: dict[str, str] = {}  # name -> label id

    # ---------- auth ----------

    def _load_creds(self) -> Credentials:
        creds: Credentials | None = None
        if self.token_path.exists():
            creds = Credentials.from_authorized_user_file(str(self.token_path), SCOPES)

        if creds and creds.valid:
            return creds

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            self.token_path.write_text(creds.to_json())
            return creds

        if not self.credentials_path.exists():
            raise FileNotFoundError(
                f"Missing {self.credentials_path}. See README step 2 to create "
                "an OAuth client and download credentials.json."
            )

        flow = InstalledAppFlow.from_client_secrets_file(
            str(self.credentials_path), SCOPES
        )
        creds = flow.run_local_server(port=0)
        self.token_path.write_text(creds.to_json())
        return creds

    @property
    def service(self):
        if self._service is None:
            self._service = build("gmail", "v1", credentials=self._load_creds(), cache_discovery=False)
        return self._service

    # ---------- fetch ----------

    def search(self, query: str, max_results: int = 100) -> list[str]:
        """Return message IDs matching a Gmail search query."""
        ids: list[str] = []
        page_token: str | None = None
        while len(ids) < max_results:
            resp = (
                self.service.users()
                .messages()
                .list(
                    userId="me",
                    q=query,
                    pageToken=page_token,
                    maxResults=min(100, max_results - len(ids)),
                )
                .execute()
            )
            for m in resp.get("messages", []):
                ids.append(m["id"])
            page_token = resp.get("nextPageToken")
            if not page_token:
                break
        return ids

    def fetch(self, message_id: str) -> Email:
        msg = (
            self.service.users()
            .messages()
            .get(userId="me", id=message_id, format="full")
            .execute()
        )
        headers = {h["name"].lower(): h["value"] for h in msg["payload"].get("headers", [])}
        body = _extract_plain_body(msg["payload"])
        return Email(
            id=msg["id"],
            thread_id=msg["threadId"],
            sender=headers.get("from", ""),
            subject=headers.get("subject", "(no subject)"),
            snippet=msg.get("snippet", ""),
            body=body,
            date=headers.get("date", ""),
            label_ids=msg.get("labelIds", []),
        )

    def fetch_many(self, ids: Iterable[str]) -> list[Email]:
        return [self.fetch(i) for i in ids]

    # ---------- labels ----------

    def _refresh_label_cache(self) -> None:
        resp = self.service.users().labels().list(userId="me").execute()
        self._label_cache = {lbl["name"]: lbl["id"] for lbl in resp.get("labels", [])}

    def ensure_label(self, name: str) -> str:
        """Return the label ID for `name`, creating it if missing. Idempotent."""
        if not self._label_cache:
            self._refresh_label_cache()
        if name in self._label_cache:
            return self._label_cache[name]

        created = (
            self.service.users()
            .labels()
            .create(
                userId="me",
                body={
                    "name": name,
                    "labelListVisibility": "labelShow",
                    "messageListVisibility": "show",
                },
            )
            .execute()
        )
        self._label_cache[name] = created["id"]
        return created["id"]

    def apply_label(self, message_id: str, label_name: str) -> None:
        label_id = self.ensure_label(label_name)
        self.service.users().messages().modify(
            userId="me",
            id=message_id,
            body={"addLabelIds": [label_id]},
        ).execute()


def _extract_plain_body(payload: dict) -> str:
    """Walk the MIME tree and return the first text/plain body found.

    Falls back to text/html stripped of tags if no plain part exists.
    """
    if payload.get("mimeType") == "text/plain":
        return _decode(payload.get("body", {}))

    parts = payload.get("parts") or []
    for part in parts:
        if part.get("mimeType") == "text/plain":
            return _decode(part.get("body", {}))

    for part in parts:
        nested = _extract_plain_body(part)
        if nested:
            return nested

    for part in parts:
        if part.get("mimeType") == "text/html":
            return _strip_html(_decode(part.get("body", {})))

    if payload.get("mimeType") == "text/html":
        return _strip_html(_decode(payload.get("body", {})))

    return ""


def _decode(body: dict) -> str:
    data = body.get("data", "")
    if not data:
        return ""
    raw = base64.urlsafe_b64decode(data.encode("utf-8"))
    try:
        return raw.decode("utf-8", errors="replace")
    except Exception:
        return raw.decode("latin-1", errors="replace")


def _strip_html(html: str) -> str:
    import re
    text = re.sub(r"<script[^>]*>.*?</script>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()
