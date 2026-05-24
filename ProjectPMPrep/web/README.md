# Loop — AI PM Prep (web v1.1)

Minimal local Streamlit app for **Quick Practice** mode: pick an AI-PM interview question, **speak or type** your answer, get an interviewer-style read + rubric feedback streamed back.

This is intentionally small. No auth, no DB, no Live Mock. The grader prompt and rubric live in `../grader/` and are the canonical source — this app just provides a UI around them.

## What v1.1 added
- **Voice input** via `st.audio_input` → audio bytes sent directly to Gemini (no separate Whisper)
- **Streaming output** — verdict appears word-by-word as the model generates
- **Plain-language interviewer verdict at the top** — would you advance? what's the one fix? Then the technical rubric below

## Setup (one time)

```bash
cd ProjectPMPrep/web
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Then either:
- copy `.env.example` to `.env` and paste your key, **or**
- skip the file and paste the key into the sidebar each session.

Get a **free** API key at https://aistudio.google.com → "Get API key". The free tier covers light personal use (rate-limited per minute and per day). Note: Google's free tier may use your inputs for training — don't paste anything confidential. Switch to the paid tier for data-private usage.

## Run

```bash
.venv/bin/streamlit run app.py
```

Streamlit opens http://localhost:8501 in your browser.

## How it works

- `app.py` — Streamlit UI (single file)
- `questions.py` — 6 hand-picked seed questions across AI-PM categories
- Calls `../grader/grader-prompt.md` at runtime — edits to the markdown are picked up on the next grade (clear Streamlit cache from the menu if needed)
- Model: `gemini-2.5-flash` (free tier). Change to `gemini-2.5-pro` in `app.py` if/when you enable billing.

## What's not in v1 (deliberately)

- Voice input (Whisper)
- Live Mock mode (back-and-forth interviewer with follow-ups)
- Story Bank
- User accounts, history, streaks
- Payments
- Deployment — local only

These are the next increments. v1's job is to make the grader feel real and pressure-test it on 5–10 actual answers.
