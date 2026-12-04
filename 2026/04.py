import time
import re
from collections import defaultdict, deque
import heapq
from functools import reduce


def execute(func):
    def wrapper(*args):
        t1 = time.time()
        print(f"Answer for {func.__name__} : {func(*args)}")
        t2 = time.time()
        print(f"Executed in : {round(t2 - t1, 5)}")

    wrapper.__original = (
        func  # if need to reuse p1 w/o decorator use : p1.__original(input)
    )
    return wrapper


def calculate_score(barcode):
    # bruteforce
    N = len(barcode)
    for length in range(1, N):
        pos = ["?"] * length
        finalLen = 0
        for idx, char in enumerate(barcode):
            if char != "?" and pos[idx % (length)] == "?":
                pos[idx % (length)] = char
            if pos[idx % (length)] != char and char != "?":
                break
            finalLen = idx
        if finalLen == len(barcode) - 1:
            return length
    return N


@execute
def p1(input):
    barcodes = input.split("\n")
    scores = []

    for barcode in barcodes:
        scores.append(calculate_score(barcode))

    return reduce(lambda x, y: x + y, scores, 0)


@execute
def p2(input):
    barcode = "".join(input.split("\n"))
    return calculate_score(barcode)


def main():
    # when called from ~/advent_of_code$
    input = open("2026/puzzle_input/04_input.txt", "r").read()
    example = open("2026/puzzle_input/04_example_1.txt", "r").read()
    example_2 = open("2026/puzzle_input/04_example_2.txt", "r").read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example_2)
    p2(input)


if __name__ == "__main__":
    main()
