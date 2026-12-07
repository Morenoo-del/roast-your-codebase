#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes exactly one roast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line is a single sentence, under 180 characters, naming a specific,
recognizable codebase mess: the immortal TODO.
"""

import os

ROAST = (
    "Your codebase's longest-lived employee is a TODO from 2019 — "
    "it survived three rewrites, two layoffs, and every engineer "
    "who swore they'd fix it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        # No trailing newline: the file is exactly the one line, 145 chars.
        f.write(ROAST)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
