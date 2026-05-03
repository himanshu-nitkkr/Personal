# Worked Examples — Grader v1 Calibration Anchors

These three hand-built examples are what we use to check whether the grader is calibrated. If you paste a question + answer through `grader-prompt.md` and the AI's output is close to the "Expected output" below (within ±1 score per axis, same overall verdict), the grader is calibrated. If it scores way higher, the rubric is too soft. If way lower, too harsh.

We have three anchors covering the spread:

| # | Question type | Candidate quality | Expected verdict |
|---|---------------|-------------------|------------------|
| 1 | Eval design | Borderline-weak (typical mid PM, sounds plausible, dodges tradeoffs) | **Weak** |
| 2 | Eval design | Strong (frontier-bar, full coverage, explicit pick) | **Strong** |
| 3 | Hallucination strategy | Empty / off-topic | **Weak** (Confidence Low) |

---

# Anchor 1 — Borderline-weak (the typical "sounds plausible" answer)

## Question
> "You're the PM for a customer support AI agent at a mid-sized SaaS company — think Zendesk or Intercom. The agent reads a customer's question, looks at our help docs and the customer's past tickets, and tries to either answer the question or hand off to a human. How would you design the evals for this agent?"

## Candidate's answer
> "Yeah, so for evals I think the most important thing is making sure the agent is actually answering questions correctly. So I would build a test set of past customer tickets — maybe a few hundred — and have the agent answer them, and then we'd compare the agent's answer to what the human support rep actually said. We'd measure accuracy basically.
>
> I'd also want to track how often it's hallucinating, because that's a known issue with LLMs. Maybe we use a second LLM to check the first one. And we'd track latency too, because customers don't want to wait.
>
> In production, we'd look at thumbs-up / thumbs-down from customers, and how often the agent escalates to a human. If escalation goes up, that's a bad sign. If thumbs-up rate is high, that's good.
>
> We'd want both quality and speed, so I'd optimize for both. Over time we can fine-tune the model on our data so it gets better at our specific domain."

## Expected grader output (target — AI should land within ±1 per axis)

### Question type
Eval design.

### Must-cover elements for this question
- Offline regression set with ground-truth construction strategy
- Online business metric tied to deflection (e.g. resolution rate at a quality bar, reopen rate)
- Hallucination / faithfulness check vs help docs
- Handoff-to-human quality (precision/recall on escalation decision)
- Launch / regression gating (which metric blocks ship)

### Multi-part check
Single-part question.

### Scores
- **Problem framing: 2/5** — "the most important thing is making sure the agent is actually answering questions correctly" — declares importance but never names a user, success metric, or scope.
- **Technical depth: 3/5** — "Maybe we use a second LLM to check the first one" — surfaces LLM-as-judge and hallucination, but doesn't define ground truth, eval set construction, or how each metric maps to a decision.
- **Tradeoff reasoning & decision: 1/5** — "We'd want both quality and speed, so I'd optimize for both" — textbook tradeoff dodge with no pick and no recommendation.
- **Communication & structure: 3/5** — "In production, we'd look at thumbs-up / thumbs-down from customers" — rough offline → online → future grouping, but no signposting and trails off into "fine-tune."

### Overall: Weak
### Confidence: High
A 1 on tradeoff reasoning plus a 2 on framing is a hiring-loop fail at a frontier lab, even with reasonable AI vocabulary.

### Top 3 gaps to fix tomorrow
1. **No success metric** — You said "We'd measure accuracy basically." For a support agent, "accuracy" is the wrong primitive. Define the north-star as *deflection rate at a quality bar* — e.g., "% of tickets resolved by the agent without human handoff where the customer doesn't reopen within 7 days." That single sentence would have lifted Problem framing from 2 to 4.
2. **Tradeoff dodge** — You said "We'd want both quality and speed, so I'd optimize for both." Pick one. The right answer here is: optimize for resolution quality first, accept higher latency on hard tickets, because a wrong-but-fast answer to a billing question costs the company a refund and a churned customer.
3. **Handoff quality not addressed** — You said "how often the agent escalates to a human. If escalation goes up, that's a bad sign." Escalation rate alone is meaningless — you need precision and recall on the handoff decision (escalating things that humans should handle, NOT escalating things the agent could've solved). Without that, the agent can game the metric by either escalating everything or nothing.

### Model answer (~200–250 words)
"Quick scoping: I'll assume our north star is deflection — % of tickets the agent fully resolves without handoff, where the customer doesn't reopen within 7 days. Quality bar matters more than volume, because a wrong billing answer costs us a refund.

I'd build evals in three layers.

**Offline regression set.** ~500 historical tickets, stratified by intent (billing, technical, account) and difficulty, with hand-graded golden responses from senior support reps. Run on every model, prompt, or retrieval change; nothing ships if it regresses.

**LLM-as-judge layer for scaled grading.** On thousands of held-out tickets, score answers on (a) accuracy vs golden, (b) faithfulness to retrieved help docs (catches hallucination), (c) tone. Calibrate the judge against humans on a 200-ticket subset before trusting it.

**Online metrics for the actual business outcome.** Deflection rate, 7-day reopen rate, CSAT, and — critically — handoff precision/recall: did we escalate things humans should handle, and did we NOT escalate things the agent should have solved? Without that, the agent can game by escalating everything.

The big tradeoff: quality over latency. A wrong billing answer costs ~$50–200 per case; a 4-second wait costs almost nothing. Concretely: let the agent take a second retrieval pass on low-confidence answers rather than ship fast and wrong.

Recommendation: ship behind the offline gate first, dogfood internally for 2 weeks against the online metrics, and only then expand to a live customer cohort."

---

# Anchor 2 — Strong (frontier-bar answer)

## Question
Same as Anchor 1.

## Candidate's answer
> "Quick scoping question first — I'll assume the business is optimizing for cost-per-resolved-ticket and we're measuring success as deflection rate at a quality bar, not raw volume. Okay.
>
> I'd build the eval stack in three layers.
>
> First, an offline regression set — around 500 historical tickets, stratified by intent and difficulty, with golden responses hand-graded by senior reps. Every model, prompt, or retrieval change runs against this; we don't ship on a regression.
>
> Second, an LLM-as-judge layer for scaled grading on thousands of held-out tickets. We score on accuracy versus golden, faithfulness to the help docs (which catches hallucination), and tone. Important — we calibrate the judge against human grading on a 200-ticket subset before we trust it.
>
> Third, online metrics. Deflection rate, 7-day reopen rate, CSAT, and handoff precision and recall — meaning, did we escalate the right tickets and not escalate the wrong ones. Escalation rate alone is gameable.
>
> The main tradeoff is quality versus latency. I'd optimize for quality. A wrong billing answer probably costs us a refund and a CSAT hit; a 4-second extra wait costs basically nothing. Concretely, on low-confidence answers I'd let the agent take a second retrieval pass instead of shipping a fast wrong answer.
>
> So my recommendation is: gate launches on the offline set, dogfood for two weeks against online metrics, then ramp to a customer cohort."

## Expected grader output

### Question type
Eval design.

### Must-cover elements for this question
- Offline regression set with ground-truth strategy
- Online business metric tied to deflection
- Hallucination / faithfulness check vs help docs
- Handoff precision/recall (not just escalation rate)
- Launch / regression gating

### Multi-part check
Single-part question.

### Scores
- **Problem framing: 5/5** — "I'll assume the business is optimizing for cost-per-resolved-ticket and we're measuring success as deflection rate at a quality bar" — surfaces an assumption, names the user/business, and locks in a north-star metric upfront.
- **Technical depth: 5/5** — "we calibrate the judge against human grading on a 200-ticket subset before we trust it" — every concept (LLM-as-judge, faithfulness, handoff precision/recall) is tied to a specific decision, not name-dropped.
- **Tradeoff reasoning & decision: 5/5** — "I'd optimize for quality. A wrong billing answer probably costs us a refund and a CSAT hit" — names the tradeoff, picks the side, defends with cost evidence, and closes with a launch recommendation.
- **Communication & structure: 4/5** — "I'd build the eval stack in three layers" — signposts and prioritizes, lands a clear closing recommendation, but the offline/online/judge layering could be flagged as roughly equal-weight when offline is the decision-gate and online is the truth.

### Overall: Strong
### Confidence: High
Frontier-AI-lab bar. Would advance.

### Top 3 gaps to fix tomorrow (upgrade-level)
1. **Concrete numbers on the latency tradeoff** — You said "a 4-second extra wait costs basically nothing." That's directionally right but a senior PM would attach a CSAT delta or an industry latency-tolerance number (Intercom-style data shows CSAT drops only marginally under ~5s). One quoted stat lifts this from "asserted" to "evidenced."
2. **Eval-set staleness plan** — You said "around 500 historical tickets, stratified by intent and difficulty." Strong, but historical tickets drift as the product changes. Add: "We'd refresh ~10% of the eval set quarterly from new tickets, and tag each example with the model version it was generated against."
3. **Failure mode for the LLM judge** — You said "we calibrate the judge against human grading on a 200-ticket subset." Calibration once is not enough; the judge can drift when the task model changes. Add a recalibration trigger: "Recalibrate whenever the task-model version changes or the human-judge agreement falls below 80%."

### Model answer
The candidate's own answer is at the model-answer bar; the upgrade-level gaps above are what would push it from a strong "would advance" to a "would put on the offer track immediately."

---

# Anchor 3 — Off-topic / under-30-word (Confidence Low)

## Question
> "How would you think about hallucination risk for an AI agent that drafts emails on behalf of a salesperson and sends them automatically?"

## Candidate's answer
> "Hallucinations are super important to fix. We should make sure the AI doesn't make stuff up. Maybe we test it."

## Expected grader output

### Question type
Hallucination strategy.

### Must-cover elements for this question
- Grounding the model on factual sources (CRM data, prior threads)
- Pre-send faithfulness check / claim verification
- Refusal or human-in-the-loop on low-confidence drafts
- Evaluation method (offline + online faithfulness rate)
- User-facing UX (uncertainty signals, undo/preview before auto-send)

### Multi-part check
Single-part question.

### Scores
- **Problem framing: 1/5** — "Hallucinations are super important to fix" — no user, no metric, no scoping.
- **Technical depth: 1/5** — "We should make sure the AI doesn't make stuff up" — generic; no grounding, no faithfulness method, no refusal/abstention.
- **Tradeoff reasoning & decision: 1/5** — "Maybe we test it" — no tradeoff surfaced.
- **Communication & structure: 1/5** — "Hallucinations are super important to fix. We should make sure the AI doesn't make stuff up. Maybe we test it." — three sentences, no structure, no recommendation.

### Overall: Weak
### Confidence: Low
Answer too short or off-topic to grade meaningfully. Encourage the candidate to attempt a real answer and re-record.

### Top 3 gaps to fix tomorrow
1. **No real attempt** — You said "Maybe we test it." That's not an answer to "how would you think about hallucination risk." Re-record with at least 90 seconds of structured response.
2. **No mention of grounding** — You didn't reference grounding the agent on CRM data, prior thread context, or any factual source. For an auto-send agent, grounding is the foundational defense.
3. **No mention of pre-send check or human-in-the-loop** — You didn't mention any guardrail before the email actually goes out. For an auto-send product, this is the highest-risk surface.

### Model answer
Skipped. Re-record with a real attempt and we'll grade.

---

# How to use these anchors

1. Pick an anchor.
2. Open `grader-prompt.md`, copy the prompt block.
3. Paste into Claude / ChatGPT.
4. Replace `{{PASTE THE INTERVIEW QUESTION HERE}}` and `{{PASTE THE CANDIDATE'S TRANSCRIBED ANSWER HERE}}`.
5. Compare the AI's output to the "Expected grader output" for that anchor.

**Calibration check:**
- Per-axis scores within ±1 of expected on all 4 axes, AND same overall verdict → calibrated.
- AI gives higher scores than expected → grader is too soft. Add "Default to scoring on the harsh side. A 4 should be uncommon; a 5 should be rare." to the prompt.
- AI gives lower scores than expected → grader is too harsh. Soften axis 3's "must end with recommendation" rule.
- AI's gaps don't quote 5–20-word exact phrases → the HARD RULES aren't being followed. Move the trust-boundary block to the bottom too, and add: "Before answering, re-read the HARD RULES."
- Model answer is generic → the must-cover elements step was skipped. Strengthen step 1 of the grading process.

**Next-iteration anchors to add (post-MVP, after testing on real PM answers):**
- A latency/cost tradeoff question (different question type)
- An agent-UX question
- A multi-part question
- A premise-challenge answer (candidate reframes the question correctly)
- A buzzword-soup answer (sounds polished, no real depth — must score 2–3 on Technical depth, not 4)
