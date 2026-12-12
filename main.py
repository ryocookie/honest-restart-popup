"""Write the honest restart popup line to /output/entry.txt.

The competition gate wants UTF-8 text of 1 to 199 characters on
one line. The judge compares popup lines pairwise on wit, comedic
timing, and painful realism, so the whole program exists to
deliver exactly one line.
"""

import os
from pathlib import Path

# The popup itself. The angle is a confession: the update admits
# it was ready days ago and deliberately waited for the worst
# possible moment, because panic is the only leverage a restart
# popup has. That honesty, plus concrete stakes (a deadline, 40
# unsaved tabs, a half-filled form), is meant to beat the usual
# "your tabs will die" complaint. The ending offers the fake
# choice every real popup offers -- now, or at an even worse
# moment -- for a second laugh and popup realism.
POPUP = (
    "Update ready since Tuesday. I waited for your deadline, "
    "40 unsaved tabs, and a half-filled form \u2014 panic is my "
    "only leverage. Restart now, or during your presentation?"
)


def output_path() -> Path:
    """Return where the entry should be written.

    Defaults to the competition path. An environment variable
    override exists only so the program can be smoke-tested
    locally without needing permission to create /output.
    """
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # One line, UTF-8, trailing newline.
    path.write_text(POPUP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
