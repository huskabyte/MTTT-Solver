from gen import Board
import pickle
import argparse
import numpy as np

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
                    prog='Read Index',
                    description='Read board from index',
                    epilog='meow')

    parser.add_argument('i', type=int, help='Index')
    args = parser.parse_args()

    seen = []
    with open("mappings.pickle", 'rb') as file:
        seen = pickle.load(file)
    seen[args.i].print_board()
