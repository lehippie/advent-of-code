"""--- Day 2: Fulminating Farmland ---"""

from collections import Counter
from aoc.puzzle import Puzzle

WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


class Today(Puzzle):
    def parser(self):
        self.program = self.input[0]

    def part_one(self):
        distance = 0
        position = 0
        for instruction in self.program:
            destination = WAYPOINTS[instruction]
            if destination > position:
                distance += destination - position
            else:
                distance += 6 - position + destination
            position = destination
        return distance

    def part_two(self):
        counts = Counter(self.program)
        distance = 6 * counts["r"]
        for waypoint in "vbgyo":
            distance += 5
            distance += 6 * (counts[waypoint] - 1)
        return distance


if __name__ == "__main__":
    Today().solve()
