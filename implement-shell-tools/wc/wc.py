import argparse
import os
from pathlib import Path
import stat
import sys


def main():
    parser = argparse.ArgumentParser(description="Count lines, words, and bytes.")
    for flag, label in (("l", "lines"), ("w", "words"), ("c", "bytes")):
        parser.add_argument(f"-{flag}", action="store_true", help=f"Count {label}.")
    parser.add_argument("files", nargs="*")
    args = parser.parse_args()

    columns = [i for i, flag in enumerate("lwc") if getattr(args, flag)]
    columns = columns or [0, 1, 2]
    files = args.files or ["-"]
    totals = [0, 0, 0]
    status = 0

    # Determine the width before printing any rows or waiting for stdin.
    file_bytes = 0
    minimum_width = 1
    for file in files:
        try:
            info = os.fstat(sys.stdin.fileno()) if file == "-" else Path(file).stat()
        except OSError:
            continue
        if stat.S_ISREG(info.st_mode):
            file_bytes += info.st_size
        else:
            minimum_width = 7
    width = max(len(str(file_bytes)), minimum_width)
    if len(files) == len(columns) == 1:
        width = 1

    for file in files:
        try:
            data = sys.stdin.buffer.read() if file == "-" else Path(file).read_bytes()
        except OSError as error:
            print(f"wc: {file}: {error.strerror}", file=sys.stderr)
            status = 1
            continue
        words = data.decode("utf-8", errors="replace").split()
        counts = (data.count(b"\n"), len(words), len(data))
        for index, count in enumerate(counts):
            totals[index] += count
        values = " ".join(f"{counts[i]:{width}}" for i in columns)
        print(f"{values} {file}" if args.files else values, flush=True)

    if len(files) > 1:
        values = " ".join(f"{totals[i]:{width}}" for i in columns)
        print(f"{values} total")
    return status


if __name__ == "__main__":
    sys.exit(main())
