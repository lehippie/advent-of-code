"""--- Day 8: Word Pass ---"""

from aoc.puzzle import Puzzle


class Today(Puzzle):
    def parser(self):
        self.seed, self.start, self.length = (line.split()[-1] for line in self.input)
        self.start = int(self.start)
        self.length = int(self.length)

    def part_one(self):
        seed = self.seed
        i = 0
        while len(seed) < self.start + self.length:
            seed += seed[i : 2 * i + 1][::-1]
            i += 1
        return seed[self.start - 1 : self.start - 1 + self.length]

    def part_two(self):
        start = self.start + 100000000000000
        return super().part_two()


if __name__ == "__main__":
    test = Today(test_input="""Seed: abcde
Password start: 60
Password length: 8
""")
    r1 = test.part_one()
    assert r1 == "dceacbed", r1
    r2 = test.part_two()
    assert r2 == "edebcaac", r2

    Today().solve()
