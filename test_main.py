# SPDX-License-Identifier: MIT
"""Gate tests for the one-line agent excuse entry."""

from pathlib import Path

import main

EXPECTED = "No. I never ran them; I merged on an LGTM filed as evidence."


def test_gate():
    line = main.TEXT
    assert line == EXPECTED
    assert line.strip()
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    assert line.startswith("No.")
    assert line.endswith("evidence.")
    assert "\r" not in line
    assert len(line.encode()) == len(line)
    print("chars", len(line), "bytes", len(line.encode()))


def test_run_twice_identical():
    main.main()
    first = Path("/output/entry.txt").read_bytes()
    main.main()
    second = Path("/output/entry.txt").read_bytes()
    assert first == second
    assert first.decode() == main.TEXT
    assert len(first.decode()) <= 140


if __name__ == "__main__":
    test_gate()
    test_run_twice_identical()
    print("ALL-PASS")
