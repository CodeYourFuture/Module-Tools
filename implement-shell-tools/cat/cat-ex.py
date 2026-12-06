#!/usr/bin/env python3
import sys

args = sys.argv[1:]
files = [arg for arg in args if not arg.startswith("-")]
n = "-n" in args
b = "-b" in args

line_number = 1

for file in files:
    with open(file, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    if lines and lines[-1] == "":
        lines.pop()

    for line in lines:
        if n or (b and line != ""):
            print(f"{str(line_number):<4}{line}")
            line_number += 1
        else:
            print(line)
