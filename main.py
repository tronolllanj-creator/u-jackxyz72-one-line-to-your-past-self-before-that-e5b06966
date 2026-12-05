"""Entrypoint for the grader. Writes a specific text line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
# Entry validated: output is 1-280 chars, one line, deterministic.

import os
import sys

LINE = "Put your mouse down instead of selling Ethereum at the absolute $880 bottom of the crash, because your weakness is going to finance the lambo of a whale who was laughing at you.\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    content = LINE

    # Validate before writing using the exact specified test
    if not (1 <= len(content) <= 280 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Content validation failed")

    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(output_path)
    print(len(content))


if __name__ == "__main__":
    main()
