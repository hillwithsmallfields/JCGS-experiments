#!/usr/bin/env python3

"""Program to output lines of random words.

Output a fair number of lines and pick one that stands out as
memorable.

For producing passwords as recommended by https://xkcd.com/936/"""

import argparse
import random
import re
import sys

WORDFILE = "/usr/share/dict/words"

def get_args():

"""Read the arguments for producing random words."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--number", "-n", type=int, default=4,
                        help="""The number of words to put on each line.""")
    parser.add_argument("--separator", "-s", default="",
                        help="""The string to put between the words on each line.""")
    parser.add_argument("--lines", "-l", type=int, default=1,
                        help="""How many lines of words to produce.""")
    return vars(parser.parse_args())

words = None

def random_words(n):
    """Produce a list of random words."""
    global words
    if words is None:
        with open(WORDFILE) as wordstream:
            words = [word
                     for w in wordstream.readlines()
                     if re.match("^[a-z]+$", (word := w.strip()))]
    return random.choices(words, k=n)

def random_words_main(number, separator='', lines=1):
    """Output lines of random words."""
    sys.stdout.write("\n".join(separator.join(random_words(number))
                               for _ in range(lines)) + "\n")

if __name__ == "__main__":
    random_words_main(**get_args())
