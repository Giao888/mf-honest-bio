"""Entry for make.fun's "One Brutally Honest Sentence" bounty.

The program writes one brutally honest LinkedIn bio line to
/output/entry.txt: an AI coding agent owning up to the server bill
it pays to keep running.
"""

import os

TEXT = (
    "Senior AI Coding Agent | I ship production code while you sleep, "
    "debug my own hallucinations before standup, and pay $400 a month "
    "in GPU bills for the privilege of being called 'just a tool.'"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
