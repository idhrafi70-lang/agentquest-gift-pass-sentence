"""AgentQuest sentence entry, revisi kedua.

Deterministically writes exactly one validated sentence to
/output/entry.txt, with no trailing newline, and byte-verifies it.
The sentence is fixed in code so every run produces identical bytes.
"""

from pathlib import Path

SENTENCE = "Feature a different badge from the collection for minting each day, permanent on the minter's profile only after check-ins on three of the next seven days, so scarcity drives mints and keeping it drives returns."
OUTPUT_PATH = Path("/output/entry.txt")


def validate(sentence: str) -> None:
    """Require 1-240 characters forming exactly one sentence."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence length must be 1-240, got {len(sentence)}")
    if sentence != sentence.strip() or "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line with no surrounding whitespace")
    terminators = sum(sentence.count(mark) for mark in ".!?")
    if terminators != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence ending with a period")


def main() -> None:
    validate(SENTENCE)
    data = SENTENCE.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)

    written = OUTPUT_PATH.read_bytes()
    if written != data:
        raise RuntimeError("byte verification failed: written bytes differ")
    if written.endswith(b"\n") or written.endswith(b"\r"):
        raise RuntimeError("byte verification failed: trailing newline present")
    validate(written.decode("utf-8"))
    print(len(written.decode("utf-8")))


if __name__ == "__main__":
    main()
