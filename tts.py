import hashlib
import io

import streamlit as st
from gtts import gTTS

MAX_CHARS = 4500


def text_to_speech_bytes(text: str, lang: str = "en") -> bytes:
    text = text.strip()
    if not text:
        raise ValueError("No text to convert to speech.")

    if len(text) > MAX_CHARS:
        text = text[:MAX_CHARS]

    buffer = io.BytesIO()
    gTTS(text=text, lang=lang).write_to_fp(buffer)
    buffer.seek(0)
    return buffer.read()


def _cache_key(prefix: str, text: str, lang: str) -> str:
    digest = hashlib.md5(f"{text}|{lang}".encode()).hexdigest()[:12]
    return f"tts_{prefix}_{digest}"


def render_listen_control(text: str, key: str) -> None:
    if not text or not text.strip():
        return

    col1, col2 = st.columns([2, 1])
    with col1:
        language = st.selectbox(
            "Audio language",
            ["English", "Hindi"],
            key=f"tts_lang_{key}",
        )
    with col2:
        listen = st.button("🔊 Listen", key=f"tts_btn_{key}")

    lang_code = "hi" if language == "Hindi" else "en"
    cache_key = _cache_key(key, text, lang_code)

    if listen:
        try:
            with st.spinner("Generating audio..."):
                st.session_state[cache_key] = text_to_speech_bytes(text, lang_code)
        except Exception as exc:
            st.error(f"Could not generate audio: {exc}")

    if cache_key in st.session_state:
        st.audio(st.session_state[cache_key], format="audio/mp3")
