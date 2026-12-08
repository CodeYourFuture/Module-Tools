#!/usr/bin/env python3
"""A small reimplementation of `ls` supporting -1 and -a."""

import argparse
import locale
import os
import sys

# Use the user's system collation locale so sorting matches GNU `ls`
# (e.g. case-insensitive ordering). Fall back to the default "C" locale
# if the environment specifies an unsupported/uninstalled locale.
try:
    locale.setlocale(locale.LC_COLLATE, "")
except locale.Error:
    pass

parser = argparse.ArgumentParser(prog="ls.py", description="List directory contents.")
parser.add_argument(
    "-1", dest="one", action="store_true", help="list one file per line"
)
parser.add_argument(
    "-a",
    "--all",
    dest="all",
    action="store_true",
    help="do not ignore entries starting with .",
)
parser.add_argument(
    "paths", nargs="*", default=["."], help="files and directories to list"
)
args = parser.parse_args()

# Print one entry per line when -1 is passed or when output is piped (non-TTY).
sep = "\n" if (args.one or not sys.stdout.isatty()) else "  "
files, dirs, exit_code = [], [], 0

# Separate file arguments from directory arguments so files are printed first,
# matching standard `ls` output order (e.g. `ls sample-files/*`).
for path in args.paths:
    if os.path.isdir(path):
        dirs.append(path)
    elif os.path.lexists(path):
        files.append(path)
    else:
        print(f"ls: cannot access '{path}': No such file or directory", file=sys.stderr)
        exit_code = 2

if files:
    print(*sorted(files, key=locale.strxfrm), sep=sep)

for i, d in enumerate(sorted(dirs, key=locale.strxfrm)):
    # Separate directory sections with a blank line after files or previous dirs.
    if files or i > 0:
        print()
    # Only show the "dir:" header when multiple paths were requested.
    if len(args.paths) > 1:
        print(f"{d}:")
    try:
        names = os.listdir(d)
    except OSError as err:
        print(f"ls: cannot open directory '{d}': {err.strerror}", file=sys.stderr)
        exit_code = 2
        continue

    # Include "." and ".." with -a; otherwise filter out hidden dotfiles.
    names = (
        names + [".", ".."] if args.all else [n for n in names if not n.startswith(".")]
    )
    if names:
        print(*sorted(names, key=locale.strxfrm), sep=sep)

sys.exit(exit_code)
