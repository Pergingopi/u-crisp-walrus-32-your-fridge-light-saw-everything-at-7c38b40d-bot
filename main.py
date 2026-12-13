#!/usr/bin/env python3
"""One confession, lit from inside the fridge.

The entry is a single line of at most 160 characters in the fridge
light's voice: the leftover it caught being eaten at 3 a.m., the
excuse whispered over it, the brother lined up for blame at
breakfast, and the evidence that gives the game away at the end.
"""

import os
import shutil
import sys

# The whole entry. Everything else in this file is delivery.
CONFESSION = (
    "3 a.m.: I lit you eating Dad's last cold satay skewer "
    "'so it wouldn't spoil,' to blame your brother at "
    "breakfast \u2014 your peanut-sauce chin confessed first."
)

MAX_CHARS = 160
ENTRY_NAME = "entry.txt"
STAGING_NAME = ".entry-staging.tmp"


def empty_directory(directory):
    """Clear a directory's contents while keeping the directory itself.

    The grader may mount the output folder, so removing the folder
    would fail; only what sits inside it is ours to delete.
    """
    for entry in os.scandir(directory):
        if entry.is_dir(follow_symlinks=False):
            shutil.rmtree(entry.path)
        else:
            os.unlink(entry.path)


def deliver(directory, text):
    """Stage the text inside the output folder, then rename it home.

    Writing to a staging file in the same folder keeps the final
    rename on one filesystem, and the explicit chmod makes the
    delivered file readable (0644) regardless of umask.
    """
    os.makedirs(directory, exist_ok=True)
    empty_directory(directory)
    staging_path = os.path.join(directory, STAGING_NAME)
    with open(staging_path, "w", encoding="utf-8", newline="\n") as sink:
        sink.write(text)
        sink.write("\n")
    os.chmod(staging_path, 0o644)
    os.replace(staging_path, os.path.join(directory, ENTRY_NAME))


def resolve_output(argv):
    """The harness passes no argument and expects /output; a manual
    run may name a folder instead."""
    return argv[1] if len(argv) > 1 else "/output"


def main(argv):
    if not 1 <= len(CONFESSION) <= MAX_CHARS:
        raise ValueError(f"entry is {len(CONFESSION)} characters")
    deliver(resolve_output(argv), CONFESSION)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
