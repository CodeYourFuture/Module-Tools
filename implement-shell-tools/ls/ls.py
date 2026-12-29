#!/usr/bin/env python3

from collections.abc import Iterator
import os
import pathlib
import sys
import argparse
import errno

TAB = "\t"
NEWLINE = "\n"
PADDING_AMOUNT = 6
SPACE = " "


def print_dir(dir: Iterator[os.DirEntry], args) -> str:
    entries = []
    if args.all:
        entries += [(".", True), ("..", True)]

    for dir_entry in dir:
        if args.all or dir_entry.name[0] != ".":
            entries.append((dir_entry.name, dir_entry.is_dir()))

    entries.sort(key=lambda entry: entry[0])

    names = [
        name + "/" if is_dir and args.append_slash else name for name, is_dir in entries
    ]
    end = NEWLINE if args.one_column or not sys.stdout.isatty() else SPACE
    return end.join(names)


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
        default=False,
    )

    args = parser.parse_args()

    files = []
    directories = []
    for path in args.file_paths:
        try:
            if path.is_dir():
                with os.scandir(path) as dir:
                    contents = print_dir(dir, args)
                if len(args.file_paths) > 1:
                    directories.append(f"{path}:{NEWLINE}{contents}")
                else:
                    directories.append(contents)
            elif path.exists():
                files.append(str(path))

            else:
                raise FileNotFoundError(
                    errno.ENOENT, os.strerror(errno.ENOENT), str(path)
                )

        except OSError as e:
            print(f"{parser.prog}: {path}: {e.strerror}", file=sys.stderr)

    sections = []
    if files:
        sections.append(NEWLINE.join(files))
    sections.extend(directories)
    if sections:
        print((NEWLINE * 2 if len(args.file_paths) > 1 else NEWLINE).join(sections))


if __name__ == "__main__":
    main()
