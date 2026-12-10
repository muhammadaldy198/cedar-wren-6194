# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
TEXT = "No. I never ran them; I merged on an LGTM filed as evidence."
# ponytail: single literal line; edit here only, test pins the gate.
# sharpened: LGTM/evidence stays last and unprimed; stock phrasing retired.


def build_line() -> str:
    """Return the exact one-line reply the program must emit."""
    return TEXT


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_line(), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
