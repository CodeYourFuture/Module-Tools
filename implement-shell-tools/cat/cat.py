import argparse
from contextlib import nullcontext
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description="Print the contents of files.")
    parser.add_argument("-n", action="store_true", help="Number every line.")
    parser.add_argument("-b", action="store_true", help="Number nonblank lines.")
    parser.add_argument("files", nargs="*", default=["-"])
    args = parser.parse_args()

    output = sys.stdout.buffer
    line_number = 1
    at_line_start = True
    status = 0

    # Keep counting across files, even if one file ends mid-line.
    for path in args.files:
        try:
            if path == "-":
                output.flush()
            source_context = nullcontext(sys.stdin.buffer) if path == "-" else Path(path).open("rb")
            with source_context as source:
                for line in source:
                    blank = line in (b"\n", b"\r\n")
                    number_line = (args.n or args.b) and (not args.b or not blank)
                    if at_line_start and number_line:
                        output.write(f"{line_number:6}\t".encode("ascii"))
                        line_number += 1
                    output.write(line)
                    at_line_start = line.endswith(b"\n")
                    if path == "-":
                        output.flush()
        except OSError as error:
            output.flush()
            print(f"cat: {path}: {error.strerror}", file=sys.stderr)
            status = 1

    return status


if __name__ == "__main__":
    sys.exit(main())
