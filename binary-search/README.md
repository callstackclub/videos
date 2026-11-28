# Binary Search and Two Common Off-by-One Bugs

▶ **Watch:** https://youtu.be/CaHgM9cU7V8

## Problem

Given a sorted list and a target, return its index or -1. Contrast the closed interval [lo, hi] and half-open [lo, hi) versions and the overflow-safe midpoint.

## In the video

1. Why it's tricky
2. The closed interval version
3. The rules that keep it correct
4. The two classic bugs
5. Half-open, quiz and recap

## Files

- [`solution.py`](solution.py)
- [`test_solution.py`](test_solution.py)

## Run the tests

Nothing to install. Pick one:

- **Windows:** double-click `run_tests.bat` in this folder.
- **macOS / Linux:** `./run_tests.sh` (or `sh run_tests.sh`).
- **Any system**, from the repo root: `python run_tests.py binary-search` (`python3` on macOS/Linux).

It uses pytest if you have it and a small built-in runner if you don't.
Already have pytest? `python -m pytest -q` in this folder works too. Use `python -m pytest`,
not bare `pytest`: on Windows, `pip install pytest` often puts the `pytest` command in a
folder that isn't on PATH, so `pytest` is "not recognized".
