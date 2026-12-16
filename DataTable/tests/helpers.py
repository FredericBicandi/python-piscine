import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHOW = os.environ.get("SHOW") == "1"


def run(script, *args):
    """Run an exercise script and return the CompletedProcess.

    SHOW=1 (individual make targets): print the script's output and let
    plot windows open. Otherwise (make test_all): stay silent and force
    the non-GUI 'Agg' backend so plt.show() returns immediately.
    """
    path = os.path.join(ROOT, script)
    env = dict(os.environ)
    if not SHOW:
        env["MPLBACKEND"] = "Agg"
    result = subprocess.run(
        [sys.executable, path, *args],
        capture_output=True, text=True,
        cwd=os.path.dirname(path), env=env,
    )
    if SHOW:
        print(f"\n----- {script} -----")
        print(result.stdout, end="")
        print("-" * (len(script) + 12))
    return result


def load(folder):
    """Make an exercise folder importable."""
    sys.path.insert(0, os.path.join(ROOT, folder))
