import argparse
import sys
from contextlib import nullcontext


def main():
    parser = argparse.ArgumentParser(description="Print file contents.")
    parser.add_argument("-n", action="store_true", help="Number all lines.")
    parser.add_argument("-b", action="store_true", help="Number non-blank lines.")
    parser.add_argument("files", nargs="*", default=["-"])
    args = parser.parse_args()

    output = sys.stdout.buffer
    line_number = 1
    at_line_start = True
    status = 0

    for filename in args.files:
        try:
            source = nullcontext(sys.stdin.buffer) if filename == "-" else open(filename, "rb")
            with source as lines:
                # macOS cat restarts numbering at each file.
                if sys.platform == "darwin":
                    line_number = 1
                    at_line_start = True

                for line in lines:
                    if at_line_start and (line != b"\n" if args.b else args.n):
                        output.write(f"{line_number:6}\t".encode())
                        line_number += 1
                    output.write(line)
                    at_line_start = line.endswith(b"\n")
        except OSError as error:
            print(f"cat: {filename}: {error.strerror}", file=sys.stderr)
            status = 1

    return status


if __name__ == "__main__":
    sys.exit(main())
