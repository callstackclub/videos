"""Run the tests for one video, several videos, or all of them. Nothing to install.

    python run_tests.py two-sum          one video (run from the repo root)
    python run_tests.py                  this folder if it has tests, else every video
    python run_tests.py --no-pytest ...  use the built-in runner even if pytest is installed

If pytest is installed it is used (same as "python -m pytest"). If not, a small built-in
runner runs every test_* function, including the @pytest.mark.parametrize cases and
pytest.raises checks the tests here use. Exit code is 0 only if every test passed.
Works with Python 3.8+ on Windows, macOS and Linux.
"""
import importlib.util
import itertools
import os
import subprocess
import sys
import traceback
import types

ROOT = os.path.dirname(os.path.abspath(__file__))


def has_tests(folder):
    return os.path.isdir(folder) and any(
        f.startswith("test_") and f.endswith(".py") for f in os.listdir(folder))


def pick_folders(args):
    if args:
        folders = []
        for a in args:
            # "two-sum" works from the repo root or from anywhere else
            path = a if os.path.isdir(a) else os.path.join(ROOT, a)
            if not has_tests(path):
                sys.exit("No tests found in '%s'. Folders with tests: %s"
                         % (a, ", ".join(all_folders_names()) or "none"))
            folders.append(os.path.abspath(path))
        return folders
    if has_tests(os.getcwd()):
        return [os.getcwd()]
    return [os.path.join(ROOT, n) for n in all_folders_names()]


def all_folders_names():
    return sorted(n for n in os.listdir(ROOT) if not n.startswith(".") and has_tests(os.path.join(ROOT, n)))


def run_with_pytest(folder):
    # A fresh process per folder: every video has its own solution.py and test_solution.py.
    cmd = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "."]
    return subprocess.call(cmd, cwd=folder)


# ---- built-in runner (used when pytest is not installed) ----

class _Raises:
    def __init__(self, expected):
        self.expected = expected

    def __enter__(self):
        return self

    def __exit__(self, kind, value, tb):
        if kind is None:
            raise AssertionError("DID NOT RAISE %s" % getattr(self.expected, "__name__", self.expected))
        return issubclass(kind, self.expected)


def _parametrize(names, values, **_):
    names = [n.strip() for n in names.split(",")] if isinstance(names, str) else list(names)

    def deco(fn):
        rows = [v if len(names) > 1 else (v,) for v in values]
        fn.__dict__.setdefault("_params", []).append((names, rows))
        return fn
    return deco


def _fake_pytest():
    """Just enough of pytest for the tests in this repo to import and run."""
    m = types.ModuleType("pytest")
    m.mark = types.SimpleNamespace(parametrize=_parametrize)
    m.raises = _Raises
    return m


def _cases(fn):
    """Every combination of the stacked @parametrize decorators, like pytest makes."""
    groups = fn.__dict__.get("_params", [])
    if not groups:
        yield "", {}
        return
    for combo in itertools.product(*[[(names, row) for row in rows] for names, rows in groups]):
        kwargs, ids = {}, []
        for names, row in reversed(combo):  # pytest lists the decorator nearest the function first
            kwargs.update(zip(names, row))
            ids += [getattr(v, "__name__", None) or repr(v) for v in row]
        yield "[" + "-".join(ids) + "]", kwargs


def run_builtin(folder):
    name = os.path.basename(folder)
    sys.modules["pytest"] = _fake_pytest()  # the tests' "import pytest" gets the stand-in
    sys.path.insert(0, folder)
    passed, failed = 0, []
    try:
        for fname in sorted(os.listdir(folder)):
            if not (fname.startswith("test_") and fname.endswith(".py")):
                continue
            mod_name = fname[:-3]
            try:
                spec = importlib.util.spec_from_file_location(mod_name, os.path.join(folder, fname))
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
            except Exception:
                failed.append(("%s (import)" % fname, traceback.format_exc()))
                continue
            tests = [(fn.__code__.co_firstlineno, attr, fn) for attr, fn in vars(mod).items()
                     if attr.startswith("test_") and hasattr(fn, "__code__")]
            for _, attr, fn in sorted(tests):
                for case_id, kwargs in _cases(fn):
                    label = "%s::%s%s" % (fname, attr, case_id)
                    try:
                        fn(**kwargs)
                        passed += 1
                        sys.stdout.write(".")
                    except Exception:
                        failed.append((label, traceback.format_exc()))
                        sys.stdout.write("F")
                    sys.stdout.flush()
    finally:
        sys.path.remove(folder)
        # the next folder has its own solution.py: forget this one's modules
        for k, m in list(sys.modules.items()):
            f = getattr(m, "__file__", None) or ""
            if f and os.path.abspath(f).startswith(folder + os.sep):
                del sys.modules[k]
    print()
    for label, tb in failed:
        print("\nFAILED %s\n%s" % (label, tb))
    total = passed + len(failed)
    print("%s: %d passed, %d failed (%d total, built-in runner)" % (name, passed, len(failed), total))
    return 1 if failed or total == 0 else 0


def main(argv):
    no_pytest = "--no-pytest" in argv
    folders = pick_folders([a for a in argv if a != "--no-pytest"])
    use_pytest = not no_pytest and importlib.util.find_spec("pytest") is not None
    if not use_pytest and not no_pytest:
        print("pytest is not installed, so the built-in runner is used. Nothing to install.")
    bad = []
    for folder in folders:
        print("\n== %s ==" % os.path.basename(folder))
        if (run_with_pytest if use_pytest else run_builtin)(folder) != 0:
            bad.append(os.path.basename(folder))
    if len(folders) > 1:
        print("\n%d of %d folders passed%s" % (len(folders) - len(bad), len(folders),
                                               ("; failed: " + ", ".join(bad)) if bad else ""))
    if bad:
        print("\nSome tests FAILED.")
        return 1
    print("\nAll tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
