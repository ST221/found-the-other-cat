"""Entry for "Late Because Your Cat Sat on Your Shoes".

A text to the boss that answers the obvious question before it is asked.
"""

import os
import sys

MOST = 159  # characters the gate takes

MESSAGE = (
    "I'll miss the 9:00, the cat is asleep on my shoes.",
    "Yes, I own other shoes.",
    "At 8:20 I went to get them, and that's how I found the other cat.",
)


def compose(sentences):
    """One line for the boss; stops if a limit or the order of the story is broken."""
    line = " ".join(sentences)
    if len(line) > MOST or len(line.splitlines()) != 1:
        sys.exit(f"{len(line)} characters, one line of {MOST} allowed")
    first, second = line.find("the cat is asleep on my shoes"), line.find("the other cat")
    if not 0 <= first < second:
        sys.exit("the first cat has to be on the shoes before the other cat is found")
    if not line.endswith("the other cat."):
        sys.exit("the other cat has to come last")
    return line


def main():
    line = compose(MESSAGE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as out:
        out.write(line.encode("utf-8"))
    print(f"{path}, {len(line)} characters: {line}")


if __name__ == "__main__":
    main()
