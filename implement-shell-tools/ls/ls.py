
import argparse
import os
import sys

parser = argparse.ArgumentParser(description="ls implementation with python")

parser.add_argument("paths", nargs="*", default=["."])
parser.add_argument("-1", dest="one_per_line", action="store_true")
parser.add_argument("-a", action="store_true")

args = parser.parse_args()

paths = args.paths

exit_code = 0

for directory in paths:
    try:
        names = os.listdir(directory)
    except FileNotFoundError:
        print(f"ls: cannot access '{directory}': No such file or directory", file=sys.stderr)
        exit_code = 2
        continue
    if args.a:
        names = names + [".", ".."]
    else:
          names = [name for name in names if not name.startswith(".")]

    for name in sorted(names):
        print(name)

sys.exit(exit_code)