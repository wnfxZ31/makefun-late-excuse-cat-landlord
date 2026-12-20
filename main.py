"""One-line excuse for being late to work.

Craft notes: the excuse needed a culprit everyone believes in (a cat),
a concrete crime (hiding the keys), and a twist that reframes the cat's
smug stare as a business transaction. "Tiny landlord" does the visual
work; "collecting rent in eye contact" lands the punchline last, where
a one-liner wants it. Earlier drafts blamed traffic and alarm clocks,
but those are excuses a boss has heard a thousand times. Nobody has a
prepared response for being held hostage by their own pet's rent policy.
"""

import os
import stat

LINE = (
    "Sorry I'm late; my cat hid my keys, then sat on them like a tiny "
    "landlord collecting rent in eye contact."
)
MAX_CHARS = 160


def main() -> None:
    # The gate accepts 1..500 characters; the brief asks for at most 160.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
