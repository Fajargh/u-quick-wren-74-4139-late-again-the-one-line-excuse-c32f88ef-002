#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late to /output/entry.txt.

One line, one sentence, 114 characters, deterministic.
"""

import os

EXCUSE = (
    "The lift broke down between floors with a man eating a whole "
    "rotisserie chicken, and I stayed to watch him finish."
)


def is_one_sentence(text: str) -> bool:
    """True when the text is a single sentence ending in one period."""
    stripped = text.strip()
    return (
        stripped.endswith(".")
        and stripped.count(".") == 1
        and "?" not in stripped
        and "!" not in stripped
    )


def main() -> None:
    text = EXCUSE

    # Gate checks, mirroring the competition's sealed scorer:
    # 1-140 characters, exactly one line, one sentence, not only whitespace.
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be exactly one line"
    assert is_one_sentence(text), "entry must be exactly one sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
