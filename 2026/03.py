"""--- Day 3: Foggy Forest ---"""

from itertools import combinations, permutations
from aoc.puzzle import Puzzle


class Today(Puzzle):
    def parser(self):
        self.trees = set()
        for r, row in enumerate(self.input):
            for c, position in enumerate(row):
                if position == "#":
                    self.trees.add((r, c))

    def part_one(self):
        """For each combination of 2 trees, check below to form a square."""
        squares = 0
        for (r1, c1), (r2, c2) in combinations(self.trees, r=2):
            if r1 == r2:
                r_prime = r1 + abs(c2 - c1)
                if (r_prime, c1) in self.trees and (r_prime, c2) in self.trees:
                    squares += 1
        return squares

    def part_two(self):
        """For each permutation of 2 trees, only check if the second tree is at the
        bottom right of the first one.
        """
        squares = 0
        for (r1, c1), (r2, c2) in permutations(self.trees, r=2):
            if (
                r1 <= r2
                and c1 > c2
                and (r1 + c1 - c2, c1 + r2 - r1) in self.trees
                and (r2 + c1 - c2, c2 + r2 - r1) in self.trees
            ):
                squares += 1
        return squares


if __name__ == "__main__":
    Today().solve()
