import argparse
import pathlib
import sys


TAB = "\t"
NEWLINE = "\n"
PADDING_AMOUNT = 6
SPACE = " "


def numbered_print(lines, args, line_index):
    for line in lines:
        output = ""

        if args.number or args.number_nonblank and line != NEWLINE:
            # original cat uses 6 spaces as padding + TAB
            output += str(line_index).rjust(PADDING_AMOUNT, " ") + TAB
            line_index += 1

        output += line

        print(output, end="")

    return line_index


def main():
    exit_code = 0

    parser = argparse.ArgumentParser(
        prog="cat",
        description="Prints the contents of a file",
    )

    # add arguments
    parser.add_argument("file_paths", nargs="+", type=pathlib.Path)
    parser.add_argument(
        "-n", "--number", action="store_true", help="number all output lines"
    )
    parser.add_argument(
        "-b",
        "--number-nonblank",
        action="store_true",
        help="number nonempty output lines, overrides -n",
    )

    args = parser.parse_args()

    # override -n when -b is set
    if args.number_nonblank:
        args.number = False

    line_index = 1
    for path in args.file_paths:
        try:
            with open(path, encoding="utf-8") as file:
                if args.number or args.number_nonblank:
                    line_index = numbered_print(file.readlines(), args, line_index)
                else:
                    print(file.read(), end="")

        except OSError as e:
            exit_code = 1
            print(f"{parser.prog}: {path}: {e.strerror}", file=sys.stderr)

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
