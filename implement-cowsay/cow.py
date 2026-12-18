import cowsay
import argparse

parser = argparse.ArgumentParser() 

# nargs="+" so users can type a message with spaces without quotes
parser.add_argument("message", nargs="+") 
parser.add_argument("--animal", default="cow", choices=cowsay.char_names)

args = parser.parse_args() # Read what the user typed

text = " ".join(args.message)
cowsay.char_funcs[args.animal](text)