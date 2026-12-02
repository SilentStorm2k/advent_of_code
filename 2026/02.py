import time
import re
from collections import defaultdict, deque
import heapq
import itertools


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
def p1(input, part_2=False):
    programs = input.split("\n")
    # waypoints is a repeating string of roygbvroygbv....
    # each character apprears only once
    pos_map = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    res = []
    for program in programs:
        cur_pos = 0
        for nxt_waypoint in program:
            nxt_waypoint = pos_map[nxt_waypoint]
            mod_pos = cur_pos % 6
            if mod_pos > nxt_waypoint:
                cur_pos += (6 - mod_pos) + nxt_waypoint
            elif mod_pos < nxt_waypoint:
                cur_pos += nxt_waypoint - mod_pos
            else:
                cur_pos += 6

        if part_2:
            res.append((program, cur_pos))
        else:
            res.append(cur_pos)

    return res


@execute
def p2(input):
    programs = input.split("\n")
    # waypoints is a repeating string of roygbvroygbv....
    # each character apprears only once

    res = []
    for program in programs:
        # pair up dupes:
        counts = defaultdict(int)
        for waypoint in program:
            counts[waypoint] += 1
        keys = counts.keys()
        arrangements = itertools.permutations(keys, len(keys))
        p1_input = ""
        for arrangement in arrangements:
            arrangement = "".join(list(arrangement))
            p1_input += arrangement + "\n"

        arrangement_res = p1.__original(p1_input, True)

        best_arrangement = ""
        best_score = 0
        for arrangement in arrangement_res:
            inp, val = arrangement
            if val > best_score:
                best_score = val
                best_arrangement = inp

        score = best_score
        for v in counts.values():
            score += 6 * (v - 1)
        res.append(score)

    return res


def main():
    # when called from ~/advent_of_code$
    input = open("2026/puzzle_input/02_input.txt", "r").read()
    example = open("2026/puzzle_input/02_example.txt", "r").read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example)
    p2(input)


if __name__ == "__main__":
    main()
