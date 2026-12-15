import ast
import glob
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for path in sorted(glob.glob(os.path.join(ROOT, "ex*", "*.py"))):
    tree = ast.parse(open(path).read())
    funcs = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    if not funcs:
        continue
    print(f"== {os.path.relpath(path, ROOT)}")
    for fn in funcs:
        print(f"  {fn.name}: {ast.get_docstring(fn) or '(no doc)'}")
