#!/usr/bin/env python3
"""A reimplementation of `wc` supporting -l, -w, and -c."""

import argparse
import os
import stat
import sys

CHUNK_SIZE = 65536


def count_stream(stream):
    """Count lines, words, and bytes from a binary stream in O(1) memory."""
    lines = 0
    words = 0
    byte_count = 0
    ends_in_word = False

    # Use read1() instead of read() so at most one underlying OS read is made
    # per iteration. On an interactive terminal, read() would keep waiting to
    # fill CHUNK_SIZE and require pressing Ctrl+D twice to signal EOF.
    while chunk := stream.read1(CHUNK_SIZE):
        lines += chunk.count(b"\n")
        byte_count += len(chunk)

        words_in_chunk = len(chunk.split())
        if words_in_chunk > 0:
            # Avoid double-counting a word split across a chunk boundary.
            if ends_in_word and not chunk[:1].isspace():
                words_in_chunk -= 1
            words += words_in_chunk

        ends_in_word = not chunk[-1:].isspace()

    return lines, words, byte_count


def compute_column_width(files, active_count):
    """Match GNU `wc` column width calculation using file metadata.

    GNU `wc` chooses column alignment before reading any file contents:
    - Single input + single flag (e.g. `wc -l file`): width 1 (no padding).
    - Reading only from stdin with multiple columns: width 7 (unknown size).
    - Multiple files or columns: right-align to the digit width of the total
      byte size across regular files, with a minimum width of 7 if any input
      is non-regular (such as stdin `-` or a directory).
    """
    # Rule 1: One file (or stdin) and one requested count needs no padding.
    if len(files) <= 1 and active_count == 1:
        return 1

    # Rule 2: Stdin with multiple columns has no known size ahead of time.
    if not files:
        return 7

    # Rule 3: Sum regular file sizes via stat() so widths stay aligned across
    # all rows (including the final `total` row) without buffering file data.
    total_size = 0
    has_non_regular = False

    for path in files:
        if path == "-":
            # Stdin has no stat size, so fall back to GNU wc's 7-char minimum.
            has_non_regular = True
            continue
        try:
            st = os.stat(path)
        except OSError:
            # Missing/unreadable files will be reported during the main loop.
            continue
        if stat.S_ISREG(st.st_mode):
            total_size += st.st_size
        else:
            # Directories, pipes, or device files don't have meaningful sizes.
            has_non_regular = True

    min_width = 7 if has_non_regular else 1
    return max(min_width, len(str(total_size)))


def format_row(counts, active_indices, col_width, label=""):
    numbers = " ".join(f"{counts[i]:>{col_width}}" for i in active_indices)
    return f"{numbers} {label}" if label else numbers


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

    # If no flags are specified, default to showing all three (-l -w -c).
    if not (args.lines or args.words or args.bytes):
        args.lines = args.words = args.bytes = True

    active_indices = [
        idx
        for idx, enabled in enumerate((args.lines, args.words, args.bytes))
        if enabled
    ]

    col_width = compute_column_width(args.files, len(active_indices))
    totals = [0, 0, 0]
    exit_code = 0

    if not args.files:
        counts = count_stream(sys.stdin.buffer)
        print(format_row(counts, active_indices, col_width))
        return exit_code

    for path in args.files:
        if path == "-":
            counts = count_stream(sys.stdin.buffer)
        else:
            try:
                with open(path, "rb") as f:
                    counts = count_stream(f)
            except IsADirectoryError as err:
                # Match GNU wc: report the directory error on stderr and still
                # output zero counts for the directory entry.
                print(f"wc: {path}: {err.strerror}", file=sys.stderr)
                print(format_row((0, 0, 0), active_indices, col_width, path))
                exit_code = 1
                continue
            except OSError as err:
                print(f"wc: {path}: {err.strerror}", file=sys.stderr)
                exit_code = 1
                continue

        print(format_row(counts, active_indices, col_width, path))
        for i in range(3):
            totals[i] += counts[i]

    if len(args.files) > 1:
        print(format_row(tuple(totals), active_indices, col_width, "total"))

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
