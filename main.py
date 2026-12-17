"""The one reply that ends any group chat: writes one message to /output/entry.txt."""
import os

# Ends it by escalation nobody wants: the family's highest court is now reading.
REPLY = "I've sent all 214 messages to Grandma for a ruling. She's been typing for six minutes."

MAX_WORDS = 25
MAX_CHARS = 280


def main() -> None:
    text = REPLY.strip()
    assert len(text.split()) <= MAX_WORDS, len(text.split())
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
