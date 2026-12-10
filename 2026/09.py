"""--- Day 9: Peaceful Parlor ---"""

from collections import defaultdict
from aoc.puzzle import Puzzle

COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = [
    (-1, {"|", "F", "7"}),
    (1, {"|", "L", "J"}),
    (-1j, {"-", "F", "L"}),
    (1j, {"-", "7", "J"}),
]
TRACE = {
    True: {
        (-1, 1): "|",
        (-1j, 1j): "-",
        (1, 1j): "F",
        (1, -1j): "7",
        (-1, 1j): "L",
        (-1, -1j): "J",
    },
    False: {
        (-1j, 1j): "|",
        (-1, 1): "-",
        (-1, -1j): "F",
        (-1, 1j): "7",
        (1, -1j): "L",
        (1, 1j): "J",
    },
}


class Today(Puzzle):
    def parser(self):
        self.circuit = {}
        for r, row in enumerate(self.input):
            for c, trace in enumerate(row):
                if trace != "#":
                    self.circuit[r + c * 1j] = trace

    def part_one(self):
        deduced = self.circuit.copy()
        while True:
            added = set()
            for position in deduced:
                if deduced[position] != ".":
                    continue

                # Look for links with adjacent traces
                links = defaultdict(list)
                for direction, targets in DIRECTIONS:
                    adj = position + direction
                    if adj not in deduced:
                        links[False].append(direction)
                    elif deduced[adj] == ".":
                        links[None].append(direction)
                    elif deduced[adj] in targets:
                        links[True].append(direction)
                    else:
                        links[False].append(direction)

                # Place the correct trace according to the links
                if len(links[True]) == 2:
                    deduced[position] = TRACE[True][tuple(links[True])]
                    added.add(position)
                elif len(links[False]) == 2:
                    deduced[position] = TRACE[False][tuple(links[False])]
                    added.add(position)

            if len(added) == 0:
                break

        # Calculate the printing time
        micro = 0
        for position, trace in deduced.items():
            if trace != ".":
                micro += COST[trace] * int(1 + position.real + 1000 * position.imag)
        return micro

    def part_two(self):
        return super().part_two()


if __name__ == "__main__":
    test = Today(test_input="""...#..
......
F...F.
L..7..
......
...#..
""")
    r1 = test.part_one()
    assert r1 == 290521, r1
    # r2 = test.part_two()
    # assert r2 == expected_result, r2

    Today().solve()
