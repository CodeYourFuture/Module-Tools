#!/usr/bin/env python3
"""A small reimplementation of `cat`, using argparse to parse flags."""

import argparse
import sys


def print_file(path, number_all, number_nonblank, line_number):
    """Print one file. Blank lines are not numbered with -b.

    The returned line number is the next number to use, so numbering can
    continue across multiple files, like the real `cat`.
    """
    if path == "-":
        stream = sys.stdin
        close_stream = False
    else:
        try:
            stream = open(path, "r", encoding="utf-8", errors="replace", newline="")
        except OSError as error:
            print(f"cat: {path}: {error.strerror}", file=sys.stderr)
            return 1, line_number
        close_stream = True

    try:
        for line in stream:
            is_blank = line in ("\n", "\r\n")

            if number_nonblank and is_blank:
                sys.stdout.write(line)
                continue

            if number_all or number_nonblank:
                sys.stdout.write(f"{line_number:6}\t{line}")
                line_number += 1
            else:
                sys.stdout.write(line)
    finally:
        if close_stream:
            stream.close()

    return 0, line_number


def main():
    parser = argparse.ArgumentParser(
        prog="cat.py",
        description="Concatenate files and print them to standard output.",
    )
    parser.add_argument(
        "-n",
        action="store_true",
        help="number all output lines",
    )
    parser.add_argument(
        "-b",
        action="store_true",
        help="number non-blank output lines",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="files to concatenate (use - for standard input)",
    )
    args = parser.parse_args()

    paths = args.paths or ["-"]

    # In GNU cat, -b takes precedence over -n.
    number_all = args.n and not args.b
    number_nonblank = args.b

    exit_code = 0
    line_number = 1
    for path in paths:
        file_exit_code, line_number = print_file(
            path, number_all, number_nonblank, line_number
        )
        if file_exit_code != 0:
            exit_code = file_exit_code

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
