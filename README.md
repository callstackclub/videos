# Call Stack Club: code from the videos

Coding interviews and system design, animated step by step. Here is the code behind every video on **[youtube.com/@callstackclub](https://www.youtube.com/@callstackclub)**.

Every algorithm folder has the solution from the video, plus the tests that run it. The animations in those videos step through the same algorithm.

## How to use
```bash
git clone https://github.com/callstackclub/videos
cd videos
python run_tests.py two-sum   # one video (python3 on macOS/Linux)
python run_tests.py           # every video with tests
```
Nothing to install. Or open a video folder and double-click `run_tests.bat` (Windows) or run `./run_tests.sh` (macOS/Linux).

`run_tests.py` uses pytest if you have it and a small built-in runner if you don't. If you run pytest yourself, use `python -m pytest`, not bare `pytest`: on Windows, `pip install pytest` often puts the `pytest` command in a folder that isn't on PATH, so `pytest` is "not recognized".

Python 3.10+ for the solutions, 3.13+ for the HTTPS companion script. No other dependencies.

Spot a bug or have a better solution? Open an issue or a pull request. If it's good, it might end up in a video.

## Videos
<!-- index -->
| Video | Type | Watch |
|---|---|---|
| [Two Sum: From O(n²) to O(n) With One Idea](two-sum/) | Coding interview | [▶ video](https://youtu.be/kRDSkp8Kevo) |
| [Inside HTTPS: TLS 1.3 Handshake and Trust Chains](https-explained/) | System design | [▶ video](https://youtu.be/LSgT7QlCIXM) |
| [Sliding Window: Longest Substring Without Repeats](longest-substring/) | Coding interview | [▶ video](https://youtu.be/KYHpJjKupAk) |
| [What Really Happens When You Hit Enter on a URL](type-a-url/) | System design | [▶ video](https://youtu.be/kfNqKqE9a6c) |
| [Binary Search and Two Common Off-by-One Bugs](binary-search/) | Coding interview | [▶ video](https://youtu.be/CaHgM9cU7V8) |
| [Number of Islands: BFS vs DFS, Step by Step](number-of-islands/) | Coding interview | [▶ video](https://youtu.be/p1UPXvmwOKc) |
| [Scaling an App From 1 to 1 Million Users, Step by Step](scale-to-1m/) | System design | [▶ video](https://youtu.be/dht9TtQvCHU) |
| [Python for Beginners #1: Variables and Types](python-beginner-1-basics/) | Tutorial | [▶ video](https://youtu.be/O2mn8UwfahA) |
| [Python for Beginners #2: Loops and Lists](python-beginner-2-lists-loops/) | Tutorial | [▶ video](https://youtu.be/6hiO5DmX_58) |
| [Python for Beginners #3: Functions and Errors](python-beginner-3-functions/) | Tutorial | [▶ video](https://youtu.be/gP8WcAm88F8) |
| [Python for Beginners #4: 10 Tips and Tricks](python-beginner-4-tips/) | Tutorial | [▶ video](https://youtu.be/mi_K8q-elZQ) |
| [Python names, objects and the mutable default trap](python-mutable-defaults/) | Tutorial | [▶ video](https://youtu.be/iRSUU8Vwl_0) |
| [Python generators: lazy values with yield](python-generators/) | Tutorial | [▶ video](https://youtu.be/V1Zi-sPQ4sY) |
| [Python decorators, built step by step](python-decorators/) | Tutorial | [▶ video](https://youtu.be/12x2Ku8-syE) |
| [Python context managers: what with really does](python-context-managers/) | Tutorial | [▶ video](https://youtu.be/1me1IpYW7zQ) |
