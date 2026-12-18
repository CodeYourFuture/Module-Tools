import cowsay
import argparse

parser = argparse.ArgumentParser() # Create a parser

parser.add_argument("message", nargs="+") # Say what arguments we expect
parser.add_argument("--animal", default="cow", choices=cowsay.char_names)

args = parser.parse_args() # Read what the user typed

text = " ".join(args.message)
cowsay.char_funcs[args.animal](text)