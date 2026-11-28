# Two Sum: From O(n²) to O(n) With One Idea

▶ **Watch:** https://youtu.be/kRDSkp8Kevo

## Problem

Given a list of integers and a target, return the indices of two different elements that add up to the target. Exactly one answer exists.

## In the video

1. A classic question
2. The problem
3. Brute force
4. The complement trick
5. One-pass hash map
6. Why it's faster
7. Quiz and recap

## Files

- [`solution.py`](solution.py)
- [`test_solution.py`](test_solution.py)

## Run the tests

Nothing to install. Pick one:

- **Windows:** double-click `run_tests.bat` in this folder.
- **macOS / Linux:** `./run_tests.sh` (or `sh run_tests.sh`).
- **Any system**, from the repo root: `python run_tests.py two-sum` (`python3` on macOS/Linux).

It uses pytest if you have it and a small built-in runner if you don't.
Already have pytest? `python -m pytest -q` in this folder works too. Use `python -m pytest`,
not bare `pytest`: on Windows, `pip install pytest` often puts the `pytest` command in a
folder that isn't on PATH, so `pytest` is "not recognized".
