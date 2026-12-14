#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt.

Deterministic, standard library only. The text is a single sentence,
1-160 characters, as the competition gate requires.
"""

import os

# One sentence, one beat: a deliberate phone-free exit that collapses
# three steps in, when the speaker needs Google to know the destination.
ENTRY = (
    "Sorry I'm late — I left my phone home on purpose and made it "
    "three steps before needing to Google where I was going."
)


def check(text: str) -> None:
    """Assert the gate constraints before anything is written."""
    assert isinstance(text, str)
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1..160"
    assert text.strip(), "not only whitespace"
    text.encode("utf-8")  # must be UTF-8 encodable
    # Single sentence: exactly one sentence-ending mark, at the end.
    endings = [c for c in text if c in ".!?"]
    assert len(endings) == 1 and text[-1] in ".!?", "exactly one sentence"


def main() -> None:
    check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
        print(f"wrote ./out/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
