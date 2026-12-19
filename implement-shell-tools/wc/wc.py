import argparse
from pathlib import Path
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
    rows = []
    status = 0
    for file in files:
        try:
            data = sys.stdin.buffer.read() if file == "-" else Path(file).read_bytes()
        except OSError as error:
            print(f"wc: {file}: {error.strerror}", file=sys.stderr)
            status = 1
            continue
        words = data.decode("utf-8", errors="replace").split()
        rows.append(((data.count(b"\n"), len(words), len(data)), file if args.files else ""))

    totals = tuple(sum(counts[i] for counts, _ in rows) for i in range(3))
    # Use a shared width so the counts line up with the total.
    width = max(len(str(totals[2])), 7 if "-" in files else 1)
    if len(files) == len(columns) == 1:
        width = 1
    if len(files) > 1:
        rows.append((totals, "total"))
    for counts, file in rows:
        values = " ".join(f"{counts[i]:{width}}" for i in columns)
        print(f"{values} {file}" if file else values)
    return status


if __name__ == "__main__":
    sys.exit(main())
