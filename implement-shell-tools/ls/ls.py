#!/usr/bin/env python3

from collections.abc import Iterator
import os
import pathlib
import sys
import argparse

TAB = "\t"
NEWLINE = "\n"
PADDING_AMOUNT = 6
SPACE = " "


def print_dir(dir: Iterator[os.DirEntry], args):
    end = NEWLINE if args.one_column else SPACE

    if args.all:
        print("./", "../", sep=end, end=end)

    for dir_entry in dir:
        output = dir_entry.name

        if dir_entry.is_dir() and args.append_slash:
            output += "/"

        if args.all or not args.all and dir_entry.name[0] != ".":
            print(output, end=end)

    # needed because there's no newline by default
    if not args.one_column:
        print()


def main():
    parser = argparse.ArgumentParser(
        prog="ls",
        description="Prints the contents of a file",
    )

    # add arguments
    parser.add_argument(
        "file_paths",
        nargs="*",
        type=pathlib.Path,
        default=[pathlib.Path(".")],
    )
    parser.add_argument("-a", "--all", action="store_true", help="show hidden files")
    parser.add_argument(
        "-1",
        action="store_true",
        help="only use one column when printing folder contents",
        dest="one_column",
    )
    parser.add_argument(
        "-p",
        action="store_true",
        help="Append / indicator to directories.",
        dest="append_slash",
        default=True,
    )

    args = parser.parse_args()

    for path in args.file_paths:
        try:
            if path.is_dir():
                dir = os.scandir(path)
                print_dir(dir, args)
            else:
                print(path)

        except OSError as e:
            print(f"{parser.prog}: {path}: {e.strerror}", file=sys.stderr)


if __name__ == "__main__":
    main()
