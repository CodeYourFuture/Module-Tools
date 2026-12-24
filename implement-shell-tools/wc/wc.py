import argparse
import sys

parser = argparse.ArgumentParser(prog="wc", description="Print newline, word and byte counts")
parser.add_argument("-l", "--lines", action="store_true", help="Print the newline counts")
parser.add_argument("-w", "--words", action="store_true", help="Print the word counts")
parser.add_argument("-c", "--bytes", action="store_true", help="Print the byte counts")
parser.add_argument("files", nargs="+", help="The files to count")

args = parser.parse_args()

show_all = not (args.lines or args.words or args.bytes)
show_lines = args.lines or show_all
show_words = args.words or show_all
show_bytes = args.bytes or show_all

rows = []
total = [0, 0, 0]
exit_status = 0

for path in args.files:
    try:
        counts = [0, 0, 0]
        with open(path, "rb") as f:
            for line in f:
                counts[0] += line.count(b"\n")
                counts[1] += len(line.split())
                counts[2] += len(line)
        for i in range(3):
            total[i] += counts[i]
        rows.append((counts, path))
    except FileNotFoundError:
        print(f"wc: {path}: No such file or directory", file=sys.stderr)
        exit_status = 1

if len(args.files) > 1:
    rows.append((total, "total"))
    width = len(str(total[2]))
else:
    width = 1

def selected(counts):
    chosen = []
    if show_lines:
        chosen.append(counts[0])
    if show_words:
        chosen.append(counts[1])
    if show_bytes:
        chosen.append(counts[2])
    return chosen


for counts, label in rows:
    columns = " ".join(f"{value:{width}}" for value in selected(counts))
    print(f"{columns} {label}")

sys.exit(exit_status)