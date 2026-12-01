import time
import re
from collections import defaultdict, deque
import heapq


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


@execute
def p1(input):
    ids = input.split("\n")
    counts = defaultdict(int)
    for id_val in ids:
        counts[id_val] += 1

    sortedCounts = sorted(counts.items(), key=lambda k: k[1], reverse=True)
    res = 1
    for i in range(3):
        res *= int(sortedCounts[i][0])

    return res


@execute
def p2(input):
    ids = input.split("\n")
    counts = defaultdict(int)
    for id_val in ids:
        counts[id_val] += 1

    sortedCounts = sorted(counts.items(), key=lambda k: k[1])
    res = 1
    for i in range(3):
        res *= int(sortedCounts[i][0])

    return res
    return None


def main():
    # when called from ~/advent_of_code$
    input = open("2026/puzzle_input/01_input.txt", "r").read()
    example = open("2026/puzzle_input/01_example.txt", "r").read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example)
    p2(input)


if __name__ == "__main__":
    main()
