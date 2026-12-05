"""Entry point for make.fun: validates and writes a single line of text.

Validates that the output line is 1-140 characters and not whitespace-only.
Writes the validated line to entry.txt in the configured output directory.
"""

import os

SENTENCE = "Before you panic: I have a backup. It's also in production. Which I also just deleted."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "./output")


def main() -> None:
    assert 1 <= len(SENTENCE) <= 140 and SENTENCE.strip() != "", "Line must be 1-140 characters and not whitespace-only"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
