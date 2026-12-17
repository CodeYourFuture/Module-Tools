#!/usr/bin/env python3
import argparse
import os
import sys

parser = argparse.ArgumentParser()
parser.add_argument("-1", dest="one_column", action="store_true")
parser.add_argument("-a", dest="show_all", action="store_true")
parser.add_argument("paths", nargs="*")
args = parser.parse_args()

one_column = args.one_column
show_all = args.show_all
paths = args.paths

if len(paths) == 0:
    paths.append(".")


def print_names(names):
    if one_column:
        for name in names:
            print(name)
    else:
        line = ""
        for name in names:
            line += f"{name:<20}"
        print(line)


files = []
folders = []
exit_code = 0

for path in paths:
    try:
        os.listdir(path)
        folders.append(path)
    except NotADirectoryError:
        files.append(path)
    except FileNotFoundError:
        print(f"ls: {path}: No such file or directory", file=sys.stderr)
        exit_code = 1

if len(files) > 0:
    print_names(files)

need_blank_line = len(files) > 0

for folder in folders:
    if len(paths) > 1:
        if need_blank_line:
            print("")
        print(folder + ":")
    need_blank_line = True

    names = os.listdir(folder)

    if show_all:
        names.extend([".", ".."])
    else:
        names = [name for name in names if not name.startswith(".")]

    names.sort()
    print_names(names)

sys.exit(exit_code)