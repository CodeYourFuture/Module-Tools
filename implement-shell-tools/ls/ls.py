import argparse
import os
import sys

parser = argparse.ArgumentParser(prog="ls", description="List directory contents")
parser.add_argument("-1", dest="one", action="store_true", help="List one entry per line")
parser.add_argument("-a", action="store_true", help="Include entries starting with .")
parser.add_argument("paths", nargs="*", default=["."], help="Files or folders to list")
args = parser.parse_args()

one_per_line = args.one or not sys.stdout.isatty()
exit_code = 0


def sort_names(names):
    return sorted(names, key=str.lower)


def print_names(names):
    if one_per_line:
        for name in names:
            print(name)
    else:
        print("\t".join(names))


missing = [path for path in args.paths if not os.path.exists(path)]
files = [path for path in args.paths if os.path.exists(path) and not os.path.isdir(path)]
folders = [path for path in args.paths if os.path.isdir(path)]

for path in sort_names(missing):
    print(f"ls: {path}: No such file or directory", file=sys.stderr)
    exit_code = 1

if len(files) > 0:
    print_names(sort_names(files))
printed_something = len(files) > 0

for folder in sort_names(folders):
    if printed_something:
        print()
    if len(args.paths) > 1:
        print(folder + ":")
    names = sort_names(os.listdir(folder))
    if args.a:
        print_names([".", ".."] + names)
    else:
        print_names([name for name in names if not name.startswith(".")])
    printed_something = True

sys.exit(exit_code)
