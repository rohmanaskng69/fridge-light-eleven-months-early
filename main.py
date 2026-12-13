"""Fridge-light entry: the anniversary tier, eleven months early.

Writes one line (149 chars) to /output/entry.txt for the make.fun gate.
The fridge light watched the frozen wedding-cake tier get eaten at
3 a.m. on a mumbled "close enough", and knows the wife will be blamed
at breakfast for a tradition broken eleven months early.
"""

import os

# Leftover, excuse, breakfast blame, last-clause turn: all four beats
# the brief asks for, in the light's own first person ("I lit").
LINE = (
    "I lit the wedding-cake tier you froze for your anniversary; "
    "'close enough,' you mumble, and at breakfast your wife gets "
    "blamed — eleven months early."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write with an explicit mode so the grader can read it as another user.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, LINE.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
