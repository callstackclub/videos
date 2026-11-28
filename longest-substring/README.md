# Sliding Window: Longest Substring Without Repeats

▶ **Watch:** https://youtu.be/KYHpJjKupAk

## Problem

Given a string, find the length of the longest contiguous substring that has no repeated characters.

## In the video

1. The question
2. Brute force
3. The sliding window idea
4. Watch it run
5. Why it's O(n), quiz and recap

## Files

- [`solution.py`](solution.py)
- [`test_solution.py`](test_solution.py)

## Run the tests

Nothing to install. Pick one:

- **Windows:** double-click `run_tests.bat` in this folder.
- **macOS / Linux:** `./run_tests.sh` (or `sh run_tests.sh`).
- **Any system**, from the repo root: `python run_tests.py longest-substring` (`python3` on macOS/Linux).

It uses pytest if you have it and a small built-in runner if you don't.
Already have pytest? `python -m pytest -q` in this folder works too. Use `python -m pytest`,
not bare `pytest`: on Windows, `pip install pytest` often puts the `pytest` command in a
folder that isn't on PATH, so `pytest` is "not recognized".
