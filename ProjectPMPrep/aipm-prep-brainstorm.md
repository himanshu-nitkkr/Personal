# Project A — AI PM Interview Prep (Brainstorm)

> Saved 2026-05-03. Carries forward from a Copilot CLI brainstorming session.
> Founder: Himanshu (PM @ Microsoft). Solo dev, cold-start, web-first.

---

## 1. Concept (one line)
**A web app for PM interview prep, built for the AI era.** Voice-first practice with rubric-grade AI feedback and curated AI-PM question banks (OpenAI, Anthropic, Meta GenAI, Microsoft AI). Wedge: AI PM positioning. Expand to general PM later.

## 2. Why this idea has legs
- PM TC at frontier labs: $400k–$700k → trivial willingness to pay $99/yr
- Existing players (Exponent, IGotAnOffer, Product Alliance) teach 2019-era frameworks; no AI-PM-native rubrics
- "AI PM interview" / "OpenAI PM interview" — rising search demand, near-zero quality competition
- Founder–market fit: Himanshu is a Microsoft PM → can write rubrics, curate questions, judge AI grading quality first-hand
- Audience reachable for free (Reddit, LinkedIn, Lenny's Slack, Mind the Product, niche subs) — no TikTok needed

## 3. Sharp positioning
> **"PM Interview Prep for the AI Era. Voice-first mock interviews with rubric-grade feedback — including AI PM questions you won't find anywhere else."**

Lead with **AI PM** as the wedge for first 6 months. Expand to general PM only after $1K MRR.

## 4. Web vs iOS — verdict: **Web first**
- Ship 2× faster (2–3 weeks vs 4–5)
- No App Store review (Apple is hostile to AI apps right now)
- Stripe 2.9% vs Apple 15–30% — meaningful margin
- SEO funnel is THE acquisition channel; apps don't get this
- PMs prep on laptops at night/weekends — primary mode is desktop
- Easy share → screenshot → tweet → installs
- Wrap with Capacitor or rebuild in Expo *after* $1K MRR if voice-on-mobile becomes the killer mode

## 5. Two interaction modes (both required)
| Mode | When | What it is | Cost / use |
|---|---|---|---|
| **Quick Practice** (record → grade) | Daily reps, 5-min slots | One question, one answer, structured rubric feedback + model answer | ~$0.05 |
| **Live Mock** (real to-and-fro) | Weekly mock loops, full simulation | AI interviewer asks the question, listens, asks **follow-ups**, probes weak spots | ~$2–4 / session |

**Why both:**
- Quick Practice = volume, habit, streaks, low COGS
- Live Mock = the moat vs ChatGPT (handles follow-ups, time pressure, persona) — this is what users can't replicate themselves

**Live Mock architecture:** STT (Whisper) → LLM (Claude/GPT-4o w/ interviewer system prompt) → TTS (ElevenLabs). ~1.5s latency, ~5–10× cheaper than OpenAI Realtime API.

## 6. Hero scenario (Priya, MS PM, Anthropic loop in 12 days)
- **Day 1 (25 min):** Sign up → 90-sec intake (company, role, loop date, weak areas) → diagnostic (one Live-Mock-style question + 2 follow-ups) → score card with specific gaps + model answer → paywall → $99/yr
- **Day 2 (30 min):** Personalized 12-day plan (round breakdown, weak spots, daily cards) + Story Bank (record 8 work stories once, AI structures into STAR, tags, reuses for behavioral)
- **Day 3 (commute, 12 min):** Quick Practice → score ↑, streak 🔥
- **Day 7 (90 min):** Mock Loop — 4 Live Mock rounds back-to-back → Loop Report Card with predicted offer probability, top 3 fixes
- **Day 11 (night before):** Light warm-up + calm-down checklist + PDF of strongest 30-sec story openers
- **Day 12:** Interview day, doesn't open the app
- **Day 13:** Debrief, contributes new questions to bank → 1 month free → posts on LinkedIn → drives 80 signups

**The "holy sh*t" moment** is the Day-1 diagnostic feedback. If grading isn't *better than her PM friend's feedback*, the entire business is dead.

## 7. AI PM question taxonomy (the moat)
12 categories × ~10 hero questions = **~120 questions** for year 1 bank.
1. Eval design
2. Hallucination strategy
3. Latency × quality tradeoffs
4. Cost economics
5. Agentic UX
6. Model selection (fine-tune vs prompt vs RAG)
7. AI metrics
8. Trust & safety / RAI
9. Data flywheels
10. Open vs closed model strategy
11. Multimodal product design
12. Failure mode debugging

Plus standard product sense + behavioral with Story Bank.

## 8. Target companies (SEO + question packs)
- **Tier 1:** OpenAI, Anthropic, Google DeepMind, Meta GenAI, Microsoft AI/Copilot, xAI
- **Tier 2:** Perplexity, Cursor, Cohere, Mistral, Hugging Face, Character.AI, Glean, Harvey, Notion AI
- **Tier 3:** Stripe AI, Adobe AI, Spotify AI, Airbnb AI

Each = a "company pack" landing page → SEO + paid expansion later.

## 9. Pricing
| Tier | Price | Quick Practice | Live Mocks |
|---|---|---|---|
| **Free** | $0 | 3 total | 1 (the diagnostic) |
| **Prep (monthly)** | $19.99/mo | Unlimited | 2 / week |
| **Loop Pass** | $39 one-time, 7 days | Unlimited | Unlimited |
| **Annual** | $99/yr | Unlimited | 4 / month + 1 full mock loop / month |

- Lead with annual ("Save 58%")
- Loop Pass captures sub-haters days before their loop
- Caps protect COGS

**$1K MRR math:** ~100 yearly subs ($8.25 MRR each) or 50 monthlies.

## 10. The 6 product surfaces (MVP only — rip everything else)
1. Onboarding intake + diagnostic (conversion)
2. Daily Quick Practice loop (record → grade)
3. Story Bank (behavioral moat)
4. Personalized plan / countdown to loop date
5. Live Mock + Mock Loop (4 rounds)
6. Score card / progress dashboard

## 11. Tech stack (solo, ship in 4 weeks)
- **Frontend + Backend:** Next.js (App Router) — one codebase for blog/SEO + product
- **Auth + DB + Storage:** Supabase
- **Payments:** Stripe Checkout (Apple Pay + Google Pay enabled)
- **AI:** OpenAI Whisper (STT) + Claude Sonnet / GPT-4o (grader + interviewer) + ElevenLabs (TTS)
- **Analytics:** PostHog (funnels, paywall A/B)
- **Hosting:** Vercel
- **Email:** Resend (welcome, drip, win-back)

## 12. 4-week build plan
**Week 1 — Foundation**
- Next.js scaffold, design system, Supabase schema
- Stripe + RevenueCat-equivalent setup
- Onboarding intake + paywall placement

**Week 2 — Quick Practice + Grader**
- Voice record (MediaRecorder API), Whisper transcription
- **Spend 4+ days on the grading prompt.** Calibrate against 50 hand-graded answers.
- Rubric output: score 1–5 on 4 axes + 3 specific gaps + model answer

**Week 3 — Live Mock + Story Bank**
- STT → LLM (interviewer persona w/ follow-up logic) → TTS pipeline
- Story Bank: record 8 stories → structure to STAR → tag → reuse
- Personalized plan / countdown

**Week 4 — Polish + launch**
- Score card / Mock Loop assembly (4 rounds back-to-back)
- App polish, paywall, App-Store-style landing page
- 10 launch posts pre-written
- 20 beta testers from PM friends/Slacks
- Public launch

## 13. Distribution playbook (cold start, free)
- **Reddit:** r/ProductManagement (~1M), r/cscareerquestions, r/MachineLearning
- **Blind**
- **LinkedIn:** "I broke down this question" weekly post + free practice link
- **SEO blog:** "Anthropic PM interview questions," "How to design evals for an AI agent (sample PM answer)," "OpenAI PM interview prep"
- **Lenny's Newsletter Slack**, Mind the Product, Reforge alumni Slack
- **Build-in-public on Twitter/X**
- "Just interviewed at X? Submit a question" → exclusive content + free month

## 14. Top risks + mitigations
| Risk | Mitigation |
|---|---|
| LLM grading is mediocre | Spend 1 full week on rubric prompting + few-shot calibration. Have 5 PM friends grade 50 answers; reverse-engineer the prompt. Build a golden test set before shipping. |
| Live Mock COGS eat margin | Cap by tier; push heavy users to Loop Pass / Annual; switch to GPT-4o-mini for non-frontier-lab questions |
| Generic / vague feedback | Feedback must be SPECIFIC: "You spent 90s on segmentation but didn't pick a target — pick one and defend it in 30s" |
| Question bank goes stale | Promise weekly new questions; crowdsource via debrief flow |
| Exponent / IGotAnOffer clones | Ship faster; own AI-PM niche before they react |
| Free GPT competes | Wedge = curated questions + voice + Story Bank + Live Mock follow-ups |

## 15. Compliance / day-job hygiene
- Microsoft moonlighting policy: review before starting; AI PM prep is non-competing
- **Never use:** internal MS interview content, work hardware, work hours, work email, MS-internal data
- Keep all assets in `~/Personal/ProjectPMPrep` (this repo)
- Optional: send HR/legal a brief disclosure email — belt-and-suspenders

## 16. Two highest-risk artifacts to draft FIRST (before any code)
Both testable in an hour without writing app code:
1. **Grader system prompt + rubric** — the make-or-break for Quick Practice
2. **Interviewer system prompt + follow-up generation logic** — the moat for Live Mock

Validate these by running 5–10 real PM answers through them and comparing AI feedback vs your own (and ideally 1–2 PM friends').

## 17. Names to consider (don't bikeshed yet)
Loop · The Loop · OfferLoop · Frontier Prep · PromptPM · EvalSelf · AIPM Studio · MockLoop

> Working pick: **Loop / OfferLoop** ("loop" is the insider term for an interview round; signals belonging.)

## 18. Open questions / next decisions
- [ ] Final name + domain
- [ ] Single-target wedge company for launch (Anthropic? OpenAI? Microsoft AI?)
- [ ] Microsoft moonlighting check
- [ ] Draft & calibrate Grader prompt
- [ ] Draft & calibrate Interviewer prompt
- [ ] 20 hand-crafted seed questions across the 12 AI-PM categories
- [ ] Competitive teardown of Exponent + IGotAnOffer + Yangshun
- [ ] Landing page copy + pre-launch waitlist

---

*End of brainstorm. Resume from here in the new Copilot CLI session launched from `~/Personal`.*
