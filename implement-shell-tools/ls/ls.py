import argparse
import locale
import os
import sys

# Sort names the same way as the real ls (using the computer's language settings)
locale.setlocale(locale.LC_ALL, "")

parser = argparse.ArgumentParser(description="ls implementation with python")

parser.add_argument("paths", nargs="*", default=["."])
parser.add_argument("-1", dest="one_per_line", action="store_true")
parser.add_argument("-a", action="store_true")

args = parser.parse_args()

paths = args.paths

exit_code = 0
files = []
directories = []

# Sort each path into a group: missing, file or directory
for path in paths:
    if not os.path.exists(path):
        print(f"ls: cannot access '{path}': No such file or directory", file=sys.stderr)
        exit_code = 2
    elif os.path.isdir(path):
        directories.append(path)
    else:
        files.append(path)

# Print the files first
for file in sorted(files, key=locale.strxfrm):
    print(file)

# Then print what is inside each directory
show_headers = len(paths) > 1   # titles only when more than one path was given
first = len(files) == 0         # True if nothing has been printed yet

for directory in sorted(directories, key=locale.strxfrm):
    if show_headers:
        if not first:
            print()             # an empty line between groups
        print(f"{directory}:")
    first = False

    names = os.listdir(directory)
    if args.a:
        names = names + [".", ".."]
    else:
        names = [name for name in names if not name.startswith(".")]

    for name in sorted(names, key=locale.strxfrm):
        print(name)

sys.exit(exit_code)