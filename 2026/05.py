"""--- Day 5: Rhythmic Factory ---"""

from aoc.puzzle import Puzzle


class Today(Puzzle):
    def parser(self):
        self.buttons = []
        for button in self.input[0].split():
            if button[1] == "*":
                self.buttons.append(lambda a, b=int(button[2]),: a * b)
            elif button[1] == "/":
                self.buttons.append(lambda a, b=int(button[2]),: a // b)
            elif button[2] == "-":
                repl = str.maketrans({button[1]: button[4]})
                self.buttons.append(lambda a, r=repl: int(str(a).translate(r)))
            elif button == "[oct]":
                self.buttons.append(lambda a: int(oct(a)[2:]))
            elif button == "[bksp]":
                self.buttons.append(lambda a: a // 10)
            else:
                self.buttons.append(lambda a, b=int(button[1]): a * 10 + b)

    def part_one(self):
        numbers = set([0])
        for _ in range(3):
            next_numbers = numbers.copy()
            for n in numbers:
                for button in self.buttons:
                    next_numbers.add(button(n))
            numbers = next_numbers
        return sum(numbers)

    def part_two(self):
        numbers = set([0])
        while True:
            next_numbers = numbers.copy()
            for n in numbers:
                for button in self.buttons:
                    n2 = button(n)
                    if len(str(n2)) <= 4:
                        next_numbers.add(button(n))
            if next_numbers == numbers:
                break
            numbers = next_numbers
        return sum(numbers)


if __name__ == "__main__":
    Today().solve()
