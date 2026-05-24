# ProjectPMPrep — Grader v1

The AI grader for "Quick Practice" mode. It takes an AI PM interview question and a candidate's spoken answer (transcribed) and returns scores, gaps, and a model answer.

**Scope:** AI PM questions only (eval design, hallucination strategy, latency/cost, agentic UX, model selection, etc.). Behavioral and general product-sense questions come later.

**No code yet.** v1 is plain markdown — you test it by pasting into Claude or ChatGPT.

---

## Files

| File | What it is |
|------|------------|
| `rubric.md` | The grading sheet — 4 axes, full 1–5 anchors, verdict + confidence rules, edge cases |
| `grader-prompt.md` | The actual instructions we send to the AI. Copy-paste-ready. |
| `example.md` | Three calibration anchors: a Weak typical-PM answer, a Strong frontier-bar answer, and an off-topic answer that should trigger Confidence = Low |
| `README.md` | This file |

---

## Test it in 2 minutes

1. Open `grader-prompt.md`. Copy everything between `=== PROMPT START ===` and `=== PROMPT END ===`.
2. Paste it into [Claude](https://claude.ai) (Sonnet 4 or newer) or ChatGPT (GPT-4o or newer).
3. Replace the two `{{...}}` placeholders with a real AI PM question and a candidate's answer.
4. Submit. You should get back: question type + must-cover elements + 4 scores + overall verdict + confidence + 3 specific gaps + a model answer.
5. To check calibration, do steps 1–4 with one of the three anchors in `example.md` and compare the AI's output to the "Expected grader output" section for that anchor.

---

## What "good" looks like for v1
- On each calibration anchor, the AI's per-axis scores are within ±1 of expected on all 4 axes, and the overall verdict matches.
- Every gap quotes the candidate's actual words as a 5–20-word exact phrase.
- No generic feedback ("be more specific", "consider tradeoffs").
- Model answer is concrete and answers the *specific* question, not a generic version.
- The Strong anchor scores Strong; the Weak anchors score Weak; the off-topic anchor returns Confidence = Low.

If any of these break, see "Calibration check" at the bottom of `example.md` for which knob to turn, plus "Calibration notes" at the bottom of `rubric.md`.

---

## What's next (after v1 holds up on 5–10 real answers)
- Add 5+ more calibration anchors across different AI-PM question types (latency/cost, agent UX, model selection, multi-part, premise-challenge, buzzword-soup).
- Switch the prompt's output format from markdown to JSON.
- Wrap it in a small Python / Next.js API route.
- Add Whisper for voice transcription on the front end.
- Build out 20 seed questions across the 12 AI-PM categories (separate task).
- Add product-sense and behavioral rubrics (separate prompts, same shape).
