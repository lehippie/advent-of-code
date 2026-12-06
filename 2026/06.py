"""--- Day 6: Obscured Airfield ---"""

from collections import defaultdict
from aoc.puzzle import Puzzle


class Today(Puzzle):
    def parser(self):
        self.wires = defaultdict(set)
        for line in self.input:
            light, connections = line.split("-")
            light = int(light)
            connections = list(map(int, connections.split(",")))
            for connection in connections:
                self.wires[light].add(connection)
                self.wires[connection].add(light)

    def part_one(self):
        side = int(len(self.wires) ** 0.5)
        placed = set()
        self.grid = {}

        # Fill the first column
        corner = next(
            light for light, connections in self.wires.items() if len(connections) == 2
        )
        self.grid[0] = corner
        placed.add(corner)
        for row in range(1, side - 1):
            next_light = next(
                light
                for light in self.wires[self.grid[row - 1]]
                if light not in placed and len(self.wires[light]) == 3
            )
            self.grid[row] = next_light
            placed.add(next_light)
        corner = next(
            light for light in self.wires[self.grid[row]] if len(self.wires[light]) == 2
        )
        self.grid[row + 1] = corner
        placed.add(corner)

        # Fill the rest of the columns
        for col in range(1, side):
            (edge,) = self.wires[self.grid[(col - 1) * 1j]].difference(placed)
            self.grid[col * 1j] = edge
            placed.add(edge)
            for row in range(1, side):
                p = row + col * 1j
                (next_light,) = (
                    self.wires[self.grid[p - 1j]]
                    .intersection(self.wires[self.grid[p - 1]])
                    .difference(placed)
                )
                self.grid[p] = next_light
                placed.add(next_light)

        return self.grid[side // 2 + side // 2 * 1j]

    def part_two(self):
        return super().part_two()


if __name__ == "__main__":
    test = Today(test_input="""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""")
    r1 = test.part_one()
    assert r1 == 6, r1
    # r2 = test.part_two()
    # assert r2 == expected_result, r2

    Today().solve()
