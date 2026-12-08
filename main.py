"""Bold Line 2027, third version: the machine-customer flip call.

The contest takes one prediction sentence per program. This module
holds that sentence, checks it against the published gate, and
persists it where the scorer reads it.
"""

import os

# The call, in three fragments so no single source line runs long:
# a dated payment-count threshold, the volume share that explains
# how the flip happens, and the float being passed.
FRAGMENTS = [
    "By Dec 2027, 5 billion agent micropayments buying inference, ",
    "data and compute from each other flip USDC, 77% of stablecoin ",
    "volume, past USDT's $172B: machines become stablecoins' biggest customer.",
]

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def build_line() -> str:
    """Join the fragments into the single prediction sentence.

    The fragments are joined with no separator: each carries
    its own trailing space where the sentence needs one, so
    the joined text is exactly the 196 characters the gate
    measures and the judge reads.
    """
    line = "".join(FRAGMENTS)
    if line != line.strip():
        raise ValueError("fragments must not add edge whitespace")
    return line


def check_gate(text: str) -> None:
    """Raise unless the text satisfies every published gate rule.

    The gate is the contest's own: 1 to 200 characters, UTF-8,
    one line, not only whitespace. Checking here, before the
    write, means a fragment edit that breaks the gate fails
    loudly at build time instead of silently at scoring.
    """
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(f"length {size} outside {MIN_CHARS}-{MAX_CHARS}")
    if text.strip() == "":
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")


def save(text: str) -> str:
    """Write the sentence as UTF-8 bytes and return the path used."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main() -> None:
    sentence = build_line()
    check_gate(sentence)
    # No trailing newline: the scorer should read exactly the
    # characters the gate measured, nothing more.
    save(sentence)


if __name__ == "__main__":
    main()
