import argparse

parser = argparse.ArgumentParser(prog="cat", description="Print the contents of files")
parser.add_argument("-n", action="store_true", help="Number all output lines")
parser.add_argument("-b", action="store_true", help="Number non-blank output lines")
parser.add_argument("paths", nargs="+", help="The files to print")
args = parser.parse_args()

for path in args.paths:
    with open(path) as f:
        text = f.read()

    if args.n or args.b:
        lines = text.split("\n")
        if lines[-1] == "":
            lines.pop()
        number = 1
        for line in lines:
            if args.b and line == "":
                print()
            else:
                print(str(number).rjust(6) + "\t" + line)
                number += 1
    else:
        print(text, end="")
