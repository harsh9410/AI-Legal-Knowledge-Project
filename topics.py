import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
TOPICS_FILE = DATA_DIR / "topics.json"
SAMPLE_FILE = DATA_DIR / "sample_topics.json"


def ensure_topics() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not TOPICS_FILE.exists() and SAMPLE_FILE.exists():
        TOPICS_FILE.write_text(SAMPLE_FILE.read_text(encoding="utf-8"), encoding="utf-8")
    elif not TOPICS_FILE.exists():
        TOPICS_FILE.write_text("[]", encoding="utf-8")


def load_topics() -> list[dict]:
    ensure_topics()
    return json.loads(TOPICS_FILE.read_text(encoding="utf-8"))


def save_topics(topics: list[dict]) -> None:
    ensure_topics()
    TOPICS_FILE.write_text(
        json.dumps(topics, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def add_topic(topic: dict) -> None:
    topics = load_topics()
    topics.append(topic)
    save_topics(topics)


def build_context(topic: dict) -> str:
    lines = [
        f"Topic: {topic['topic_name']}",
        f"Summary: {topic['summary']}",
        "",
        "Key Rights:",
        *[f"- {x}" for x in topic.get("key_rights", [])],
        "",
        "Important Provisions:",
        *[f"- {x}" for x in topic.get("important_provisions", [])],
        "",
        "Important Penalties:",
        *[f"- {x}" for x in topic.get("important_penalties", [])],
        "",
        "Who Can Benefit:",
        *[f"- {x}" for x in topic.get("who_can_benefit", [])],
        "",
        "Source Text:",
        topic.get("source_text", ""),
    ]
    return "\n".join(lines)
