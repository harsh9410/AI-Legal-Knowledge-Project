import json
import os
import re

from dotenv import load_dotenv
from groq import Groq

from prompts import (
    LEGAL_ASSISTANT_SYSTEM,
    LEGAL_ASSISTANT_USER,
    LEGAL_PROCESSING_SYSTEM,
    LEGAL_PROCESSING_USER,
)

load_dotenv()


def _client() -> Groq:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")
    return Groq(api_key=api_key)


def _model() -> str:
    return os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


def _extract_json(text: str) -> dict:
    text = text.strip()
    match = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
    if match:
        text = match.group(1).strip()
    return json.loads(text)


def process_legal_content(legal_text: str) -> dict:
    response = _client().chat.completions.create(
        model=_model(),
        messages=[
            {"role": "system", "content": LEGAL_PROCESSING_SYSTEM},
            {
                "role": "user",
                "content": LEGAL_PROCESSING_USER.format(legal_text=legal_text),
            },
        ],
        temperature=0.3,
        response_format={"type": "json_object"},
    )
    return _extract_json(response.choices[0].message.content or "{}")


def answer_legal_question(topic_name: str, legal_context: str, question: str) -> str:
    response = _client().chat.completions.create(
        model=_model(),
        messages=[
            {"role": "system", "content": LEGAL_ASSISTANT_SYSTEM},
            {
                "role": "user",
                "content": LEGAL_ASSISTANT_USER.format(
                    topic_name=topic_name,
                    legal_context=legal_context,
                    question=question,
                ),
            },
        ],
        temperature=0.2,
    )
    return (response.choices[0].message.content or "").strip()
