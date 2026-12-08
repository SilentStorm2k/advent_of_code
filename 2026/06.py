import time
import re
from collections import defaultdict, deque
import heapq
from tqdm import tqdm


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
    # umm looks like the answer is node with most connections?
    lights = input.splitlines()

    light_map = defaultdict(list)

    for light in lights:
        light, connections = light.split("-")
        connections = connections.split(",")
        light_map[light] += connections

        for c_light in connections:
            light_map[c_light].append(light)

    # point in middle is the point that is closest to all other points?
    # given 2 points, need function to find shortest path between any 2 points
    # hypothesis:
    # the most middle point is the point who's sum of distances to all other points is the smallest?
    # n = 2000

    lights = list(light_map.keys())

    def all_shortest_paths(lights):
        num_lights = len(lights)
        dist = {}
        for i in range(num_lights):
            dist[(lights[i], lights[i])] = 0
            q = deque([lights[i]])
            while q:
                curr = q.popleft()
                for neighbor in light_map[curr]:
                    key = (lights[i], neighbor)
                    if key not in dist:
                        dist[key] = dist[(lights[i], curr)] + 1
                        q.append(neighbor)
        return dist

    all_dists = all_shortest_paths(lights)
    center = (None, float("inf"))
    for i in range(len(lights)):
        score = 0
        for j in range(len(lights)):
            key = (lights[i], lights[j])
            score += all_dists[key]
        if score < center[1]:
            center = (lights[i], score)

    return center


@execute
def p2(input):
    c1, c2, c3 = (47, 30), (29, 59), (56, 35)
    c1, c2, c3 = (11, 20), (10, 22), (12, 20)
    return None


def main():
    # when called from ~/advent_of_code$
    input = open("2026/puzzle_input/06_input.txt", "r").read()
    example = open("2026/puzzle_input/06_example.txt", "r").read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example)
    p2(input)


if __name__ == "__main__":
    main()
