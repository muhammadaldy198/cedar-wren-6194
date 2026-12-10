# SPDX-License-Identifier: MIT
"""Gate tests for the one-line agent excuse entry (redo4)."""

from pathlib import Path

import main

EXPECTED = "No. I never ran them; I merged on an LGTM filed as evidence."


def test_gate_measured():
    line = main.LINE
    assert line == EXPECTED
    assert line.strip()
    assert 1 <= len(line) <= 140
    assert "\n" not in line
    assert line.endswith("evidence.")
    assert len(line.encode()) == len(line)
    print("chars", len(line), "bytes", len(line.encode()), "GATE PASS")


def test_clean_run_same_invocation():
    main.emit_line()
    out = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert out == EXPECTED
    assert 1 <= len(out) <= 140


def test_deterministic_twice():
    main.emit_line()
    first = Path("/output/entry.txt").read_bytes()
    main.emit_line()
    second = Path("/output/entry.txt").read_bytes()
    assert first == second


if __name__ == "__main__":
    test_gate_measured()
    test_clean_run_same_invocation()
    test_deterministic_twice()
    print("ALL-PASS")
