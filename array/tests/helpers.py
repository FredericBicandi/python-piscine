import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ["MPLBACKEND"] = "Agg"  # plt.show() won't block

# module names reused across exercise folders
SHARED = ("load_image", "give_bmi", "array2D", "pimp_image", "zoom", "rotate")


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
    """Make an exercise folder importable (and chdir into it for images)."""
    path = os.path.join(ROOT, folder)
    for name in SHARED:
        sys.modules.pop(name, None)
    sys.path.insert(0, path)
    os.chdir(path)
