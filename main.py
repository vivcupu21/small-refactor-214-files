# SPDX-License-Identifier: MIT
"""Write one deadpan commit message for a 'small refactor' that touched 214 files.

The program is intentionally tiny: it emits a single line of commit voice to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set), exactly as the
house gate expects -- one line, UTF-8, well under the 140-character cap.
"""

import os

COMMIT_LINE = (
    "refactor: minor tidy-up, only 214 files - +12,483/-11,902 lines, "
    "no functional changes, CI is green, please don't read the diff"
)


def main() -> None:
    # The house gate refuses anything outside 1..140 chars or with a newline,
    # so assert the shape here instead of shipping a silent failure.
    assert 1 <= len(COMMIT_LINE) <= 140, "commit line outside gate range"
    assert "\n" not in COMMIT_LINE, "commit line must stay a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        # No trailing newline: the file holds exactly the commit line, so the
        # byte count the leaderboard shows is the line itself, nothing extra.
        fh.write(COMMIT_LINE)


if __name__ == "__main__":
    main()
