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


def main():
    parser = argparse.ArgumentParser(
        prog="wc",
        description="Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified.",
    )

    # add arguments
    parser.add_argument(
        "file_paths",
        nargs="+",
        type=pathlib.Path,
        default=[pathlib.Path(".")],
    )

    parser.add_argument(
        "-l", "--lines", action="store_true", help="print the line count"
    )
    parser.add_argument(
        "-w", "--words", action="store_true", help="print the word count"
    )
    parser.add_argument(
        "-c", "--bytes", action="store_true", help="print the byte count"
    )

    # parser.add_argument(
    #     "-l",
    #     action="store_true",
    #     help="only use one column when printing folder contents",
    #     dest="one_column",
    # )
    # parser.add_argument(
    #     "-p",
    #     action="store_true",
    #     help="Append / indicator to directories.",
    #     dest="append_slash",
    #     default=True,
    # )

    args = parser.parse_args()

    for path in args.file_paths:
        try:
            if path.is_file():
                print("File")

        except OSError as e:
            print(f"{parser.prog}: {path}: {e.strerror}", file=sys.stderr)


if __name__ == "__main__":
    main()
