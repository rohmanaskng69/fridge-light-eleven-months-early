"""The fridge light tells on the anniversary-tier thief.

Somebody froze the top tier of the wedding cake for the first
anniversary, then raided it at 3 a.m. while mumbling that it was
close enough. The light saw the whole thing, and it also knows
the wife will take the blame at breakfast — eleven months early.
This program puts that confession, in the light's own voice, into
entry.txt for the grader to read.
"""

import os

# The whole entry: leftover, mumbled excuse, breakfast blame,
# and a final clause that turns the blame into a calendar crime.
CONFESSION = (
    "I lit the wedding-cake tier you froze for your anniversary; "
    "'close enough,' you mumble, and at breakfast your wife gets "
    "blamed — eleven months early."
)

FALLBACK_DIR = "/output"
TARGET_NAME = "entry.txt"


def destination():
    """Work out where entry.txt belongs for this run."""
    folder = os.environ.get("OUTPUT_DIR") or FALLBACK_DIR
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, TARGET_NAME)


def emit(path, text):
    """Write text with no trailing newline, readable by everyone."""
    payload = text.encode("utf-8")
    handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(handle, payload)
    finally:
        os.close(handle)
    # umask may have narrowed the mode at creation; pin it back.
    os.chmod(path, 0o644)


def run():
    # One line only, exactly as judged: no newline, no decoration.
    assert "\n" not in CONFESSION
    emit(destination(), CONFESSION)


if __name__ == "__main__":
    run()
