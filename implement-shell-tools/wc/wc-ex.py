#!/usr/bin/env python3
import re
import sys

args = sys.argv[1:]
files = [arg for arg in args if not arg.startswith("-")]

show_lines = "-l" in args
show_words = "-w" in args
show_bytes = "-c" in args
no_flags = not show_lines and not show_words and not show_bytes

total = {"lines": 0, "words": 0, "bytes": 0}
exit_code = 0

def print_counts(counts, name):
    line = ""
    if show_lines or no_flags:
        line += f"{counts['lines']:>8}"
    if show_words or no_flags:
        line += f"{counts['words']:>8}"
    if show_bytes or no_flags:
        line += f"{counts['bytes']:>8}"
    print(f"{line} {name}")

for file in files:
    try:
        with open(file, "rb") as f:
            data = f.read()
    except FileNotFoundError:
        print(f"wc: {file}: open: No such file or directory", file=sys.stderr)
        exit_code = 1
        continue
    except IsADirectoryError:
        print(f"wc: {file}: read: Is a directory", file=sys.stderr)
        exit_code = 1
        continue

    content = data.decode("utf-8", errors="replace")

    counts = {
        "lines": len(content.split("\n")) - 1,
        "words": len([word for word in re.split(r"\s+", content) if word != ""]),
        "bytes": len(data),
    }

    total["lines"] += counts["lines"]
    total["words"] += counts["words"]
    total["bytes"] += counts["bytes"]

    print_counts(counts, file)

if len(files) > 1:
    print_counts(total, "total")

sys.exit(exit_code)