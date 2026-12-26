import argparse
import sys

# Set up the parser and describe our program (shown in --help)
parser = argparse.ArgumentParser(description="Implementing cat in python")

# Define the arguments our program accepts (this only sets rules, it reads nothing yet)
parser.add_argument("paths", nargs="+")  # one or more file paths, stored as a list
parser.add_argument("-n", action="store_true") 
parser.add_argument("-b", action="store_true")  

# Read the command line typed by the user and split it into flags and paths
args = parser.parse_args()

line_number = 1
exit_code = 0

for path in args.paths:
    try:
        with open(path, "r") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"cat: {path}: No such file or directory", file=sys.stderr)
        exit_code = 1
        continue

    # keepends=True keeps each line's own newline, so a last line without one stays without one
    for line in content.splitlines(keepends=True):
        if args.b:
            if line == "\n":
                print(line, end="")
            else:
                print(f"{line_number:6}\t{line}", end="")
                line_number += 1
        elif args.n:
            print(f"{line_number:6}\t{line}", end="")
            line_number += 1
        else:
            print(line, end="")

sys.exit(exit_code)