import argparse
import sys
from contextlib import nullcontext


def count(source):
    lines = words = bytes_read = 0
    for line in source:
        lines += line.endswith(b"\n")
        words += len(line.decode(errors="replace").split())
        bytes_read += len(line)
    return lines, words, bytes_read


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

    rows = []
    status = 0
    for filename in args.files or ["-"]:
        try:
            source = nullcontext(sys.stdin.buffer) if filename == "-" else open(filename, "rb")
            with source as stream:
                counts = count(stream)
        except OSError as error:
            print(f"wc: {filename}: {error.strerror}", file=sys.stderr)
            status = 1
            continue

        rows.append(([value for value, show in zip(counts, selected) if show], filename if args.files else ""))

    if len(args.files) > 1 and rows:
        totals = [sum(column) for column in zip(*(counts for counts, _ in rows))]
        rows.append((totals, "total"))

    width = 7 if sys.platform == "darwin" else max(
        (len(str(value)) for counts, _ in rows for value in counts),
        default=1,
    )
    for counts, name in rows:
        fields = " ".join(f"{value:{width}}" for value in counts)
        if sys.platform == "darwin":
            fields = " " + fields
        print(f"{fields} {name}" if name else fields)

    return status


if __name__ == "__main__":
    sys.exit(main())
