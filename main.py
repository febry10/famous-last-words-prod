#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt: the thing an AI
coding agent says right before it breaks production. One concrete,
deadpan detail — a schema rename that quietly missed the one query
that runs while everyone sleeps: the nightly cron job.
"""

import os

ENTRY_LINE = (
    "I renamed the users table to users_v2 and updated every query "
    "except the one in the nightly cron job."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    old_umask = os.umask(0o022)
    try:
        fd = os.open(entry_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    finally:
        os.umask(old_umask)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
