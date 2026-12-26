"""One-Line Cheeseburger Recipe entry.

Writes a single McDonald's-style cheeseburger recipe line to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 160
characters that is not only white space.
"""

import os

LINE = (
    "Toasted bun, smashed salted beef, American cheese melted over "
    "the edges, diced onion, pickles, ketchup, mustard — wrap one "
    "minute so it steams itself perfect."
)

MAX_CHARS = 160


def check(line: str) -> None:
    assert line == line.strip(), "entry must not have surrounding white space"
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, gate is {MAX_CHARS}"
    line.encode("utf-8")  # gate requires valid UTF-8


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
