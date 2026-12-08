import argparse
import os
import stat
import sys
from contextlib import nullcontext


def count(source):
    lines = words = bytes_read = 0
    for line in source:
        lines += line.endswith(b"\n")
        words += len(line.decode(errors="replace").split())
        bytes_read += len(line)
    return lines, words, bytes_read


def count_width(files, selected):
    if sys.platform == "darwin":
        return 7
    if len(files) == 1 and sum(selected) == 1:
        return 1

    total_size = 0
    minimum_width = 1
    for filename in files:
        try:
            info = os.fstat(sys.stdin.fileno()) if filename == "-" else os.stat(filename)
        except OSError:
            # The counting loop reports errors in argument order.
            pass
        else:
            if stat.S_ISREG(info.st_mode):
                total_size += info.st_size
            else:
                minimum_width = 7

    return max(minimum_width, len(str(total_size)))


def print_counts(counts, name, width):
    fields = " ".join(f"{value:{width}}" for value in counts)
    if sys.platform == "darwin":
        fields = " " + fields
    print(f"{fields} {name}" if name else fields, flush=True)


def main():
    parser = argparse.ArgumentParser(description="Count lines, words and bytes.")
    parser.add_argument("-l", action="store_true", help="Count lines.")
    parser.add_argument("-w", action="store_true", help="Count words.")
    parser.add_argument("-c", action="store_true", help="Count bytes.")
    parser.add_argument("files", nargs="*")
    args = parser.parse_args()

    selected = (args.l, args.w, args.c)
    if not any(selected):
        selected = (True, True, True)

    files = args.files or ["-"]
    width = count_width(files, selected)
    totals = [0] * sum(selected)
    status = 0
    for filename in files:
        try:
            source = nullcontext(sys.stdin.buffer) if filename == "-" else open(filename, "rb")
            with source as stream:
                counts = count(stream)
        except OSError as error:
            print(f"wc: {filename}: {error.strerror}", file=sys.stderr)
            status = 1
        else:
            values = [value for value, show in zip(counts, selected) if show]
            print_counts(values, filename if args.files else "", width)
            totals = [total + value for total, value in zip(totals, values)]

    if len(files) > 1:
        print_counts(totals, "total", width)

    return status


if __name__ == "__main__":
    sys.exit(main())
