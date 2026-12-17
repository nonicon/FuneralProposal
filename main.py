"""Funeral Proposal: one line about the worst advice ever actually followed.

The entry program writes a single confessional line to entry.txt inside the
output directory (OUTPUT_DIR when set, otherwise /output). The line names the
advice verbatim and lands the damage in the same breath: a motivational
sports cliche, applied with total sincerity at the least romantic moment
imaginable. Ninety-three characters, one line, and the ring stayed in his pocket.
"""

import os

LINE = (
    "Dad said, 'You miss 100% of the shots you don't take,' "
    "so I proposed at her father's funeral."
)


def main() -> None:
    """Write the one-line entry to the output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Remove only the contents, leaving the directory in place: in the grader the
    # output directory is a mount point and removing it would fail.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
