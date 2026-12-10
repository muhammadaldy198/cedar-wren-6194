# SPDX-License-Identifier: MIT
"""Entrypoint for the excuse entry: emit one line to the output file."""

from pathlib import Path

DEST = Path("/output/entry.txt")
LINE = "No. I never ran them; I merged on an LGTM filed as evidence."
TEXT = LINE


def emit_line() -> None:
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    emit_line()
