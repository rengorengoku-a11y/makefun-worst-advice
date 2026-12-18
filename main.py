"""Write the one-line entry for the make.fun worst-advice competition.

The competition gate checks that /output/entry.txt is UTF-8 text of
1 to 140 characters, not only whitespace, on a single line. This program
writes exactly that: one confessional line naming the advice that was
followed and the cost of following it, plus a trailing newline.

The output directory defaults to /output and can be overridden with the
MAKEFUN_OUTPUT_DIR environment variable (used by the local self-test).
"""

import os
from pathlib import Path

# The shipped line: quoted advice, one ordinary scene, and a final clause
# that reveals the cost as an action the narrator actually took.
LINE = (
    "\"Always text back immediately,\" my friend said, so at 7:04 a.m. "
    "I replied 'you too' to news her grandma had died."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    """Assert the line satisfies every gate condition before writing."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} characters"
    assert line.strip(), "entry must not be only whitespace"
    # The judge reads the text exactly as written, so stray edge spaces
    # would waste characters and blunt the first and last words.
    assert line == line.strip(), "entry must not have edge whitespace"
    line.encode("utf-8")  # raises if the text cannot be written as UTF-8


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)}-character entry to {entry_path}")


if __name__ == "__main__":
    main()
