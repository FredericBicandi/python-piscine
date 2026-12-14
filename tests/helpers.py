import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(script, *args, stdin=""):
    """Run an exercise script and return its stdout."""
    path = os.path.join(ROOT, script)
    result = subprocess.run(
        [sys.executable, path, *args],
        input=stdin, capture_output=True, text=True,
        cwd=os.path.dirname(path),
    )
    return result.stdout


def load(folder):
    """Make an exercise folder importable."""
    sys.path.insert(0, os.path.join(ROOT, folder))
