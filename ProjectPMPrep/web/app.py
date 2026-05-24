from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Optional

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors as genai_errors
from google.genai import types

from questions import QUESTIONS

load_dotenv()

GRADER_PROMPT_PATH = Path(__file__).resolve().parent.parent / "grader" / "grader-prompt.md"
MODEL = "gemini-2.5-flash"

_PROMPT_PATTERN = re.compile(
    r"^=== PROMPT START ===\s*\n(.*?)\n^=== PROMPT END ===\s*$",
    re.DOTALL | re.MULTILINE,
)


@st.cache_data
def load_grader_prompt() -> str:
    raw = GRADER_PROMPT_PATH.read_text(encoding="utf-8")
    m = _PROMPT_PATTERN.search(raw)
    if not m:
        raise RuntimeError(
            "Could not find === PROMPT START === / === PROMPT END === markers in grader-prompt.md"
        )
    return m.group(1).strip()


def grade_stream(
    api_key: str,
    question: str,
    answer_text: Optional[str],
    audio_bytes: Optional[bytes],
    audio_mime: Optional[str],
):
    client = genai.Client(api_key=api_key)
    prompt = load_grader_prompt()
    filled = prompt.replace("{{PASTE THE INTERVIEW QUESTION HERE}}", question)

    if audio_bytes:
        filled = filled.replace(
            "{{PASTE THE CANDIDATE'S TRANSCRIBED ANSWER HERE}}",
            "[Provided as the attached audio recording. First transcribe the audio "
            "internally word-for-word; then quote 5–20-word contiguous phrases from "
            "your internal transcription exactly when applying the grading rules.]",
        )
        contents = [
            types.Part.from_bytes(data=audio_bytes, mime_type=audio_mime or "audio/wav"),
            filled,
        ]
    else:
        filled = filled.replace(
            "{{PASTE THE CANDIDATE'S TRANSCRIBED ANSWER HERE}}", answer_text or ""
        )
        contents = filled

    for chunk in client.models.generate_content_stream(model=MODEL, contents=contents):
        text = getattr(chunk, "text", None)
        if text:
            yield text


# ---------- UI ----------
st.set_page_config(page_title="Loop — AI PM Prep v1.1", page_icon="📝", layout="centered")

with st.sidebar:
    st.header("Setup")
    api_key = st.text_input(
        "Google AI Studio API key",
        type="password",
        value=os.getenv("GOOGLE_API_KEY", ""),
        help="Free tier at aistudio.google.com → Get API key. Stays in this browser session only.",
    )
    st.caption("Or set `GOOGLE_API_KEY` in `web/.env`.")
    st.divider()
    st.caption(f"Model: `{MODEL}`")
    st.caption("Grader source: `grader/grader-prompt.md`")

st.title("Loop — AI PM Prep")
st.caption(
    "Quick Practice (v1.1). Pick a question, speak or type your answer, "
    "get an interviewer's read in seconds."
)

labels = [
    f"{i + 1}. [{q['category']}] {q['text'][:80]}{'…' if len(q['text']) > 80 else ''}"
    for i, q in enumerate(QUESTIONS)
]
idx = st.selectbox("Question", options=range(len(QUESTIONS)), format_func=lambda i: labels[i])
q = QUESTIONS[idx]

with st.container(border=True):
    st.markdown(f"**Category:** {q['category']}")
    st.markdown(q["text"])

mode = st.radio(
    "Answer mode",
    ["🎙️ Voice (recommended)", "⌨️ Text"],
    horizontal=True,
    key=f"mode_{idx}",
)

audio = None
answer_text: Optional[str] = None

if mode.startswith("🎙️"):
    audio = st.audio_input(
        "Record your answer (aim for 60–120 seconds)", key=f"audio_{idx}"
    )
    st.caption(
        "First time: your browser will ask for mic permission. "
        "Audio goes to Gemini for transcription + grading in one call."
    )
else:
    answer_text = st.text_area(
        "Your answer",
        height=240,
        placeholder="Type as if speaking. Aim for ~200–350 words.",
        key=f"text_{idx}",
    )
    if answer_text:
        st.caption(f"Word count: {len(answer_text.split())}")

submit = st.button("Grade my answer", type="primary")

if submit:
    if not api_key:
        st.error("Add a Google AI Studio API key in the sidebar (or `web/.env`) first.")
    elif mode.startswith("🎙️") and audio is None:
        st.warning("Record your answer first.")
    elif mode.startswith("⌨️") and not (answer_text or "").strip():
        st.warning("Type an answer first.")
    else:
        st.markdown("---")
        try:
            audio_bytes = audio.getvalue() if audio is not None else None
            audio_mime = audio.type if audio is not None else None
            stream = grade_stream(
                api_key=api_key,
                question=q["text"],
                answer_text=answer_text,
                audio_bytes=audio_bytes,
                audio_mime=audio_mime,
            )
            st.write_stream(stream)
        except genai_errors.ClientError as e:
            st.error(f"Google API rejected the request: {e}")
        except genai_errors.APIError as e:
            st.error(f"Google API error: {e}")
