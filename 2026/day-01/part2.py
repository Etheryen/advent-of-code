from collections import Counter
from functools import reduce


def read_lines(filename):
    with open(filename) as file:
        return [line.rstrip() for line in file if line != "\n"]


def solve(lines):
    counter = Counter(int(line) for line in lines)
    return reduce(
        lambda acc, curr: acc * curr,
        [num for num, _ in counter.most_common()[::-1][:3]],
    )


lines = read_lines("input.txt")
print(solve(lines))
