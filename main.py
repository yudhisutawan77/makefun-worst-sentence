"""One line: the worst sentence you can hear in a code review.

The program resolves its output location, then writes the line
there as entry.txt. No input is read, no network is touched.
"""

import os
import sys

WORST_LINE = "I approved the PR because the diff was too big to read, so I assumed someone else had already reviewed it."


def candidate_locations():
    """Output locations in priority order, first usable one wins."""
    spots = []

    explicit = os.environ.get("ENTRY_OUT")
    if explicit:
        spots.append(
            os.path.join(explicit, "entry.txt")
            if os.path.isdir(explicit)
            else explicit
        )

    graded_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if graded_dir:
        spots.append(os.path.join(graded_dir, "entry.txt"))

    spots.append("/output/entry.txt")
    spots.append(os.path.join(os.getcwd(), "entry.txt"))
    return spots


def emit_line(destination):
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as out:
        out.write(WORST_LINE)


def run():
    for target in candidate_locations():
        try:
            emit_line(target)
            return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    sys.exit(run())
