"""make.fun entry: Cat Hotel Review.

Writes the final one-line cat hotel review to $OUTPUT_DIR/entry.txt
(UTF-8, no trailing newline added beyond the line itself).
"""

import os

ENTRY_LINE = """Five stars for the sunny windowsill, one for the staff: he vacuumed my favourite nap spot, so I left a hairball in his good shoe."""

# Gate for this bounty: the entry line must be 1-159 characters.
# This line is 129 characters, so it fits with room to spare.


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
