#!/usr/bin/env python3
"""A small reimplementation of `cat`, using argparse to parse flags."""

import argparse
import shutil
import sys

CHUNK_SIZE = 65536


def print_file(path, number_all, number_nonblank, line_number, at_line_start):
    """Print one file as raw bytes. Blank lines are not numbered with -b.

    Returns (exit_code, line_number, at_line_start) so numbering and line
    boundaries continue across multiple files, like the real `cat`.
    """
    if path == "-":
        stream = sys.stdin.buffer
        close_stream = False
    else:
        try:
            stream = open(path, "rb")
        except OSError as error:
            print(f"cat: {path}: {error.strerror}", file=sys.stderr)
            return 1, line_number, at_line_start
        close_stream = True

    out = sys.stdout.buffer

    try:
        if not number_all and not number_nonblank:
            shutil.copyfileobj(stream, out, length=CHUNK_SIZE)
            return 0, line_number, at_line_start

        while chunk := stream.read(CHUNK_SIZE):
            start = 0
            chunk_len = len(chunk)

            while start < chunk_len:
                if at_line_start:
                    is_blank = chunk[start] == ord("\n")
                    if number_all or (number_nonblank and not is_blank):
                        out.write(f"{line_number:6}\t".encode("ascii"))
                        line_number += 1
                    at_line_start = False

                newline_index = chunk.find(b"\n", start)
                if newline_index == -1:
                    out.write(chunk[start:])
                    break

                out.write(chunk[start : newline_index + 1])
                start = newline_index + 1
                at_line_start = True
    finally:
        out.flush()
        if close_stream:
            stream.close()

    return 0, line_number, at_line_start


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

    # -b takes precedence over -n.
    number_all = args.n and not args.b
    number_nonblank = args.b

    exit_code = 0
    line_number = 1
    at_line_start = True
    for path in paths:
        file_exit_code, line_number, at_line_start = print_file(
            path, number_all, number_nonblank, line_number, at_line_start
        )
        if file_exit_code != 0:
            exit_code = file_exit_code

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
