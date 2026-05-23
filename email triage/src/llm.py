"""Local LLM (Ollama) classifier and digest summarizer.

Calls a model running on localhost via Ollama's HTTP API. No data leaves
the machine.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

import httpx


@dataclass
class Classification:
    category: str
    confidence: float
    reason: str


CLASSIFY_SYSTEM_PROMPT = """You are an email triage assistant. Classify a single email into exactly one category.

Respond ONLY with a JSON object of the form:
{"category": "<one of the allowed categories>", "confidence": <0.0-1.0>, "reason": "<one short sentence>"}

Category definitions:
- Urgent: Time-sensitive personal or work matter requiring action within 24h (security alerts, package delivery problems, urgent personal messages from real humans).
- Work: Work-related correspondence from colleagues, clients, work systems.
- Personal: Personal correspondence from real humans (friends, family, individual senders not from automated systems).
- Bills: Bills, invoices, payment confirmations, bank statements, financial account notifications.
- Newsletter: Subscription content, regular digests, blog posts, mailing lists you've subscribed to.
- Promo: Marketing, promotional offers, sales, coupons, unsolicited product pitches.
- Other: Anything that doesn't clearly fit above.

When two categories overlap, prefer the more actionable one (Urgent > Bills > Personal > Work > Newsletter > Promo > Other).
"""


DIGEST_SYSTEM_PROMPT = """You write a tight daily email digest. Given a JSON list of classified emails, produce a short Markdown summary.

Structure:
1. Top-level "Top items" bullet list (max 5 bullets) of anything actionable or genuinely important.
2. One section per non-empty category, in this order: Urgent, Bills, Personal, Work, Newsletter, Promo, Other.
3. Within each section, list emails as "- **From** — Subject: one-line gist."
4. Skip categories with zero items entirely.
5. Be terse. No filler, no greetings, no preamble. Start directly with "## Top items".
"""


class OllamaClient:
    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        model: str = "llama3.1:70b",
        timeout_seconds: float = 120.0,
    ):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout_seconds

    def _chat(self, messages: list[dict[str, str]], json_mode: bool = False) -> str:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {"temperature": 0.2},
        }
        if json_mode:
            payload["format"] = "json"

        with httpx.Client(timeout=self.timeout) as client:
            r = client.post(f"{self.base_url}/api/chat", json=payload)
            r.raise_for_status()
            data = r.json()
        return data["message"]["content"]

    def classify(self, email_subject: str, email_from: str, email_body: str, categories: list[str]) -> Classification:
        user_msg = (
            f"Allowed categories: {', '.join(categories)}\n\n"
            f"From: {email_from}\n"
            f"Subject: {email_subject}\n\n"
            f"Body:\n{email_body}\n"
        )
        raw = self._chat(
            [
                {"role": "system", "content": CLASSIFY_SYSTEM_PROMPT},
                {"role": "user", "content": user_msg},
            ],
            json_mode=True,
        )
        return _parse_classification(raw, categories)

    def digest(self, classified: list[dict[str, Any]]) -> str:
        user_msg = "Classified emails:\n\n" + json.dumps(classified, indent=2, ensure_ascii=False)
        return self._chat(
            [
                {"role": "system", "content": DIGEST_SYSTEM_PROMPT},
                {"role": "user", "content": user_msg},
            ],
            json_mode=False,
        )

    def health_check(self) -> None:
        """Raise a clear error if Ollama isn't reachable or the model isn't pulled."""
        with httpx.Client(timeout=5.0) as client:
            try:
                r = client.get(f"{self.base_url}/api/tags")
                r.raise_for_status()
            except httpx.HTTPError as e:
                raise RuntimeError(
                    f"Cannot reach Ollama at {self.base_url}. Is it running? "
                    f"Try `brew services start ollama`. ({e})"
                ) from e
            tags = r.json().get("models", [])
            names = {m.get("name", "") for m in tags}
            if self.model not in names and f"{self.model}:latest" not in names:
                raise RuntimeError(
                    f"Model '{self.model}' not found in Ollama. "
                    f"Run `ollama pull {self.model}`. Available: {sorted(names)}"
                )


def _parse_classification(raw: str, categories: list[str]) -> Classification:
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError:
        return Classification(category="Other", confidence=0.0, reason=f"unparseable LLM output: {raw[:120]}")

    category = str(obj.get("category", "Other"))
    if category not in categories:
        category = "Other"

    try:
        confidence = float(obj.get("confidence", 0.0))
    except (TypeError, ValueError):
        confidence = 0.0
    confidence = max(0.0, min(1.0, confidence))

    reason = str(obj.get("reason", ""))[:240]
    return Classification(category=category, confidence=confidence, reason=reason)
