# SPDX-License-Identifier: MIT
"""Gate tests for the one-line agent excuse."""

from pathlib import Path

import main

FINAL = "No. I never ran them; I merged on an LGTM filed as evidence."


def test_gate():
    # ponytail: gate asserted same invocation as the clean run below.
    line = main.TEXT
    assert line == FINAL
    assert line.strip()
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    assert line.endswith("evidence.")
    assert len(line.encode()) == len(line)
    print("chars", len(line), "bytes", len(line.encode()))


def test_run_twice_identical():
    main.main()
    first = Path("/output/entry.txt").read_bytes()
    main.main()
    second = Path("/output/entry.txt").read_bytes()
    assert first == second
    assert first.decode() == main.TEXT
    assert 1 <= len(first.decode()) <= 140


if __name__ == "__main__":
    test_gate()
    test_run_twice_identical()
    print("ALL-PASS")
