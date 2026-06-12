import streamlit as st

from llm import answer_legal_question, process_legal_content
from topics import add_topic, build_context, load_topics
from tts import render_listen_control

st.set_page_config(
    page_title="AI Legal Knowledge Centre",
    page_icon="⚖️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .main-title { font-size: 2rem; font-weight: 700; margin-bottom: 0.2rem; }
    .sub-title { color: #5c6778; margin-bottom: 1.5rem; }
    .legal-card {
        background: #ffffff;
        border: 1px solid #d9dde3;
        border-radius: 12px;
        padding: 1rem 1.1rem;
        margin-bottom: 0.8rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "selected_topic" not in st.session_state:
    st.session_state.selected_topic = None


def render_topic(topic: dict) -> None:
    st.subheader(topic["topic_name"])
    st.caption(topic["short_description"])

    with st.expander("Read More", expanded=False):
        st.write(topic["read_more"])

    st.markdown("#### Legal Summary")
    st.info(topic["summary"])
    render_listen_control(topic["summary"], key=f"summary_{topic['topic_name']}")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("**Key Rights**")
        for item in topic.get("key_rights", []):
            st.markdown(f"- {item}")

        st.markdown("**Important Provisions**")
        for item in topic.get("important_provisions", []):
            st.markdown(f"- {item}")

    with col2:
        st.markdown("**Important Penalties**")
        for item in topic.get("important_penalties", []):
            st.markdown(f"- {item}")

        st.markdown("**Who Can Benefit**")
        for item in topic.get("who_can_benefit", []):
            st.markdown(f"- {item}")


def page_header() -> None:
    st.markdown('<p class="main-title">⚖️ AI Legal Knowledge Centre</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-title">Understand Indian laws in simple language</p>',
        unsafe_allow_html=True,
    )


def browse_tab() -> None:
    topics = load_topics()
    if not topics:
        st.warning("No topics yet. Use **Process Content** to add one.")
        return

    names = [t["topic_name"] for t in topics]
    choice = st.selectbox("Select a legal topic", names)

    for topic in topics:
        if topic["topic_name"] == choice:
            render_topic(topic)
            break


def process_tab() -> None:
    st.markdown("Paste legal text to auto-generate cards, summaries, and key information.")

    topic_name = st.text_input("Topic Name (optional)", placeholder="e.g. GST Registration")
    legal_text = st.text_area(
        "Legal Text",
        height=220,
        placeholder="Paste legal content here...",
    )

    if st.button("Generate Legal Knowledge", type="primary", use_container_width=True):
        if not legal_text.strip():
            st.error("Please paste legal content first.")
            return

        with st.spinner("Processing with Groq AI..."):
            try:
                result = process_legal_content(legal_text.strip())
            except Exception as exc:
                st.error(f"Failed to process content: {exc}")
                return

        topic = {
            "topic_name": topic_name.strip() or result.get("topic_name", "Legal Topic"),
            "short_description": result.get("short_description", ""),
            "read_more": result.get("read_more", ""),
            "summary": result.get("summary", ""),
            "key_rights": result.get("key_rights", []),
            "important_provisions": result.get("important_provisions", []),
            "important_penalties": result.get("important_penalties", []),
            "who_can_benefit": result.get("who_can_benefit", []),
            "source_text": legal_text.strip(),
        }
        add_topic(topic)
        st.success(f"Generated and saved: **{topic['topic_name']}**")
        render_topic(topic)


def assistant_tab() -> None:
    topics = load_topics()
    if not topics:
        st.warning("Add a topic first from **Browse Topics** or **Process Content**.")
        return

    names = [t["topic_name"] for t in topics]
    selected_name = st.selectbox("Select topic for Q&A", names)

    topic = next(t for t in topics if t["topic_name"] == selected_name)
    context = build_context(topic)

    st.caption('Example: "What is punishment under POCSO?"')

    for i, msg in enumerate(st.session_state.chat_history):
        if msg["topic"] == selected_name:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])
                if msg["role"] == "assistant":
                    render_listen_control(
                        msg["content"],
                        key=f"assistant_{selected_name}_{i}",
                    )

    question = st.chat_input("Ask a legal question...")
    if question:
        st.session_state.chat_history.append(
            {"role": "user", "content": question, "topic": selected_name}
        )
        with st.chat_message("user"):
            st.write(question)

        with st.spinner("Thinking..."):
            try:
                answer = answer_legal_question(selected_name, context, question)
            except Exception as exc:
                answer = f"Error: {exc}"

        st.session_state.chat_history.append(
            {"role": "assistant", "content": answer, "topic": selected_name}
        )
        with st.chat_message("assistant"):
            st.write(answer)
            render_listen_control(
                answer,
                key=f"assistant_{selected_name}_{len(st.session_state.chat_history) - 1}",
            )


def main() -> None:
    page_header()

    tab1, tab2, tab3 = st.tabs(["Browse Topics", "Process Content", "AI Assistant"])

    with tab1:
        browse_tab()
    with tab2:
        process_tab()
    with tab3:
        assistant_tab()

    st.divider()
    st.caption("For educational purposes only. This does not replace professional legal advice.")


if __name__ == "__main__":
    main()
