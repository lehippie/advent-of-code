"""--- Day 4: Perilous Pier ---"""

from collections import Counter
from aoc.puzzle import Puzzle


def instructions(barcode):
    """For instructions length varying between the amount of colors present in the
    barcode and the length of the barcode, iteration is made over the barcode while
    filling an initially empty instructions array.
    If for any character, the already obtained instructions fails, the process is
    stopped and started over with an instructions array of length plus one.
    """
    barcode_colors = Counter(barcode)
    del barcode_colors["?"]
    color_count = len(barcode_colors)

    if color_count == 0 or color_count == 1:
        return 1

    for n in range(color_count, len(barcode)):
        instructions = [None] * n
        possible = True
        for i, color in enumerate(barcode):
            if color == "?":
                continue
            i = i % n
            if instructions[i] == None:
                instructions[i] = color
            elif instructions[i] != color:
                possible = False
                break
        if possible:
            return n

    return len(barcode)


class Today(Puzzle):
    def part_one(self):
        return sum(instructions(barcode) for barcode in self.input)

    def part_two(self):
        barcode = "".join(self.input)
        return instructions(barcode)


if __name__ == "__main__":
    Today().solve()
