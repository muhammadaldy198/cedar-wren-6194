# SPDX-License-Identifier: MIT
"""Gate tests for the one-line agent excuse entry."""

import json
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


def test_output_file_shape():
    main.main()
    raw = Path("/output/entry.txt").read_bytes()
    text = raw.decode("utf-8")
    assert text == EXPECTED
    assert raw.endswith(b".")
    assert b"\r\n" not in raw
    assert len(raw) == len(text.encode("utf-8"))


def test_repo_files_present():
    root = Path(__file__).parent
    assert (root / "main.py").exists()
    assert (root / "README.md").exists()
    assert (root / "LICENSE").exists()
    readme = (root / "README.md").read_text(encoding="utf-8")
    assert "cedar-wren-6194" in readme
    assert "make.fun/badge/" in readme


def test_owner_file_shape():
    root = Path(__file__).parent
    owner = json.loads((root / ".makefun/owner.json").read_text(encoding="utf-8"))
    assert "wallet" in owner
    assert len(owner["wallet"]) <= 44


def test_gate_is_one_spoken_line():
    line = main.TEXT
    assert line.count(".") >= 2
    assert "LGTM" in line
    assert "evidence" in line
    spoken = " ".join(line.split())
    assert spoken == line


if __name__ == "__main__":
    test_gate()
    test_run_twice_identical()
    test_output_file_shape()
    test_repo_files_present()
    test_owner_file_shape()
    test_gate_is_one_spoken_line()
    print("ALL-PASS")
