import argparse
from pathlib import Path
import shutil
import stat
import sys


def format_entries(entries, one_per_line):
    if one_per_line or len(entries) < 2:
        return "\n".join(entries)

    width = max(map(len, entries)) + 2
    columns = max(1, shutil.get_terminal_size().columns // width)
    rows = (len(entries) + columns - 1) // columns
    # Fill columns from top to bottom so the names stay in order.
    return "\n".join(
        "".join(name.ljust(width) for name in entries[row::rows]).rstrip()
        for row in range(rows)
    )


def main():
    parser = argparse.ArgumentParser(description="List files and directories.")
    parser.add_argument("-1", dest="one_per_line", action="store_true")
    parser.add_argument("-a", dest="show_hidden", action="store_true")
    parser.add_argument("paths", nargs="*", default=["."])
    args = parser.parse_args()

    one_per_line = args.one_per_line or not sys.stdout.isatty()
    files = []
    directories = []
    status = 0

    for operand in sorted(args.paths):
        try:
            if stat.S_ISDIR(Path(operand).stat().st_mode):
                directories.append(operand)
            else:
                files.append(operand)
        except OSError as error:
            print(f"ls: cannot access '{operand}': {error.strerror}", file=sys.stderr)
            status = 2

    sections = [format_entries(files, one_per_line)] if files else []
    for operand in directories:
        try:
            names = [entry.name for entry in Path(operand).iterdir()]
        except OSError as error:
            print(f"ls: cannot open directory '{operand}': {error.strerror}", file=sys.stderr)
            status = 2
            continue

        if args.show_hidden:
            names.extend([".", ".."])
        else:
            names = [name for name in names if not name.startswith(".")]

        listing = format_entries(sorted(names), one_per_line)
        if len(args.paths) > 1:
            sections.append(f"{operand}:\n{listing}" if listing else f"{operand}:")
        elif listing:
            sections.append(listing)

    if sections:
        print("\n\n".join(sections))
    return status


if __name__ == "__main__":
    sys.exit(main())
