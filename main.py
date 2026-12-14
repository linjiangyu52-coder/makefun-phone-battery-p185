"""Entry for: What Your Phone Battery Really Thinks of You Wins.

One short line, 25 words or fewer, in the voice of a phone battery
down to its last 3% charge, summing up every choice that led to this
moment. The program validates the line against the competition caps
(25 words, 200 characters, one line) and writes it to
/output/entry.txt, where the competition harness reads it.
"""

import os
import sys

# The battery as deadpan witness: it spent the whole concert being
# held up as a camera, so its owner saw none of it live -- and now,
# at 3%, it is still the one expected to get him a taxi home.
LINE = (
    "3%: you watched the whole concert through me, saw none of it live, "
    "and now need me alive to get your taxi home."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(line):
    """Check the line against the gate caps; return a list of problems."""
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line.strip():
        problems.append("line must be a single line")
    words = line.split()
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words, over the {MAX_WORDS}-word cap")
    if len(line) > MAX_CHARS:
        problems.append(f"{len(line)} characters, over the {MAX_CHARS}-character cap")
    return problems


def output_path():
    """Return where the entry text should be written.

    The harness reads /output/entry.txt; fall back to a local output
    directory only when /output is not writable (local test runs).
    """
    preferred = "/output"
    try:
        os.makedirs(preferred, exist_ok=True)
        if os.access(preferred, os.W_OK):
            return os.path.join(preferred, "entry.txt")
    except OSError:
        pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE.split())} words, {len(LINE)} characters; wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
