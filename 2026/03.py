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
    grids = input.split("\n\n")
    square_counts = []
    for grid in grids:
        rows = grid.split("\n")
        grid = [row for row in rows]

        M, N = len(grid), len(grid[0])
        square_count = 0
        # iterating every point
        for i in range(M):
            for j in range(N):
                if grid[i][j] == ".":
                    continue
                for k in range(j + 1, N):
                    if grid[i][k] == "#":
                        # potential square, check other corners
                        # corners = (i,j), (i,k), (i+k-j, j), (i+k-j,k)
                        if i + k - j >= M:
                            continue
                        # print(M, N)
                        # print((i, j), (i, k), (i + k - j, j), (i + k - j, k))
                        if grid[i + k - j][j] == "#" and grid[i + k - j][k] == "#":
                            # square
                            square_count += 1
        square_counts.append(square_count)

    return square_counts


@execute
def p2(input):
    # need to check every pair of square points, each par forms a line (which can be any one side of square, create a set of points weve seen)
    grids = input.split("\n\n")
    square_counts = []
    log = False

    def distance(t1, t2):
        x1, y1 = t1
        x2, y2 = t2
        manhattan = abs(x1 - x2) + abs(y1 - y2)
        euclidian = abs(x1 - x2) ** 2 + abs(y1 - y2) ** 2
        return euclidian

    def isSquare(A, B, C, D):
        if distance(A, C) != distance(B, D):
            return False
        return distance(A, B) == distance(B, C) == distance(C, D) == distance(D, A)

    def print_grid(P, Q, A, B, C, D):
        output = ""
        trees = set([A, B, C, D])
        for i in range(P):
            row = ""
            for j in range(Q):
                if (i, j) in trees:
                    row += "#"
                else:
                    row += "."
            output += row + "\n"
        print(output)

    for idx, grid in enumerate(grids):
        rows = grid.split("\n")
        grid = [row for row in rows]
        trees = []

        P, Q = len(grid), len(grid[0])
        # iterating every point
        for i in range(P):
            for j in range(Q):
                if grid[i][j] == "#":
                    trees.append((i, j))

        squares = set()
        # brute force is 1 trillion checks.... not good (n^4)
        # better bruteforce is O(n^3), which is a billion checks, also not that good lol
        # better better approach, generate all possible lines (pair of points), then compair every line pair - f this is O(n^4)
        N = len(trees)
        tree_set = set(trees)
        for i in tqdm(range(N)):
            A = trees[i]
            for j in range(i + 1, N):
                B = trees[j]
                AB = distance(A, B)
                for k in range(j + 1, N):
                    C = trees[k]
                    # for 3rd point to be valid, atleast manhattan distance between 2 of AB, BC, AC need to be same, otherwise disqualified
                    AC, BC = distance(A, C), distance(B, C)
                    if len(set([AB, BC, AC])) > 2:
                        continue

                    # in this there are 3 possibilities for point D which need to check
                    # AB, BC
                    # D connected to A
                    # manhattan of BC
                    D_1 = (A[0] - (B[0] - C[0]), A[1] - (B[1] - C[1]))

                    # AC, BC
                    # D connected to A
                    D_2 = (A[0] + (B[0] - C[0]), A[1] + (B[1] - C[1]))

                    # AB, AC
                    # D connected to B
                    D_3 = (B[0] + (C[0] - A[0]), B[1] - (C[1] - A[1]))

                    # print(A, B, C)
                    # print(P, Q)
                    # print(D_1, D_2, D_3)

                    if (
                        0 <= D_1[0] < P
                        and 0 <= D_1[1] < Q
                        and len(set([A, B, C, D_1])) == 4
                        and isSquare(A, B, C, D_1)
                        and D_1 in tree_set
                    ):
                        squares.add(tuple(sorted((A, B, C, D_1))))
                    if (
                        0 <= D_2[0] < P
                        and 0 <= D_2[1] < Q
                        and len(set([A, B, C, D_2])) == 4
                        and isSquare(A, C, B, D_2)
                        and D_2 in tree_set
                    ):
                        squares.add(tuple(sorted((A, B, C, D_2))))
                    if (
                        0 <= D_3[0] < P
                        and 0 <= D_3[1] < Q
                        and len(set([A, B, C, D_3])) == 4
                        and isSquare(C, A, B, D_3)
                        and D_3 in tree_set
                    ):
                        squares.add(tuple(sorted((A, B, C, D_3))))
        if log:
            print(sorted(squares))
            for i, square in enumerate(sorted(squares)):
                A, B, C, D = square
                print("Square ", i)
                print_grid(P, Q, A, B, C, D)
        square_counts.append(len(squares))

    return square_counts
    return [(i, c) for i, c in enumerate(square_counts)]


def main():
    # when called from ~/advent_of_code$
    input = open("2026/puzzle_input/03_input.txt", "r").read()
    example = open("2026/puzzle_input/03_example.txt", "r").read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example)
    p2(input)


if __name__ == "__main__":
    main()
