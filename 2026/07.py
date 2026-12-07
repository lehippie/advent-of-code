"""--- Day 7: Lava Flows ---"""

import re
from aoc.puzzle import Puzzle

NUMBER = re.compile(r"-?\d+")


def where_is(instructions, location):
    instr = instructions[location]
    if "at" in instr:
        r, i = map(int, NUMBER.findall(instr))
        return r + i * 1j
    elif "from" in instr:
        r, i = map(int, NUMBER.findall(instr))
        return r + i * 1j + where_is(instructions, instr.split()[-1])
    else:
        _, a, _, b = instr.split()
        return (where_is(instructions, a) + where_is(instructions, b)) / 2


class Today(Puzzle):
    def parser(self):
        self.instructions = {}
        for line in self.input:
            location, where = line.split(maxsplit=1)
            self.instructions[location] = where.split(maxsplit=1)[1]

    def part_one(self):
        location = where_is(self.instructions, "SHOVEL")
        return f"{int(location.real)},{int(location.imag)}"

    def part_two(self):
        # location = where_is(self.instructions, "X")
        # return f"{int(location.real)},{int(location.imag)}"
        return super().part_two()


if __name__ == "__main__":
    Today().solve()
