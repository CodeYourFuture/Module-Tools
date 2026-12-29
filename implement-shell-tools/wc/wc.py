#!/usr/bin/env python3

from collections.abc import Iterator
import sys
import argparse
from pathlib import Path

TAB = "\t"
NEWLINE = "\n"
PADDING_AMOUNT = 6
SPACE = " "


def count_file(path: Path) -> dict[str, int]:
    data = path.read_bytes()
    return {
        "lines": data.count(b"\n"),
        "words": len(data.split()),
        "bytes": len(data),
    }


def selected_fields(args) -> list[str]:
    chosen = [name for name in ("lines", "words", "bytes") if getattr(args, name)]
    # No flags given: show everything, like wc does
    return chosen or ["lines", "words", "bytes"]


def print_info(path: Path, args, counts: dict[str, int], width: int):
    fields = selected_fields(args)

    columns = [str(counts[name]).rjust(width) for name in fields]
    print(*columns, path)


def main():
    error_code = 0
    parser = argparse.ArgumentParser(
        prog="wc",
        description="Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified.",
    )

    # add arguments
    parser.add_argument(
        "file_paths",
        nargs="+",
        type=Path,
        default=[Path(".")],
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

    args = parser.parse_args()

    file_info = []
    for path in args.file_paths:
        try:
            file_info.append((path, count_file(path)))

        except OSError as e:
            error_code = 1
            print(f"{parser.prog}: {path}: {e.strerror}", file=sys.stderr)

    fields = selected_fields(args)
    totals = {
        name: sum(counts[name] for _, counts in file_info)
        for name in ("lines", "words", "bytes")
    }
    width = max(
        (len(str(counts[name])) for _, counts in file_info for name in fields),
        default=1,
    )
    if len(file_info) > 1:
        width = max(width, *(len(str(totals[name])) for name in fields))
    if len(file_info) > 1 or len(fields) > 1:
        width = max(width, 3)

    for path, counts in file_info:
        print_info(path, args, counts, width)

    if len(file_info) > 1:
        print(*(str(totals[name]).rjust(width) for name in fields), "total")

    return error_code


if __name__ == "__main__":
    sys.exit(main())
