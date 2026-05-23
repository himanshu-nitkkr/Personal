"""Top-level CLI: fetch -> classify -> label -> digest.

Usage:
    python src/triage.py --hours 24
    python src/triage.py --hours 6 --max 30 --dry-run
    python src/triage.py --model llama3.1:8b   # use fast model for iteration

All processing is local. Email content is sent only to Gmail (where it
already exists) and to Ollama (localhost).
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path

# Allow running as `python src/triage.py` without packaging.
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from gmail_client import Email, GmailClient  # noqa: E402
from llm import Classification, OllamaClient  # noqa: E402

DEFAULT_SETTINGS = {
    "ollama_url": "http://localhost:11434",
    "model": "llama3.1:70b",
    "fast_model": "llama3.1:8b",
    "gmail_query": "is:unread newer_than:1d",
    "label_prefix": "Triage",
    "categories": ["Urgent", "Work", "Personal", "Bills", "Newsletter", "Promo", "Other"],
    "max_body_chars": 4000,
    "request_timeout_seconds": 120,
}


@dataclass
class TriagedItem:
    id: str
    sender: str
    subject: str
    date: str
    category: str
    confidence: float
    reason: str


def load_settings(config_dir: Path) -> dict:
    settings_path = config_dir / "settings.json"
    if not settings_path.exists():
        settings_path.write_text(json.dumps(DEFAULT_SETTINGS, indent=2))
        return DEFAULT_SETTINGS
    return {**DEFAULT_SETTINGS, **json.loads(settings_path.read_text())}


def build_query(base_query: str, hours: int) -> str:
    # If caller hardcoded a newer_than, respect it. Otherwise inject our window.
    if "newer_than:" in base_query:
        return base_query
    return f"{base_query} newer_than:{hours}h"


def run(args: argparse.Namespace) -> int:
    root = Path(__file__).resolve().parent.parent
    config_dir = root / "config"
    data_dir = root / "data"
    data_dir.mkdir(exist_ok=True)

    settings = load_settings(config_dir)
    model = args.model or settings["model"]

    print(f"→ Settings: model={model}, label_prefix={settings['label_prefix']}, dry_run={args.dry_run}")

    # 1. Health-check Ollama before doing OAuth work.
    llm = OllamaClient(
        base_url=settings["ollama_url"],
        model=model,
        timeout_seconds=settings["request_timeout_seconds"],
    )
    llm.health_check()
    print(f"  Ollama reachable, model '{model}' available.")

    # 2. Gmail auth + fetch.
    gmail = GmailClient(config_dir=config_dir)
    query = build_query(settings["gmail_query"], args.hours)
    print(f"→ Gmail query: {query}")
    ids = gmail.search(query, max_results=args.max)
    if not ids:
        print("  No matching messages. Done.")
        return 0
    print(f"  Found {len(ids)} message(s). Fetching…")
    emails: list[Email] = gmail.fetch_many(ids)

    # 3. Classify each.
    items: list[TriagedItem] = []
    for i, email in enumerate(emails, 1):
        body = (email.body or email.snippet)[: settings["max_body_chars"]]
        print(f"  [{i}/{len(emails)}] {_short(email.sender)} — {_short(email.subject)} …", end="", flush=True)
        try:
            cls: Classification = llm.classify(
                email_subject=email.subject,
                email_from=email.sender,
                email_body=body,
                categories=settings["categories"],
            )
        except Exception as e:
            print(f"  classify failed: {e}")
            cls = Classification(category="Other", confidence=0.0, reason=f"classify error: {e}")
        items.append(
            TriagedItem(
                id=email.id,
                sender=email.sender,
                subject=email.subject,
                date=email.date,
                category=cls.category,
                confidence=cls.confidence,
                reason=cls.reason,
            )
        )
        print(f" → {cls.category} ({cls.confidence:.2f})")

    # 4. Apply labels.
    if args.dry_run:
        print("→ Dry run, skipping label application.")
    else:
        print("→ Applying labels…")
        for item in items:
            label_name = f"{settings['label_prefix']}/{item.category}"
            try:
                gmail.apply_label(item.id, label_name)
            except Exception as e:
                print(f"  failed to label {item.id} as {label_name}: {e}")

    # 5. Digest.
    print("→ Generating digest…")
    try:
        digest_md = llm.digest([asdict(i) for i in items])
    except Exception as e:
        digest_md = f"# Digest generation failed\n\n{e}\n\nClassified items:\n\n" + json.dumps(
            [asdict(i) for i in items], indent=2, ensure_ascii=False
        )

    out_path = data_dir / f"digest-{datetime.now().strftime('%Y-%m-%d-%H%M')}.md"
    out_path.write_text(digest_md, encoding="utf-8")
    print(f"  Wrote {out_path}")
    print()
    print("=" * 72)
    print(digest_md)
    print("=" * 72)
    return 0


def _short(s: str, n: int = 50) -> str:
    s = s or ""
    return s if len(s) <= n else s[: n - 1] + "…"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Triage recent Gmail messages with a local LLM.")
    p.add_argument("--hours", type=int, default=24, help="Look back this many hours (default: 24).")
    p.add_argument("--max", type=int, default=50, help="Max messages to process (default: 50).")
    p.add_argument("--dry-run", action="store_true", help="Classify and digest but don't apply Gmail labels.")
    p.add_argument("--model", type=str, default=None, help="Override the Ollama model (e.g. llama3.1:8b for speed).")
    return p.parse_args(argv)


if __name__ == "__main__":
    sys.exit(run(parse_args()))
