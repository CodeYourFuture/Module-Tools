import argparse
import locale
import os
import shutil
import sys


def print_names(names, one_per_line):
    if not names:
        return

    if one_per_line or not sys.stdout.isatty():
        print("\n".join(names))
        return

    column_width = max(map(len, names)) + 2
    columns = max(1, shutil.get_terminal_size().columns // column_width)
    rows = (len(names) + columns - 1) // columns
    for row in range(rows):
        entries = names[row::rows]
        print("".join(name.ljust(column_width) for name in entries[:-1]) + entries[-1])


def main():
    parser = argparse.ArgumentParser(description="List directory contents.")
    parser.add_argument("-1", dest="one_per_line", action="store_true")
    parser.add_argument("-a", dest="show_all", action="store_true")
    parser.add_argument("paths", nargs="*", default=["."])
    args = parser.parse_args()

    locale.setlocale(locale.LC_COLLATE, "")
    files = []
    directories = []
    status = 0

    for path in sorted(args.paths, key=locale.strxfrm):
        try:
            os.stat(path)
        except OSError as error:
            print(f"ls: {path}: {error.strerror}", file=sys.stderr)
            status = 1
            continue
        if os.path.isdir(path):
            directories.append(path)
        else:
            files.append(path)

    print_names(files, args.one_per_line)
    needs_separator = bool(files)
    for directory in directories:
        try:
            names = os.listdir(directory)
        except OSError as error:
            print(f"ls: {directory}: {error.strerror}", file=sys.stderr)
            status = 1
            continue

        if args.show_all:
            names.extend([".", ".."])
        else:
            names = [name for name in names if not name.startswith(".")]

        if needs_separator:
            print()
        if len(args.paths) > 1:
            print(f"{directory}:")
        print_names(sorted(names, key=locale.strxfrm), args.one_per_line)
        needs_separator = True

    return status


if __name__ == "__main__":
    sys.exit(main())
