"""--- Day 11: Sprawling Warehouse ---"""

from aoc.puzzle import Puzzle


class Today(Puzzle):
    def parser(self):
        self.instructions = []
        for line in self.input:
            instruction = line.split(" = ")[1]
            if "if" in instruction:
                instruction += " else acc"
            self.instructions.append(instruction)

    def part_one(self):
        acc = 2026
        for instruction in self.instructions:
            acc = eval(instruction)
        return acc

    def part_two(self):
        return super().part_two()


if __name__ == "__main__":
    # test = Today(test_input="""parse_lines_here""")
    # r1 = test.part_one()
    # assert r1 == expected_result, r1
    # r2 = test.part_two()
    # assert r2 == expected_result, r2

    Today().solve()
