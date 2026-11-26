#!/usr/bin/env python3
"""The Moon Gets One Star — one-star review of the Moon.

Writes the single entry line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
The entry is one review, 112 characters, inside the 120-character cap.
"""

import os

ENTRY = (
    '★☆☆☆☆ Full moon woke my dog, my baby, and three werewolves. '
    'Management calls it "ambience". I call it a lawsuit.'
)
# Gate: entry.txt must be UTF-8 text of 1 to 120 characters, not only
# whitespace. This entry is 112 characters, written with no trailing
# newline so the file holds exactly the review and nothing else.


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
