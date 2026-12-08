#!/usr/bin/env python3
"""One sentence that makes a complete stranger smile.

Writes exactly one sentence (1-280 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt if the env var
is unset).
"""

import os

ENTRY = (
    "Somewhere between your front door and wherever you're headed, "
    "your day quietly decided to go right — and honestly, it picked "
    "the right person to happen to."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(entry: str, output_dir: str) -> str:
    """Write exactly one sentence to entry.txt, enforcing the 1-280 char rule.

    Also enforces the single-sentence rule: the line must contain exactly
    one sentence-ending mark, and it must be the final character.
    """
    line = entry.strip().replace("\n", " ")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(line)}")
    terminators = sum(line.count(c) for c in ".!?")
    if terminators != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return line


def main() -> None:
    write_entry(ENTRY, OUTPUT_DIR)


if __name__ == "__main__":
    main()
