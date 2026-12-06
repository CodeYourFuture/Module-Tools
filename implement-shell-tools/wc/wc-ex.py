#!/usr/bin/env python3
import re
import sys

args = sys.argv[1:]
files = [arg for arg in args if not arg.startswith("-")]

l = "-l" in args
w = "-w" in args
c = "-c" in args
no_flags = not l and not w and not c

total = {"lines": 0, "words": 0, "bytes": 0}

def print_counts(counts, name):
    line = ""
    if l or no_flags:
        line += f"{counts['lines']:>8}"
    if w or no_flags:
        line += f"{counts['words']:>8}"
    if c or no_flags:
        line += f"{counts['bytes']:>8}"
    print(f"{line} {name}")

for file in files:
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()

    counts = {
        "lines": len(content.split("\n")) - 1,
        "words": len([word for word in re.split(r"\s+", content) if word != ""]),
        "bytes": len(content.encode("utf-8")),
    }

    total["lines"] += counts["lines"]
    total["words"] += counts["words"]
    total["bytes"] += counts["bytes"]

    print_counts(counts, file)

if len(files) > 1:
    print_counts(total, "total")
