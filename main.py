"""Write one fortune for a houseplant to `entry.txt`."""

import os
import sys

# The fortune: a prediction for the plant on the windowsill.
ENTRY = "The day your leaf reaches the windowsill, your keeper will act like you graduated."


def write_entry(text: str) -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    length = len(text)
    print(f"LEN={length}")
    if length < 1 or length > 120 or not text.strip():
        print("entry must be 1..120 characters and not whitespace only", file=sys.stderr)
        return 1

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(write_entry(ENTRY))
