import time
import re
from collections import defaultdict, deque
import heapq
from functools import cache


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
    # just bfs, you are given directed edges, start and end
    wires = input.split('\n')
    connections = {}
    for wire in wires:
        start, dests = wire.split(':')
        dests = dests.strip().split(' ')
        connections[start] = dests

    q = deque(['you'])
    paths = 0
    while len(q):
        for _ in range(len(q)):
            cur = q.popleft()
            if cur == 'out':
                paths += 1
                continue
            for nxt in connections[cur]:
                q.append(nxt)

    return paths


@execute
def p2(input):
    wires = input.split('\n')
    connections = {}
    for wire in wires:
        start, dests = wire.split(':')
        dests = dests.strip().split(' ')
        connections[start] = dests

    @cache
    def dfs(cur, fft, dac):
        if cur == 'out':
            return fft and dac
        else:
            fft |= cur == 'fft'
            dac |= cur == 'dac'
            return sum(dfs(nxt, fft, dac) for nxt in connections[cur])

    # return dfs('svr', False, False)

    paths = 0
    # visited = set()
    q = deque([('svr', False, False)])
    while q:
        for _ in range(len(q)):
            cur, fft, dac = q.popleft()
            if cur == 'out':
                paths += fft and dac
                continue
            fft |= cur == 'fft'
            dac |= cur == 'dac'
            for nxt in connections[cur]:
                q.append((nxt, fft, dac))
    return paths


def main():
    # when called from ~/advent_of_code$
    input = open("2025/puzzle_input/11_input.txt", 'r').read()
    example = open("2025/puzzle_input/11_example.txt", 'r').read()
    example_part2 = open("2025/puzzle_input/11_example_part2.txt", 'r').read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example_part2)
    p2(input)


if __name__ == "__main__":
    main()
