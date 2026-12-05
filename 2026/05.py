import time
import re
from collections import defaultdict, deque
import heapq
from functools import cache
import sys


def execute(func):
    sys.setrecursionlimit(10000)

    def wrapper(*args):
        t1 = time.time()
        print(f"Answer for {func.__name__} : {func(*args)}")
        t2 = time.time()
        print(f"Executed in : {round(t2 - t1, 5)}")

    wrapper.__original = (
        func  # if need to reuse p1 w/o decorator use : p1.__original(input)
    )
    return wrapper


class Button:
    def push(self, output):
        return output


class AppendButton(Button):
    def __init__(self, num):
        self.num = int(num)

    def push(self, output):
        if int(output) == 0:
            return self.num
        else:
            return int(str(output) + str(self.num))


class MultiplyButton(Button):
    def __init__(self, num):
        self.num = int(num)

    def push(self, output):
        return int(output) * self.num


class DivideButton(Button):
    def __init__(self, num):
        self.num = int(num)

    def push(self, output):
        output = int(output)
        if output == 0:
            return output
        return output // self.num


class ReplaceButton(Button):
    def __init__(self, a, b):
        self.a = int(a)
        self.b = int(b)

    def push(self, output):
        # start is int, (a,b) are string
        # replaces instances of a into b
        res = ""
        for n in str(output):
            if n == str(self.a):
                res += str(self.b)
                continue
            res += n
        return int(res)


class OctalButton(Button):
    def push(self, output):
        output = int(output)
        if output == 0:
            return output
        res = ""
        start = output
        while start > 0:
            res += str(start % 8)
            start = start // 8
        return int(res[::-1])


class BackspaceButton(Button):
    def push(self, output):
        res = str(output)
        if len(res) == 1:
            return 0
        return int(res[:-1])


class Microwave:
    def __init__(self, buttons=None):
        microwave_buttons = []
        for button in buttons:
            if button[1] == "o":
                microwave_buttons.append(OctalButton())
            elif button[1] == "b":
                microwave_buttons.append(BackspaceButton())
            elif button[1] == "*":
                microwave_buttons.append(MultiplyButton(button[2:-1]))
            elif button[1] == "/":
                microwave_buttons.append(DivideButton(button[2:-1]))
            elif ">" in button:
                microwave_buttons.append(ReplaceButton(button[1], button[4]))
            else:
                microwave_buttons.append(AppendButton(button[1:-1]))
        self.buttons = microwave_buttons


@execute
def p1(input):
    # microwave
    buttons = input.split(" ")
    microwave = Microwave(buttons)
    unique_outputs = set()

    def recurse(count, cur):
        if count <= 0:
            unique_outputs.add(cur)
            return
        for i in range(len(microwave.buttons)):
            recurse(count - 1, microwave.buttons[i].push(cur))
            recurse(count - 1, cur)

    recurse(3, 0)
    return sum(list(unique_outputs))


@execute
def p2(input):
    # microwave
    buttons = input.split(" ")
    microwave = Microwave(buttons)
    unique_outputs = set()

    stack = [0]
    while stack:
        cur = stack.pop()
        if cur >= 10000 or cur in unique_outputs:
            continue
        unique_outputs.add(cur)
        for btn in microwave.buttons:
            stack.append(btn.push(cur))

    return sum(list(unique_outputs))


def main():
    # when called from ~/advent_of_code$
    input = open("2026/puzzle_input/05_input.txt", "r").read()
    example = open("2026/puzzle_input/05_example.txt", "r").read()
    print("\nPart 1:")
    p1(example)
    p1(input)
    print("\nPart 2:")
    p2(example)
    p2(input)


if __name__ == "__main__":
    main()
