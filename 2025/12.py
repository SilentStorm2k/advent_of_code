import time
import re
from collections import defaultdict, deque
import heapq


def execute(func):
    def wrapper(*args):
        t1 = time.time()
        print(f'Answer for {func.__name__} : {func(*args)}')
        t2 = time.time()
        print(f'Executed in : {round(t2-t1, 5)}')
    # if need to reuse p1 w/o decorator use : p1.__original(input)
    wrapper.__original = func
    return wrapper


@execute
def p1(input):
    # we can reduce dimensions by using bitmasks
    # represent each shape line as a bit number
    # for shape intersection, we & the shapelines, if >0, interestion exists

    input = input.split('\n\n')
    shapes, regions = input[:-1], input[-1]
    shapeArea = defaultdict(int)
    allShapes = defaultdict(list)
    opposite = {0: 0, 1: 4, 2: 2, 3: 6, 4: 1, 5: 5, 6: 3, 7: 7}
    for shape in shapes:
        idx, rows = shape.split(':')
        idx = int(idx)
        rows = rows.strip().split('\n')
        bitRow = []
        curArea = 0
        for row in rows:
            val = 0
            for i, s in enumerate(reversed(row)):
                val += (2**i) * (s == '#')
                curArea += s == '#'
            bitRow.append(val)

        shapeArea[idx] = curArea
        allShapes[idx].append(bitRow)
        allShapes[idx].append(list(reversed(bitRow)))
        allShapes[idx].append([opposite[row] for row in bitRow])
        allShapes[idx].append(
            list(reversed([opposite[row] for row in bitRow])))

    regions = regions.split('\n')
    fit = 0
    fastReject = 0
    missed = 0
    for region in regions:
        region = region.split(':')
        dim, reqShapes = region[0], region[1:]
        reqShapes = [int(idx) for idx in reqShapes[0].strip().split(' ')]
        x, y = dim.split('x')
        x = int(x)
        y = int(y)
        totGridArea = x//3 * y//3
        maxGridShapeAreas = sum(reqShapes)

        maxShapeArea = sum([count*shapeArea[idx]
                            for idx, count in enumerate(reqShapes)])
        if totGridArea >= maxGridShapeAreas:
            # fits like a glove, there is enough 3x3 spaces for each grid individually
            fit += 1
            continue
        elif maxShapeArea > x*y:
            # there is more '#' than available grid space
            # definitely impossible
            fastReject += 1
            continue
        else:
            missed += 1

    # print(allShapes)
    print(fit, fastReject, missed)

    return None


@execute
def p2(input):
    return None


def main():
    # when called from ~/advent_of_code$
    input = open("2025/puzzle_input/12_input.txt", 'r').read()
    example = open("2025/puzzle_input/12_example.txt", 'r').read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example)
    p2(input)


if __name__ == "__main__":
    main()
