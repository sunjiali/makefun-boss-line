"""One line to your boss you'd never send.

Written for the make.fun one-line bounty; entry.txt holds the line.
"""

import os
from pathlib import Path

ENTRY = (
    "Per your 11:47 p.m. 'quick question,' I've attached the answer, "
    "my resignation draft, and a calendar invite titled 'boundaries' "
    "— you're optional on all three."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
