#!/usr/bin/env python3
import os
import sys

args = sys.argv[1:]
show_all = "-a" in args
one_column = "-1" in args
paths = [arg for arg in args if not arg.startswith("-")]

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

for path in paths:
    try:
        os.listdir(path)
        folders.append(path)
    except OSError:
        files.append(path)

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
