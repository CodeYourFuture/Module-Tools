import argparse

parser = argparse.ArgumentParser(description="wc implementation with python")
parser.add_argument("paths", nargs="+")
args = parser.parse_args()
paths = args.paths


total_lines = 0
total_words = 0
total_bytes = 0

for path in paths:
    with open(path, "r") as f:
        content = f.read()
    lines = content.count("\n")
    words = len(content.split())
    byte_count = len(content.encode())
    
    print(lines, words, byte_count, path)

    total_lines += lines
    total_words += words
    total_bytes += byte_count
    
if len(args.paths) > 1:
    print(total_lines, total_words, total_bytes, "total")
    
