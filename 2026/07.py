import time
import re
from collections import defaultdict, deque
import heapq
from dataclasses import dataclass
import matplotlib.pyplot as plt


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


@dataclass
class Coordinate:
    x: int
    y: int
    depends: list


@execute
def p1(input):
    propositions = input.splitlines()
    coordinates = {}
    resolves = defaultdict(set)
    for prop in propositions:
        id = prop.split(" ")[0]
        if "at" in " ".join(prop.split(" ")[1:]):
            coords = [int(x) for x in prop.split(" ")[-1].split(",")]
            coordinates[id] = Coordinate(x=coords[0], y=coords[1], depends=[])
        if "from" in " ".join(prop.split(" ")[1:]):
            coords = [int(x) for x in prop.split(" ")[2].split(",")]
            coordinates[id] = Coordinate(
                x=coords[0],
                y=coords[1],
                depends=[prop.split(" ")[-1]],
            )
        if "between" in " ".join(prop.split(" ")[1:]):
            coordinates[id] = Coordinate(
                x=0, y=0, depends=[prop.split(" ")[-3], prop.split(" ")[-1]]
            )

        for d in coordinates[id].depends:
            resolves[d].add(id)

    def resolve(coord):
        if len(coordinates[coord].depends) == 0:
            return coordinates[coord]

        if len(coordinates[coord].depends) == 1:
            dependant_coord = resolve(coordinates[coord].depends[0])
            coordinates[coord].depends = []
            coordinates[coord].x += dependant_coord.x
            coordinates[coord].y += dependant_coord.y

        if len(coordinates[coord].depends) == 2:
            d_coord_1 = resolve(coordinates[coord].depends[0])
            coordinates[coord].depends = coordinates[coord].depends[1:]
            d_coord_2 = resolve(coordinates[coord].depends[0])
            coordinates[coord].x = (d_coord_1.x + d_coord_2.x) / 2
            coordinates[coord].y = (d_coord_1.y + d_coord_2.y) / 2
            coordinates[coord].depends = []

        return coordinates[coord]

    shovel = resolve("SHOVEL")

    return ",".join([str(item) for item in [int(shovel.x), int(shovel.y)]])


@execute
def p2(input):
    propositions = input.splitlines()
    coordinates = {}
    resolves = defaultdict(set)
    for prop in propositions:
        id = prop.split(" ")[0]
        if "at" in " ".join(prop.split(" ")[1:]):
            coords = [int(x) for x in prop.split(" ")[-1].split(",")]
            coordinates[id] = Coordinate(x=coords[0], y=coords[1], depends=[])
        if "from" in " ".join(prop.split(" ")[1:]):
            coords = [int(x) for x in prop.split(" ")[2].split(",")]
            coordinates[id] = Coordinate(
                x=coords[0],
                y=coords[1],
                depends=[prop.split(" ")[-1]],
            )
        if "between" in " ".join(prop.split(" ")[1:]):
            coordinates[id] = Coordinate(
                x=0, y=0, depends=[prop.split(" ")[-3], prop.split(" ")[-1]]
            )

        for d in coordinates[id].depends:
            resolves[d].add(id)

    def resolve(coord):
        if coord not in coordinates:
            return None
        if len(coordinates[coord].depends) == 0:
            return coordinates[coord]

        if len(coordinates[coord].depends) == 1:
            dependant_coord = resolve(coordinates[coord].depends[0])
            if dependant_coord:
                coordinates[coord].depends = []
                coordinates[coord].x += dependant_coord.x
                coordinates[coord].y += dependant_coord.y

        if len(coordinates[coord].depends) == 2:
            d_coord_1 = resolve(coordinates[coord].depends[0])
            if d_coord_1:
                coordinates[coord].depends = coordinates[coord].depends[1:]
                d_coord_2 = resolve(coordinates[coord].depends[0])
                if d_coord_2:
                    coordinates[coord].x = (d_coord_1.x + d_coord_2.x) / 2
                    coordinates[coord].y = (d_coord_1.y + d_coord_2.y) / 2
                    coordinates[coord].depends = []

        return coordinates[coord]

    for id in coordinates:
        val = resolve(id)

    coords = []
    for id, coord in coordinates.items():
        coords.append((coord.x, coord.y))

    return None


def main():
    # when called from ~/advent_of_code$
    input = open("2026/puzzle_input/07_input.txt", "r").read()
    example = open("2026/puzzle_input/07_example.txt", "r").read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example)
    p2(input)


if __name__ == "__main__":
    main()
