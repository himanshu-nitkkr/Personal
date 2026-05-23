# Email Triage

A privacy-first Gmail triage pipeline that runs entirely on your Mac. Pulls recent mail via the official Gmail API, classifies each message with a **local LLM** (Llama 3.1 70B via Ollama), applies Gmail labels, and writes a digest.

No email content ever leaves your machine.

## What it does (Phase 1)

1. Pulls recent unread mail from your Gmail inbox.
2. For each message, asks the local LLM to assign a category and a one-line reason.
3. Applies a Gmail label under `Triage/<Category>` (creates labels if needed).
4. Writes a Markdown digest to `data/digest-YYYY-MM-DD.md` and prints it to the console.

Categories: `Urgent`, `Work`, `Personal`, `Bills`, `Newsletter`, `Promo`, `Other`.

## Phase 2 (planned)

- WhatsApp delivery of the digest summary. See [ROADMAP.md](ROADMAP.md) for options and tradeoffs.
- Scheduled runs (`launchd` on macOS).

---

## One-time setup on Mac M2 Max

### 1. Install Ollama and pull the model

```bash
# Install Ollama (or download from https://ollama.com)
brew install ollama

# Start the Ollama service (runs as a background daemon)
brew services start ollama

# Pull Llama 3.1 70B — ~40 GB download, will use ~40 GB unified memory at Q4_K_M
ollama pull llama3.1:70b

# Sanity check
ollama run llama3.1:70b "Say hello in one word."
```

> Speed expectation on M2 Max 64 GB: ~5–8 tokens/sec. Fine for batch triage. If you want faster turnaround for testing, also pull `llama3.1:8b` and swap the model name in `config/settings.json`.

### 2. Create Google Cloud project + OAuth credentials

1. Go to https://console.cloud.google.com/ and create a new project (e.g., `email-triage`).
2. Enable the **Gmail API**: APIs & Services → Library → search "Gmail API" → Enable.
3. Configure the OAuth consent screen:
   - User type: **External**
   - App name: `Email Triage`
   - User support email: your Gmail
   - Add yourself as a **Test user** (so you don't need app verification)
   - Scopes: add `https://www.googleapis.com/auth/gmail.modify`
4. Create credentials:
   - APIs & Services → Credentials → Create Credentials → **OAuth client ID**
   - Application type: **Desktop app**
   - Download the JSON.
5. Move the downloaded file to `config/credentials.json` in this folder.

### 3. Python environment

```bash
cd "email triage"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 4. First-run OAuth handshake

```bash
python src/triage.py --hours 24 --dry-run
```

On first run, a browser window opens for Google consent. After you grant access, a `config/token.json` is cached locally; subsequent runs don't prompt.

---

## Usage

```bash
# Triage the last 24 hours of unread mail
python src/triage.py --hours 24

# Triage at most 20 messages, don't actually apply labels
python src/triage.py --hours 24 --max 20 --dry-run

# Custom time window
python src/triage.py --hours 6
```

Output:
- Console: a short digest grouped by category.
- File: `data/digest-YYYY-MM-DD.md` with the full digest (gitignored).
- Gmail: labels applied under `Triage/<Category>`.

## Configuration

Edit `config/settings.json` (created on first run) to change:
- `ollama_url` — default `http://localhost:11434`
- `model` — default `llama3.1:70b`. Swap to `llama3.1:8b` for fast iteration.
- `categories` — the category list (must match prompt in `src/llm.py`).
- `gmail_query` — Gmail search query used to pull messages. Default: `is:unread newer_than:1d`.

## Security notes

- `config/credentials.json` and `config/token.json` are gitignored. **Do not commit them.**
- `data/` (digests) and `logs/` are gitignored too, since digests may contain quoted email content.
- The OAuth scope used is `gmail.modify` (read messages + apply labels). It does **not** grant send-mail permission.
- All inference is local — no email content is sent over the network except to Gmail itself (which already has it).
