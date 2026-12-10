import cowsay
import argparse


def main():
    # define program
    parser = argparse.ArgumentParser(
        prog="Cowsay",
        description="Make different animals say things",
    )

    # add arguments
    parser.add_argument("text", nargs="+", help="the text to process")
    parser.add_argument(
        "--animal", default="cow", choices=cowsay.char_names, help="specify the animal"
    )

    args = parser.parse_args()

    response = cowsay.get_output_string(text=" ".join(args.text), char=args.animal)
    print(response)


if __name__ == "__main__":
    main()
