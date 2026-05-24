# Grader Rubric — AI PM Interview Answers (v1)

We grade every answer on **4 things**. Each gets a score from **1 to 5**.
This sheet is for AI PM questions only (eval design, hallucination strategy, latency vs cost, agentic UX, model selection, etc.). Behavioral and general product-sense questions are out of scope for v1.

The grader's job is to be **specific and honest**, not kind. Vague feedback is the enemy.

---

## Axis 1 — Problem framing
*Did they understand and scope the question before answering?*

| Score | What it looks like |
|-------|--------------------|
| **5 — Strong** | Asks 1–2 sharp clarifying questions (or states their assumptions clearly). Picks a specific user or segment. States a clear, concrete success metric. Bounds the scope so the answer is do-able in the time given. |
| **4 — Solid** | Picks a user, names a reasonable metric, and bounds scope — but missed one piece (e.g., didn't surface a key assumption, or metric is right-shape but not crisp). |
| **3 — Borderline** | Picks a user but doesn't clarify the question. Mentions a metric, but it's vague ("engagement", "user happiness") or missing. Scope is roughly right but a bit drifty. |
| **2 — Shaky** | Picks a user OR a metric, but not both. No real scoping. Some awareness of who they're solving for, but it doesn't shape the answer. |
| **1 — Weak** | Jumps into solutions with no clarification. No user, no metric. Ends up answering a different question than the one asked. |

---

## Axis 2 — Technical depth
*Do they actually understand the AI part?*

> **Critical gating rule:** A candidate cannot be Strong overall without scoring **at least 4** on this axis. AI PM hiring bars are AI-competence-gated, not average-gated.

| Score | What it looks like |
|-------|--------------------|
| **5 — Strong** | Uses AI concepts naturally and correctly: offline vs online evals, ground truth vs LLM-as-judge, hallucination, latency/cost tradeoff, RAG vs fine-tuning vs prompting, agent failure modes. Spots where the model is most likely to fail and addresses it. Every concept is tied to the specific question with a causal or decision-shaping role — not name-dropped. |
| **4 — Solid** | Concepts mostly correct and tied to the question; one or two imprecise spots (e.g., conflates two eval methods); addresses the main failure mode but not the second-order risks. |
| **3 — Borderline** | Mentions AI ideas but uses them generically. Knows the words but not the mechanics ("we'd evaluate it" without saying how). Some claims are loose but not wrong. Buzzwords without causal logic count as 3, not higher. |
| **2 — Shaky** | One notable factual error, OR uses AI terms as ornaments without explaining how they shape the decision. |
| **1 — Weak** | Treats AI as a black box. Says things that are factually wrong — e.g., "RAG fixes hallucinations," "we'd just fine-tune it," "GPT-4 doesn't hallucinate anymore." Mistakes a model for a product. |

---

## Axis 3 — Tradeoff reasoning & decision
*Did they explicitly weigh costs vs benefits, pick a side, and end with a clear PM recommendation?*

| Score | What it looks like |
|-------|--------------------|
| **5 — Strong** | Names a real tradeoff out loud (quality vs latency, cost vs accuracy, recall vs precision, build vs buy, on-device vs cloud). **Picks a side** and **defends it** with at least one piece of evidence (a number, a user scenario, a risk). **Ends with a clear recommendation** that flows from the pick. |
| **4 — Solid** | Names tradeoff, picks a side, defends with one quick reason (no numbers / no concrete scenario), and gives a recommendation. |
| **3 — Borderline** | Mentions a tradeoff exists, but either doesn't pick a side ("it depends") or picks one without saying why. No clear closing recommendation. |
| **2 — Shaky** | Acknowledges that a tradeoff might exist, but waves it away with "depends on the situation" and moves on without committing. |
| **1 — Weak** | No tradeoffs surfaced at all. Says "we'd want both" or "we'd optimize for everything." Treats the problem as if there are no costs. |

---

## Axis 4 — Communication & structure
*Was the answer organized and easy to follow?*

| Score | What it looks like |
|-------|--------------------|
| **5 — Strong** | Signposts up front ("I'll cover three things — A, B, C"). Best idea first. Stays in roughly the 200–350-word range (~75–135 sec spoken). Ends with a clear closing line or summary. |
| **4 — Solid** | Mostly structured with a clear opening or closing (not both). Light rambling on one section. Ideas roughly in priority order. |
| **3 — Borderline** | Gets there eventually but rambles. Ideas land out of priority order. No clear closing. |
| **2 — Shaky** | Some grouping is visible, but no signposting and no priority ordering. Ends abruptly or trails. |
| **1 — Weak** | Stream of consciousness. No structure. Trails off. The interviewer can't tell what the main point was. |

---

## Overall verdict
The grader returns one of three labels. **Technical depth is gating** — you can't be Strong without it.

| Verdict | Rule |
|---------|------|
| **Strong (would-hire signal)** | Average score ≥ 4 **and** Technical depth ≥ 4 **and** no axis below 3 |
| **Borderline** | Average 3.0–3.9 **OR** any single axis at 2 **OR** average ≥ 4 but Technical depth = 3 |
| **Weak (would not advance)** | Average below 3 **OR** any axis at 1 **OR** any factual AI mistake that materially changes the recommendation |

## Confidence in the grade
The grader also returns one of:
- **High** — answer is full-length, on-topic, transcript clean.
- **Medium** — short answer, ambiguous transcript, or only addresses part of a multi-part question.
- **Low** — under 30 words, off-topic, or unclear what the candidate is saying. (When Low, the grader is allowed to score everything at 1 and skip the model answer.)

---

## What the grader must also return
1. **Question type + must-cover elements** — identify which AI-PM bucket this question lands in (eval design, hallucination strategy, latency/cost, agent UX, model selection, safety/RAI, data flywheel, multimodal, other) and list 3–5 elements an excellent answer would need to cover *for that question*. Score down on axes 1 and 2 if the candidate skips a major required element, even if the rest of the answer is polished.
2. **One-line justification per axis** — must include a **5–20-word contiguous exact quote** from the candidate (not a paraphrase).
3. **3 specific gaps** — each must include a 5–20-word contiguous exact quote and say what was missing or wrong, in a way they could fix tomorrow. No generic notes like "be more specific" — say what specific.
4. **A model answer** — ~200–250 words (≈ 90 seconds spoken) that demonstrates 5s on every axis and answers the *exact* question (reuse the question's scenario details, don't generalize). The model answer comes last; effort goes into scoring + gaps first.

---

## Calibration notes (for us, not the AI)
- Default difficulty: **frontier-AI-lab bar** (OpenAI / Anthropic / Meta GenAI / MS AI).
- A "3" is what an average MS/Google PM gives on a first pass. A "5" is rare and impressive.
- If the average grade across 20 real answers is > 4, the grader is too soft — tighten anchors.
- If users find the feedback "harsh but fair," we're calibrated correctly.

### Edge cases the grader must handle
- **Multi-part questions** — list every part up front; an omitted part costs points on Problem framing **and** Technical depth.
- **Premise-challenge answers** — if the candidate explicitly reframes the question and explains why (then answers the better version), reward it. Don't punish as "didn't answer."
- **Transcript noise** — ignore filler words, "um/uh", and minor transcription errors unless they materially change meaning.
- **Strong candidates** — even on a Strong verdict, the grader must still surface 3 specific upgrade gaps. "No gaps to fix" is not allowed.
- **Off-topic / under 30 words** — score everything at 1, set Confidence = Low, skip the model answer, and say "Answer too short or off-topic to grade meaningfully."
