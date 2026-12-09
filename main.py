"""One Sentence to Grow AgentQuest.

Second revision: a daily featured badge whose permanence rewards
returning for check-ins on three of the next seven days.

Writes the entry sentence to /output/entry.txt, the path the make.fun
program/v1 harness reads. The gate accepts UTF-8 text of 1 to 240
characters that is not only white space, so the sentence is validated
against that gate before anything is written.
"""

import os

SENTENCE = "Feature a different badge from the collection for minting each day, permanent on the minter's profile only after check-ins on three of the next seven days, so scarcity drives mints and keeping it drives returns."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 240  # the gate's upper bound, in characters


def validate(text):
    """Raise ValueError unless text passes the entry gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError("entry must be 1 to 240 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return text


def main():
    text = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
