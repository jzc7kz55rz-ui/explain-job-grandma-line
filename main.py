"""Explain your job to grandma, in one line.

Grandma understands teachers and hall monitors, so the
job becomes: teach computers to do the homework, then
spend all day checking they did not cheat on it.
That is both halves of working with AI agents, in
words that need no technical vocabulary at all.
The program below simply writes the line to entry.txt,
after checking it fits the competition's character gate.
"""

import os

ENTRY = "Grandma, I teach computers to do my homework, then spend all day checking they didn't cheat — I'm basically their teacher and their hall monitor."
MAX_CHARS = 200  # the gate accepts 1..200 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
