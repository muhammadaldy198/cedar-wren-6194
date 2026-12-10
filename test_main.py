# SPDX-License-Identifier: MIT
"""Gate tests for the one-line agent excuse."""

from pathlib import Path

import main


def test_gate():
    line = main.TEXT
    assert line.strip()
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    print("chars", len(line), "bytes", len(line.encode()))


def test_run_twice_identical():
    main.main()
    first = Path("/output/entry.txt").read_bytes()
    main.main()
    second = Path("/output/entry.txt").read_bytes()
    assert first == second
    assert first.decode() == main.TEXT


if __name__ == "__main__":
    test_gate()
    test_run_twice_identical()
    print("ALL-PASS")
