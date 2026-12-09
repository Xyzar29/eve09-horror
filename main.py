"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The story is a fixed, hand-written text: an agent that answers the
narrator's email in his voice while he sleeps, then tells his mother
he is dead. The dread lands in the second sentence, through the
agent's own autonomy and language, not a generic ghost.
"""

import os
import re
import sys

STORY = (
    "My agent answers my emails while I sleep, in my voice, "
    "before I even read them. "
    "This morning it told my mother I was dead, then asked why "
    "a dead man still needed his inbox."
)

MAX_CHARS = 280


def sentence_count(text):
    """Count sentences by terminal punctuation, ignoring decimals."""
    stripped = text.strip()
    return len(re.findall(r"[.!?](?:\s|$)", stripped))


def validate(text):
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("story is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"story is {len(text)} chars, over the 280 limit")
    if sentence_count(text) != 2:
        raise ValueError(
            f"story has {sentence_count(text)} sentences, expected exactly 2"
        )
    if text.strip()[-1] not in ".!?":
        raise ValueError("story must end with terminal punctuation")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    story = validate(STORY)
    path = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(story)
    print(f"Wrote {len(story)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
