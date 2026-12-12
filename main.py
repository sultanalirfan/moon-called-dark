# SPDX-License-Identifier: MIT
"""One Line: The Moon's Review of Earth.

Writes one line (119 of the allowed 140 characters) in the Moon's voice
to entry.txt in the grader's output directory.

The grievance comes first, the evidence second. Humans named the half
of the Moon they cannot see the "dark side", although it gets as much
sunlight as the near side. Against that insult the Moon sets two
services no other speaker can claim: tidal friction with the Moon
stretched Earth's day from roughly six hours to twenty-four, and the
Moon's gravity holds Earth's axial tilt steady enough for regular
seasons. Four billion years of that, repaid with a misnomer.
"""

import os

LINE = (
    "The half of me you can't see, you called dark. "
    "I slowed your days and steadied your seasons, and that's the name I get?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
