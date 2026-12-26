import argparse
import sys

parser = argparse.ArgumentParser(description="wc implementation with python")
parser.add_argument("paths", nargs="+")
parser.add_argument("-l", action="store_true")  # count lines
parser.add_argument("-w", action="store_true")  # count words
parser.add_argument("-c", action="store_true")  # count bytes
args = parser.parse_args()
paths = args.paths

# No flags means show all three counts
if not args.l and not args.w and not args.c:
    args.l = args.w = args.c = True

exit_code = 0
results = []
total_lines = 0
total_words = 0
total_bytes = 0

for path in paths:
    try:
        # "rb" reads the real bytes, so Windows line endings (\r\n) are not changed
        with open(path, "rb") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"wc: {path}: No such file or directory", file=sys.stderr)
        exit_code = 1
        continue
    lines = content.count(b"\n")
    words = len(content.split())
    byte_count = len(content)

    results.append((lines, words, byte_count, path))

    total_lines += lines
    total_words += words
    total_bytes += byte_count

if len(paths) > 1:
    results.append((total_lines, total_words, total_bytes, "total"))

number_of_flags = [args.l, args.w, args.c].count(True)
if len(paths) == 1 and number_of_flags == 1:
    width = 1
else:
    width = len(str(total_bytes))

for lines, words, byte_count, path in results:
    columns = []
    if args.l:
        columns.append(f"{lines:{width}}")
    if args.w:
        columns.append(f"{words:{width}}")
    if args.c:
        columns.append(f"{byte_count:{width}}")
    print(" ".join(columns), path)

sys.exit(exit_code)