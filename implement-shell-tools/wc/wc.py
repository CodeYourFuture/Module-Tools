import argparse
import sys
import os

parser = argparse.ArgumentParser(
    prog="cat",
    description="Prints the content of files"
)

parser.add_argument("-l", "--lines", action="store_true", help="Print the newline counts")
parser.add_argument("-w", "--words", action="store_true", help="Print the word counts")
parser.add_argument("-c", "--bytes", action="store_true", help="Print the byte counts")
parser.add_argument("paths", nargs="*", help="The file to print")

args = parser.parse_args()

total_line_count = 0
total_word_count = 0
total_byte_count = 0



def get_counts(path):
    with open(path, "r") as file:
        content = file.readlines()
        lines_count = len(content)

        joined_content = "".join(content)
        words = joined_content.split()
        word_count = len(words)

        byte_count = len(joined_content.encode())
        
        return lines_count, word_count, byte_count

def select_count(lines_count, word_count, byte_count):
    selected_counts = []

    if args.lines:
        selected_counts.append(lines_count)
    elif args.words:
        selected_counts.append(word_count)
    elif args.bytes:
        selected_counts.append(byte_count)
    elif len(selected_counts) == 0:
        selected_counts.append(lines_count)
        selected_counts.append(word_count)
        selected_counts.append(byte_count)

    return selected_counts

for path in args.paths:
    lines_count, word_count, byte_count = get_counts(path)
    total_line_count += lines_count
    total_word_count += word_count
    total_byte_count += byte_count
    selected_counts = select_count(str(lines_count), str(word_count), str(byte_count))
    print (" ".join(selected_counts), path)

print (total_line_count, total_word_count, total_byte_count, "total")