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

        return self.grid[side // 2 * (1 + 1j)]

    def part_two(self):
        # Set targets
        t1 = 47 + 30 * 1j
        t2 = 29 + 59 * 1j
        t3 = 56 + 35 * 1j

        # Get needed coordinates
        lights = [0] * 4
        for position, light in self.grid.items():
            if light in {1, 2, 3, 2026}:
                lights[light % 2026] = position

        # Put light 3 at the origin
        origin = lights.pop()
        lights = [l - origin for l in lights]
        t1 -= t3
        t2 -= t3

        # Rotate/flip the plane
        for rotation in (1, 1j, 1j, 1j, None, 1j, 1j, 1j):
            if rotation:
                lights = [l * rotation for l in lights]
            else:
                lights = [l.conjugate() for l in lights]
            if lights[1] == t1 and lights[2] == t2:
                coord = lights[0] + t3
                return f"{int(coord.real)},{int(coord.imag)}"


if __name__ == "__main__":
    Today().solve()
