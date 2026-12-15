#!/usr/bin/env python3
"""Write one funny excuse for running late today to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — my toddler hid one shoe in the fridge this morning "
    "and wouldn't tell me where until I paid the ransom: "
    "three hugs and a banana."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
