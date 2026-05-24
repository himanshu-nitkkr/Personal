# ProjectPMPrep — Session Resume

> **Snapshot taken: 2026-05-24.** Read this first to pick up where we left off. Designed so any LLM (Claude, Gemini, GPT, Copilot, etc.) can restore full context in one read.

---

## ⚡ TL;DR in 30 seconds

**What:** "Loop" / "OfferLoop" — a web app for **AI PM interview prep**. Wedge positioning: AI-PM questions for OpenAI / Anthropic / Meta GenAI / Microsoft AI roles. Voice-first practice with rubric-grade AI feedback.

**Founder:** Himanshu, PM @ Microsoft. Solo dev, web-first, cold-start. Moonlight project on personal hardware in `~/personal/ProjectPMPrep`.

**Current state (v1.1, working locally):**
- Streamlit app runs at `localhost:8501` via `web/`
- Voice input (browser mic) → Gemini 2.5 Flash transcribes + grades in one call
- Streaming output: plain-English "interviewer's read" verdict at the top, then 4-axis rubric below
- Grader rubric, prompt, and 3 calibration anchors live as markdown in `grader/` — the canonical source of truth
- Free to run (Gemini Flash free tier; no other costs)

**The single most important open question:** Is the grader's output *good*? The brainstorm says verbatim: *"If grading isn't better than her PM friend's feedback, the entire business is dead."* This has not been pressure-tested yet on real answers.

---

## 🚀 Suggested first message to the new LLM session

> "Read these three files and tell me what's done, what's pending, and what to do next:
> 1. `ProjectPMPrep/SESSION_RESUME.md` (this file — start here)
> 2. `ProjectPMPrep/aipm-prep-brainstorm.md` (full strategic context — 18 sections)
> 3. `ProjectPMPrep/grader/README.md` (grader v1 doc — what the rubric is and how to test it)
>
> Then suggest the single highest-leverage next move."

---

## 📦 File index

```
ProjectPMPrep/
├── SESSION_RESUME.md              ← this file
├── aipm-prep-brainstorm.md        ← 18-section strategic brainstorm (the bible)
├── grader/                        ← canonical grader artifacts (no code — markdown only)
│   ├── README.md                  ← how to test the grader manually
│   ├── rubric.md                  ← 4-axis 1–5 rubric, gating rules, edge cases
│   ├── grader-prompt.md           ← copy-paste-ready prompt sent to the LLM
│   └── example.md                 ← 3 calibration anchors (Weak / Strong / Off-topic)
└── web/                           ← Streamlit app (v1.1)
    ├── app.py                     ← single-file Streamlit UI (~150 lines)
    ├── questions.py               ← 6 hand-picked seed AI-PM questions
    ├── requirements.txt           ← streamlit, google-genai, python-dotenv
    ├── README.md                  ← setup + run instructions
    ├── .env.example               ← template for the GOOGLE_API_KEY env var
    ├── .gitignore                 ← excludes .venv/, .env, __pycache__
    └── .venv/                     ← Python venv (not in git, regenerable)
```

---

## 🧠 What this project is (the longer version)

A web app for PM interview prep, built for the AI era. **Two modes** are intended (only Quick Practice is built; Live Mock is deliberately deferred):

| Mode | What it is | Status |
|---|---|---|
| **Quick Practice** | One question → one answer → structured rubric feedback + model answer. ~$0/grade with Gemini Flash free tier. | ✅ v1.1 built |
| **Live Mock** | Real back-and-forth: AI asks question, listens to answer, asks follow-ups, probes weak spots. ~$2–4/session. | ❌ Deferred — needs Interviewer prompt first |

**Hero scenario** (from brainstorm §6): "Priya, MS PM, Anthropic loop in 12 days" — Day-1 diagnostic feedback is the conversion moment. If the grader feels worse than a PM friend's review, the business doesn't exist.

**Target pricing** (§9, when productized — not relevant for v1):
- Free: 3 Quick Practice + 1 diagnostic Live Mock
- $19.99/mo Prep (unlimited QP, 2 Live Mocks/week)
- $39 one-time Loop Pass (7 days unlimited)
- $99/yr Annual

**Distribution playbook** (§13): Reddit, Blind, LinkedIn weekly posts, SEO blog (target keywords: "Anthropic PM interview questions", "OpenAI PM interview prep"), Lenny's Slack, build-in-public on X. No TikTok needed.

---

## ✅ What's been built (v1.1 — 2026-05-24)

| Artifact | Where | Status |
|---|---|---|
| Strategic brainstorm | `aipm-prep-brainstorm.md` | Saved 2026-05-03 |
| Grader v1 (rubric + prompt + 3 anchors) | `grader/` | Committed `05caa63` |
| Streamlit app v1 (text input, basic) | `web/app.py` | Built locally, not committed yet |
| **v1.1 upgrades:** voice input, streaming, plain-English verdict at top | `web/app.py` + `grader/grader-prompt.md` | Built locally, not committed yet |
| Folder rename ProjectA → ProjectPMPrep | (whole folder) | Committed `9137355` |

**v1.1 specifically added:**
1. **Voice mode** (default) — `st.audio_input` records browser mic → sends bytes directly to Gemini → Gemini transcribes + grades in one call. No separate Whisper service needed.
2. **Streaming output** — `generate_content_stream`, rendered via `st.write_stream`. Response appears word-by-word.
3. **"The interviewer's read"** section at the top of the grader output — plain-English verdict (Strong / Borderline / Weak + Confidence), 2–3 sentences on how it would land in the room, and one specific "highest-leverage fix tomorrow." Technical rubric stays below.

---

## 🛠️ How to run it (verified working as of 2026-05-24)

### One-time setup
```bash
cd /Users/himanshubhatia/personal/ProjectPMPrep/web
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

### Each run
```bash
cd /Users/himanshubhatia/personal/ProjectPMPrep/web
.venv/bin/streamlit run app.py
```
Opens `http://localhost:8501` in browser.

### API key
- Get one **free** at `aistudio.google.com` → "Get API key" (use a **personal Google account**, not Microsoft)
- Either paste into sidebar each session (no persistence), or copy `.env.example` to `.env` and put the key in there
- Key format: starts with `AIza...`

### Picking a question
Dropdown shows 6 seed questions across categories: eval design, hallucination strategy, latency-cost, agent UX, model selection, failure-mode debugging.

### Switching to higher-quality model
- Default: `gemini-2.5-flash` (free)
- To use `gemini-2.5-pro`: enable billing on the GCP project that owns the API key, then change `MODEL = "gemini-2.5-flash"` to `MODEL = "gemini-2.5-pro"` in `web/app.py:18`
- Alternatively swap to Anthropic Claude — would require swapping `google-genai` for `anthropic` SDK (~15 min of work, ask the LLM)

---

## 🎯 Decisions made (and the why)

| Decision | Why | Where it can be changed |
|---|---|---|
| Folder name `ProjectPMPrep` | Renamed from placeholder `ProjectA` to reflect actual project | git mv |
| Stack: Python + Streamlit | Node.js not installed on machine; Streamlit ships UI with zero frontend code | `web/` directory |
| Single-file app | v1 — keep it boring | `web/app.py` |
| No auth, no DB, no payments | Local first-look only; would just be scaffolding noise | n/a |
| **Model: Gemini 2.5 Flash (free)** | Pro is paid-only on free tier (we hit a `limit: 0` error trying); Flash is genuinely capable for structured grading | `MODEL` constant in `web/app.py:18` |
| Voice mode default | Real interviews are verbal; typing was high cognitive load | Radio default in `app.py` |
| Audio sent directly to Gemini (no Whisper) | Gemini Flash is multimodal — handles audio natively. Adding Whisper is dead weight. | n/a |
| Plain-English verdict at top | User feedback: rubric was technical, not actionable. Now verdict comes first. | `grader/grader-prompt.md` OUTPUT FORMAT |
| Streaming output | Felt slow before — streaming gives perceived speed even at same total time | `generate_content_stream` in `app.py` |
| Grader markdown stays canonical | App reads `grader/grader-prompt.md` at runtime; markdown is the source of truth, code is the UI | regex extractor in `app.py:26` |
| 6 questions, not 20 | Enough to feel real; expanding to 20 is content work, doesn't unblock anything technical | `web/questions.py` |
| **No hiring probability %** | "27% chance of offer" sounds precise but is made up. Verdict + plain-English signal is honest. | `grader/grader-prompt.md` |

---

## ⛔ Deliberately deferred (do NOT propose to build these next)

These were considered and put aside for good reason. Reopen only when v1 quality is proven.

- **Live Mock mode** (back-and-forth interviewer with follow-ups) — needs the **Interviewer prompt** drafted first; that's the §16 "second highest-risk artifact" not yet written
- **Whisper integration as a separate service** — Gemini handles audio natively; this would be a regression
- **Authentication / user accounts** — single local user; no need
- **Database / persistence of past sessions** — premature
- **Payments / Stripe** — nothing to sell yet
- **Story Bank (behavioral question prep)** — out of v1 scope; the wedge is AI-PM questions, not behavioral
- **Production deployment (Vercel, etc.)** — local only until quality is proven
- **Polishing the UI** — it's a calibration tool right now, not a product
- **Hiring probability %** — explicitly rejected (made-up number)
- **More questions before validating grader quality** — adding content doesn't fix grading if grading is bad
- **Switching to OpenAI / Anthropic by default** — Gemini Flash is the free, working choice. Switch only if Gemini quality is insufficient after a real test.

---

## 🔥 The single most important next action

**Pressure-test grading quality on real answers.** Everything strategic downstream depends on this.

### Concrete test loop (1–2 hours of work)
1. Run the **3 existing calibration anchors** from `grader/example.md` through the app (text mode is fine for this; the anchors are already typed)
2. Check: do the per-axis scores match expected within ±1? Does the verdict match? Are the quotes contiguous and exact?
3. Also try **3 real PM answers**, recorded by voice:
   - Pick 3 questions from the dropdown you haven't seen
   - Speak cold answers, ~60–90 seconds each
   - First, score them yourself by hand (don't look at AI output)
   - Then compare your scores with the AI's
4. If you agree with the AI on at least 2 of 3, the grader is in the right zip code

### Decision tree after the test
| Outcome | What it means | What to do |
|---|---|---|
| ✅ Scores agree ≥ 2/3, plain-English verdict feels accurate | Grader works. Move on. | Share with 1 PM friend for second opinion. Then start drafting the Interviewer prompt. |
| ⚠️ Soft / generic / "could have come from ChatGPT" | Flash isn't harsh enough for grading | Try Gemini 2.5 Pro (needs billing) or Claude Sonnet 4.6 via Anthropic SDK |
| ❌ Bad with both Flash and Pro | The rubric or prompt is wrong, not the model | Add 5+ more calibration anchors per question type; rewrite the prompt with few-shot examples |
| 🎙️ Transcription off (quotes don't match what you said) | Audio quality or model issue | Re-record in quiet room; if still off, fall back to text input for now |

---

## 📋 Open strategic decisions (lower priority than grader test)

From §18 of the brainstorm, ordered by urgency:

- [ ] **Microsoft moonlighting policy check** — review before any public-facing step (landing page, social posts). AI-PM prep is non-competing but disclosure may be wise.
- [ ] **Draft the Interviewer system prompt** (§16) — the second make-or-break artifact, needed for Live Mock. Plain markdown like the grader; no code required to test.
- [ ] **Final name + domain** — working pick: "Loop" / "OfferLoop"
- [ ] **Single-target wedge company for launch** — Anthropic? OpenAI? Microsoft AI? (Pick ONE for first 6 months)
- [ ] **Competitive teardown** of Exponent, IGotAnOffer, Yangshun — find their gaps to position against
- [ ] **20 seed questions** across all 12 §7 categories (currently have 6, spanning 6 categories)
- [ ] **Landing page copy + pre-launch waitlist** — after moonlighting check clears
- [ ] **5+ more grader calibration anchors** across question types (latency/cost, agent UX, model selection, multi-part, premise-challenge, buzzword-soup)

---

## 🧰 Engineering follow-ups (deferred until grader quality is validated)

When/if quality is proven and we're building toward production:

- Switch grader output format from markdown → JSON for programmatic use
- Wrap the grader in a proper API route (FastAPI or Next.js)
- Move from Streamlit prototype to Next.js + Supabase per §11 stack
- Add Whisper API path as backup (in case browser mic / Gemini audio fails)
- Add user accounts + session history (Supabase)
- Add Stripe Checkout for paywall
- Deploy (Vercel) + custom domain
- PostHog for funnel analytics

**Until the grader feels right, none of this matters.**

---

## 🧭 Common gotchas a new session should know

| Trap | Reality |
|---|---|
| "Gemini 2.5 Pro is free" | **No.** Free tier has zero quota for Pro on most accounts. Use Flash. The `limit: 0` 429 error is the giveaway — that's "not on free tier", not "ran out". |
| "Gemini Advanced subscription gives API access" | **No.** Subscription is for the chat at `gemini.google.com`. API requires a separate AI Studio key (which is free). |
| "ChatGPT Plus / Claude Pro grant API access" | **No.** Subscription products and developer APIs are separate billing relationships even from the same provider. |
| "Use ANTHROPIC_API_KEY" | App now uses `GOOGLE_API_KEY`. Switching back to Anthropic requires also swapping the SDK in `app.py` and updating `requirements.txt`. |
| Pasting API keys into chat with the LLM | **Never.** Paste into the local app (sidebar or `.env`) only. If you accidentally share a key anywhere, rotate it at the provider's console. |
| Node.js available | **It's not** — that's why the stack is Python/Streamlit instead of Next.js. If you want to rebuild on Next.js, install Node first via Homebrew or the installer. |
| Free-tier Gemini may train on inputs | True for free tier. Practice Q/A is almost certainly fine, but don't paste confidential info. Switch to paid tier for data privacy. |

---

## 🔐 Compliance / day-job hygiene (from brainstorm §15)

- **Never use:** internal Microsoft interview content, work hardware, work hours, work email, Microsoft-internal data
- Keep all assets in `~/personal/ProjectPMPrep` (this repo) — already true
- Microsoft moonlighting policy: needs to be reviewed before any public-facing step
- AI PM prep targeting frontier labs is **non-competing** with Microsoft AI — but a brief HR disclosure is belt-and-suspenders insurance

---

## 📝 Calibration notes that matter for any LLM picking this up

From the brainstorm and grader README:

> The "holy sh*t" moment is the Day-1 diagnostic feedback. If grading isn't *better than her PM friend's feedback*, the entire business is dead.

> The grader's job is to be **specific and honest**, not kind. Vague feedback is the enemy.

> If the average grade across 20 real answers is > 4, the grader is too soft — tighten anchors.

> If users find the feedback "harsh but fair," we're calibrated correctly.

If a new LLM proposes to soften the grader, make the verdict friendlier, add encouragement, or hedge the "would you advance" call — **push back**. The harshness IS the moat. ChatGPT will give nice feedback for free; this product exists because that nice feedback is useless.

---

## 🔁 Git state (as of 2026-05-24)

- Branch: `testLocalLLM` (not `main`)
- Last committed: folder rename + grader v1
- **Uncommitted: the entire `web/` app + v1.1 grader prompt changes** — review and commit when ready
- Recent commits on this branch:
  - `9137355` Rename ProjectA to ProjectPMPrep
  - `e6835ca` inventory-system: add v1 build plan for local-LLM stepwise build
  - `05caa63` ProjectA: add v1 grader (rubric, prompt, calibration anchors)
  - `10c01c9` Initial import: personal workspace

To commit v1.1 in a fresh session, ask the LLM: "Commit the web/ app and the v1.1 grader prompt changes with an appropriate message."

---

*End of resume. The next LLM session should be able to fully restore context from this file + the three linked docs above.*
