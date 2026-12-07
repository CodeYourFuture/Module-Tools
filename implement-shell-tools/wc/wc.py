#!/usr/bin/env python3
"""A reimplementation of `wc` supporting -l, -w, and -c."""

import argparse
import os
import sys


def count_bytes(data):
    lines = data.count(b"\n")
    words = len(data.split())
    byte_count = len(data)
    return lines, words, byte_count


def main():
    parser = argparse.ArgumentParser(
        prog="wc.py",
        description="Print newline, word, and byte counts for each FILE.",
    )
    parser.add_argument(
        "-l", "--lines", action="store_true", help="print the newline counts"
    )
    parser.add_argument(
        "-w", "--words", action="store_true", help="print the word counts"
    )
    parser.add_argument(
        "-c", "--bytes", action="store_true", help="print the byte counts"
    )
    parser.add_argument(
        "files", nargs="*", help="files to count (defaults to standard input)"
    )
    args = parser.parse_args()

    # If no flags are specified, default to showing all three (-l -w -c)
    if not (args.lines or args.words or args.bytes):
        args.lines = args.words = args.bytes = True

    active_indices = [
        idx
        for idx, enabled in enumerate((args.lines, args.words, args.bytes))
        if enabled
    ]

    results = []
    totals = [0, 0, 0]
    exit_code = 0

    if not args.files:
        counts = count_bytes(sys.stdin.buffer.read())
        results.append((counts, ""))
    else:
        for path in args.files:
            if os.path.isdir(path):
                print(f"wc: {path}: Is a directory", file=sys.stderr)
                results.append(((0, 0, 0), path))
                exit_code = 1
                continue

            try:
                with open(path, "rb") as f:
                    counts = count_bytes(f.read())
            except OSError as err:
                print(f"wc: {path}: {err.strerror}", file=sys.stderr)
                exit_code = 1
                continue

            results.append((counts, path))
            for i in range(3):
                totals[i] += counts[i]

    if len(args.files) > 1:
        results.append((tuple(totals), "total"))

    # wc in Unix aligns all numeric columns to the width of the largest displayed number
    all_displayed = [counts[i] for counts, _ in results for i in active_indices]
    col_width = max((len(str(n)) for n in all_displayed), default=1)
    if len(args.files) <= 1 and len(active_indices) == 1:
        col_width = 1  # Single file + single flag has no leading padding in wc in Unix

    for counts, label in results:
        numbers = " ".join(f"{counts[i]:>{col_width}}" for i in active_indices)
        print(f"{numbers} {label}".rstrip())

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
