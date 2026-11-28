# Number of Islands: BFS vs DFS, Step by Step

▶ **Watch:** https://youtu.be/p1UPXvmwOKc

## Problem

Given a 2-D grid of '1' (land) and '0' (water), count the islands, where land connects horizontally and vertically. Solve with BFS and with DFS.

## In the video

1. What counts as an island
2. Scan, then flood
3. BFS: rings with a queue
4. DFS: change one word
5. Which one should you use?

## Files

- [`solution.py`](solution.py)
- [`test_solution.py`](test_solution.py)

## Run the tests

Nothing to install. Pick one:

- **Windows:** double-click `run_tests.bat` in this folder.
- **macOS / Linux:** `./run_tests.sh` (or `sh run_tests.sh`).
- **Any system**, from the repo root: `python run_tests.py number-of-islands` (`python3` on macOS/Linux).

It uses pytest if you have it and a small built-in runner if you don't.
Already have pytest? `python -m pytest -q` in this folder works too. Use `python -m pytest`,
not bare `pytest`: on Windows, `pip install pytest` often puts the `pytest` command in a
folder that isn't on PATH, so `pytest` is "not recognized".
