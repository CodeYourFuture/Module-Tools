import argparse
import sys

parser = argparse.ArgumentParser(prog="cat", description="Print the contents of files")
parser.add_argument("-n", action="store_true", help="Number all output lines")
parser.add_argument("-b", action="store_true", help="Number non-blank output lines")
parser.add_argument("paths", nargs="+", help="The files to print")
args = parser.parse_args()

exit_code = 0

for path in args.paths:
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as error:
        print(f"cat: {path}: {error.strerror}", file=sys.stderr)
        exit_code = 1
        continue

    if args.n or args.b:
        lines = data.split(b"\n")
        if lines[-1] == b"":
            lines.pop()
        number = 1
        numbered = []
        for line in lines:
            if args.b and line == b"":
                numbered.append(b"")
            else:
                numbered.append(str(number).rjust(6).encode() + b"\t" + line)
                number += 1
        result = b"\n".join(numbered)
        if data.endswith(b"\n"):
            result += b"\n"
        sys.stdout.buffer.write(result)
    else:
        sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()

sys.exit(exit_code)
