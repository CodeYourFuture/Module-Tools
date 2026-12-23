import argparse
import sys

parser = argparse.ArgumentParser(
    prog="cat",
    description="Concatenate files and print on the standard output",
)
parser.add_argument("-n", "--number", action="store_true",
                    help="Number all output lines")
parser.add_argument("-b", "--number-nonblank", action="store_true",
                    help="Number non-empty output lines, overrides -n")
parser.add_argument("files", nargs="+", help="The files to print")

args = parser.parse_args()

counter = 0
for path in args.files:
    with open(path, "rb") as f:
        for line in f:
            if args.number_nonblank:
                if line.strip(b"\n") == b"":
                    sys.stdout.buffer.write(line)
                else:
                    counter += 1
                    sys.stdout.buffer.write(f"{counter:6}\t".encode() + line)
            elif args.number:
                counter += 1
                sys.stdout.buffer.write(f"{counter:6}\t".encode() + line)
            else:
                sys.stdout.buffer.write(line)