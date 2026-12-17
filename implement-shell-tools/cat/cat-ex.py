#!/usr/bin/env python3
import sys
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("-n", dest="number_all", action="store_true")
parser.add_argument("-b", dest="number_non_blank", action="store_true")
parser.add_argument("files", nargs="*")
args = parser.parse_args()

number_all = args.number_all
number_non_blank = args.number_non_blank
files = args.files

line_number = 1
exit_code = 0

for file in files:
    try:
        with open(file, "r", encoding="utf-8") as f:
            lines = f.read().split("\n")
    except FileNotFoundError:
        print(f"cat: {file}: No such file or directory", file=sys.stderr)
        exit_code = 1
        continue

    if lines and lines[-1] == "":
        lines.pop()

    for line in lines:
        should_number = number_all

        if number_non_blank:
            should_number = line != ""

        if should_number:
            print(f"{line_number:>6}\t{line}")
            line_number += 1
        else:
            print(line)

sys.exit(exit_code)