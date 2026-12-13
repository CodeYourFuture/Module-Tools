import argparse
import sys

parser = argparse.ArgumentParser(prog="wc", description="Count lines, words and bytes")
parser.add_argument("-l", action="store_true", help="Count lines")
parser.add_argument("-w", action="store_true", help="Count words")
parser.add_argument("-c", action="store_true", help="Count bytes")
parser.add_argument("paths", nargs="+", help="The files to count")
args = parser.parse_args()

if not args.l and not args.w and not args.c:
    args.l = True
    args.w = True
    args.c = True

exit_code = 0


def format_line(counts, name):
    line = ""
    if args.l:
        line += str(counts["lines"]).rjust(8)
    if args.w:
        line += str(counts["words"]).rjust(8)
    if args.c:
        line += str(counts["bytes"]).rjust(8)
    return line + " " + name


total = {"lines": 0, "words": 0, "bytes": 0}

for path in args.paths:
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as error:
        print(f"wc: {path}: open: {error.strerror}", file=sys.stderr)
        exit_code = 1
        continue
    text = data.decode("utf-8", errors="replace")
    counts = {
        "lines": text.count("\n"),
        "words": len(text.split()),
        "bytes": len(data),
    }
    print(format_line(counts, path), flush=True)
    for key in total:
        total[key] += counts[key]

if len(args.paths) > 1:
    print(format_line(total, "total"))

sys.exit(exit_code)
