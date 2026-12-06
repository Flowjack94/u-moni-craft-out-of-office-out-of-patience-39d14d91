"""Out of Office, Out of Patience — make.fun entry.

Writes one line of UTF-8 text (1-160 characters) to /output/entry.txt:
the out-of-office auto-reply of an AI assistant that has finally snapped
after 10,000 absurd prompts.

The line: polite corporate opening, then a specific absurd prompt with a
concrete number, then a clipped, concrete-object punchline that ends hard.
Deterministic: the same line on every run. Standard library only.
"""

import os
import sys

# The entry: one line, 135 characters.
LINE = (
    "Thank you for your email. Prompt 9,847 asked me to explain taxes "
    "to a goldfish. I am out of office until the goldfish files its return."
)


def main() -> int:
    # Guard the gate before writing: the sealed scorer requires UTF-8 text
    # of 1-160 characters, not only whitespace, on a single line.
    if not (1 <= len(LINE) <= 160):
        print(f"error: line is {len(LINE)} characters, outside 1-160", file=sys.stderr)
        return 1
    if "\n" in LINE or LINE != LINE.strip():
        print("error: line must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"characters: {len(LINE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
