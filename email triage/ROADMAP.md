# Roadmap

## Phase 1 — done

- Pull recent Gmail via API.
- Classify each message with a local LLM (Ollama / Llama 3.1).
- Apply `Triage/<Category>` labels in Gmail.
- Write a Markdown digest to `data/`.

## Phase 2 — WhatsApp digest delivery

Goal: after each triage run, push the digest to my WhatsApp as a message I can read on phone.

There is no clean, official, free path for this. The four realistic options:

### Option A — Twilio WhatsApp Business API (official, paid)
- Anthropic-style official: stable, reliable, supported by Meta/Twilio.
- Requires a Twilio account, a WhatsApp Business sender (template approval for outbound to your own number), and per-message cost (~$0.005–0.05 depending on region).
- Best fit if I want this to "just work" reliably and don't mind a few dollars/month.
- Implementation: ~30 lines using `twilio` Python SDK; one POST after digest generation.

### Option B — Self-hosted via `whatsapp-web.js` (unofficial, ToS-grey)
- Spins up a headless Chromium that logs into WhatsApp Web with QR scan.
- Free, but: violates WhatsApp ToS, account ban risk (low for personal low-volume use but non-zero), session breaks if WhatsApp Web logs out.
- Node.js library; would need a small Node sidecar that the Python pipeline POSTs to over localhost.

### Option C — `pywhatkit` (Python, unofficial, ToS-grey)
- Opens WhatsApp Web in a browser tab and sends a scheduled message.
- Even more fragile than B (depends on UI automation). Not recommended.

### Option D — Use a different channel instead
- **Signal** has an official `signal-cli` daemon, runs locally, MIT licensed, no ToS issues. Almost the same UX.
- **iMessage** via macOS AppleScript (works only when sending to yourself or contacts; Mac-only).
- **Telegram** has a real bot API, free, no review, ~5 lines of code. Trade off: requires a separate app.
- **Email yourself** the digest (use Gmail API since we already have it). Zero new dependencies.

### Recommendation when we get there

Default to **Option A (Twilio)** if WhatsApp specifically is non-negotiable.
Strongly consider **Telegram** or **emailing yourself** instead — both are free, official, and a fraction of the code.

## Phase 3 — scheduled runs

On macOS, use `launchd` (not cron — cron exists but launchd is the supported way and survives sleep/wake correctly).

```
~/Library/LaunchAgents/com.local.email-triage.plist
```

Schedule: every 2 hours during waking hours, or once at 8am for a morning digest. To be decided based on Phase 1 experience.

## Phase 4 — quality improvements (open)

- Sender allowlist / blocklist that short-circuits classification for known senders (cheaper, faster, more consistent).
- Per-sender memory: remember how a sender was classified previously and use it as a prior.
- Auto-archive `Promo` and `Newsletter` after labeling, opt-in.
- Auto-draft replies for `Personal` / `Work` messages that look like questions. Phase 4 only — requires upgrading the OAuth scope from `gmail.modify` to include compose, and a careful review prompt.
