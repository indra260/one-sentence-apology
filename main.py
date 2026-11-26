"""The One-Sentence Apology Your Agent Owes You — entry program.

Writes a single sentence of apology to /output/entry.txt.

The gate allows 1 to 200 characters. This program also insists the text
is exactly one sentence — one full stop, at the end, and no other
sentence-ending punctuation — because the brief asks for one clean
sentence with nothing tacked on after the laugh.
"""

import os
import sys
from pathlib import Path

# One sentence of apology: a confident hour spent on the wrong question.
ENTRY_TEXT = (
    "I'm sorry I confidently answered the wrong question for an hour "
    "and only noticed when you sighed."
)

MAX_CHARS = 200


def check_entry(text: str) -> None:
    """Raise SystemExit with a message if the line breaks the gate."""
    if not text or not text.strip():
        sys.exit("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        sys.exit(f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("entry must be exactly one sentence ending in a full stop")
    if "?" in text or "!" in text:
        sys.exit("entry must be one plain sentence, no questions or exclamations")


def main() -> None:
    check_entry(ENTRY_TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write the sentence exactly, with no trailing newline: the gate
    # counts every character in the file, so the file must equal the line.
    target.write_text(ENTRY_TEXT, encoding="utf-8")
    print(f"wrote {len(ENTRY_TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
