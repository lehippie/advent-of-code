"""--- Day 10: Icy Expanse ---"""

from collections import deque
from math import prod
from aoc.puzzle import Puzzle

DIRECTIONS = {1, -1, 1j, -1j}


def bfs(region, robot, shelter):
    frontier = deque([(robot, 0)])
    visited = set([robot])
    while frontier:
        position, cost = frontier.popleft()
        for direction in DIRECTIONS:
            move = position + direction
            if move in shelter:
                return cost + 1
            if move in region and move not in visited:
                visited.add(move)
                frontier.append((move, cost + 1))


class Today(Puzzle):
    def parser(self):
        self.regions = [set()]
        self.robots = [[]]
        self.shelters = [set()]
        base = 0
        for r, row in enumerate(self.input):
            if not row:
                base = r
                self.regions.append(set())
                self.robots.append([])
                self.shelters.append(set())
                continue
            for c, tile in enumerate(row):
                if tile != "#":
                    self.regions[-1].add(r - base + c * 1j)
                if tile == "@":
                    self.robots[-1].append(r - base + c * 1j)
                elif tile == "S":
                    self.shelters[-1].add(r - base + c * 1j)

    def part_one(self):
        return prod(
            sum(bfs(region, robot, shelter) for robot in robots)
            for region, robots, shelter in zip(self.regions, self.robots, self.shelters)
        )

    def part_two(self):
        return super().part_two()


if __name__ == "__main__":
    Today().solve()
