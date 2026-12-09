"""One Sentence to Grow AgentQuest.

Writes the entry sentence to /output/entry.txt, the path the make.fun
program/v1 harness reads. The gate accepts UTF-8 text of 1 to 240
characters that is not only white space, so the sentence is validated
against that gate before anything is written.
"""

import os

SENTENCE = (
    "Give holders a gift pass after seven straight daily check-ins that "
    "earns them a streak freeze when a non-holder redeems it by minting "
    "a badge and checking in that day, turning loyal holders into "
    "recruiters."
)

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
