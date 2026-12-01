"""--- Day 1: Dusty Shed ---"""

from collections import Counter
from math import prod
from aoc.puzzle import Puzzle


class Today(Puzzle):
    def parser(self):
        self.ids = list(map(int, self.input))

    def part_one(self):
        self.counts = Counter(self.ids)
        return prod(c[0] for c in self.counts.most_common(3))

    def part_two(self):
        return prod(c[0] for c in self.counts.most_common()[-3:])


if __name__ == "__main__":
    Today().solve()
