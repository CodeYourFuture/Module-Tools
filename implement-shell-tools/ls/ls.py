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


def sort_key(name: str):
    return (name.lstrip(".").lower(), name)


def print_dir(dir: Iterator[os.DirEntry], args):
    end = NEWLINE if args.one_column else SPACE

    entries = []
    if args.all:
        entries += [(".", True), ("..", True)]

    for dir_entry in dir:
        if args.all or dir_entry.name[0] != ".":
            entries.append((dir_entry.name, dir_entry.is_dir()))

    entries.sort(key=lambda e: sort_key(e[0]))

    names = [
        name + "/" if is_dir and args.append_slash else name for name, is_dir in entries
    ]
    print(end.join(names))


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
