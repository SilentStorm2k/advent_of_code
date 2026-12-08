import time
import re
from collections import defaultdict, deque
import heapq
import math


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
    # brute force it (i.e do steps as question intended XD)
    input = input.splitlines()
    seed = input[0].split(":")[1].strip()
    start = int(input[1].split(":")[1].strip())
    length = int(input[2].split(":")[1].strip())

    string = list(seed)
    cur = 0
    while len(string) < start + length + 1:
        for i in range(cur, -1, -1):
            string.append(string[cur + i])
        cur += 1

    password = string[start - 1 : start - 1 + length]

    return "".join(password)


@execute
def p2(input):
    # hehe need to be smarter here
    # for each idx, we can trace back where it came from right
    input = input.splitlines()
    seed = input[0].split(":")[1].strip()
    start = int(input[1].split(":")[1].strip()) + 100000000000000
    length = int(input[2].split(":")[1].strip())

    def calculate_start_bucket(start, seed_length):
        return math.ceil((-1 + math.sqrt(1 + 8 * (start + 1 - seed_length))) / 2)

    def calculate_end_bucket_idx(bucket, seed_length):
        return seed_length + (bucket * (bucket + 1)) / 2 - 1

    def calculate_prev_idx(cur, bucket, seed_length):
        offset = calculate_end_bucket_idx(bucket, seed_length) - cur
        return bucket - 1 + offset

    res = []
    for idx in range(start - 1, start + length - 1):
        cur = idx
        while cur > (len(seed) - 1):
            bucket = calculate_start_bucket(cur, len(seed))
            cur = calculate_prev_idx(cur, bucket, len(seed))

        res.append(seed[int(cur)])

    return "".join(res)


def main():
    # when called from ~/advent_of_code$
    input = open("2026/puzzle_input/08_input.txt", "r").read()
    example = open("2026/puzzle_input/08_example.txt", "r").read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example)
    p2(input)


if __name__ == "__main__":
    main()
