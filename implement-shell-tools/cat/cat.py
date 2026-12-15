import argparse
import sys

parser = argparse.ArgumentParser(prog="cat", description="Print the contents of files")
parser.add_argument("-n", action="store_true", help="Number all output lines")
parser.add_argument("-b", action="store_true", help="Number non-blank output lines")
parser.add_argument("paths", nargs="*", default=["-"], help="The files to print (- means standard input)")
args = parser.parse_args()

exit_code = 0


def print_lines(lines):
    number = 1
    for line in lines:
        content = line.rstrip(b"\n")
        ending = line[len(content):]
        if args.b and content == b"":
            output = line
        elif args.n or args.b:
            output = str(number).rjust(6).encode() + b"\t" + content + ending
            number += 1
        else:
            output = line
        sys.stdout.buffer.write(output)
        sys.stdout.buffer.flush()


for path in args.paths:
    if path == "-":
        print_lines(iter(sys.stdin.buffer.readline, b""))
        continue
    try:
        with open(path, "rb") as f:
            print_lines(f)
    except OSError as error:
        print(f"cat: {path}: {error.strerror}", file=sys.stderr)
        exit_code = 1

sys.exit(exit_code)
