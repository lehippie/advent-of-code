"""--- Day 8: Word Pass ---"""

from math import ceil, sqrt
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
        """After the seed, each letter has been added during a unique step:
            - step 1 : letter 1
            - step 2 : letter 2, 3
            - step 3 : letter 4, 5, 6
            - step 4 : letter 7, 8, 9, 10
            - ...

        The total amount of added letters `L` after each step follows the triangular
        numbers relationship: L = step * (step + 1) / 2
        Solving it gives the step that produced a partcular triangular number, thus a
        particular added letters length:
                step = [sqrt(8*L + 1) - 1] / 2

        To extend this to any letter of index i, we note that letter i has been added at
        the same step as the triangular number that follows. We take the ceiling of s to
        get this.

        Additionally, these calculation are being made for letters added after the seed.
        With a seed of length `n` and zero-indexing, we have the final relationship:
                step = ceil([sqrt(8*(i-n+1) + 1) - 1] / 2)

        As the characters are added in reverse, the distance to L is equal to the
        distance from the start of the letters about to be copied, which has an index
        equal to "step - 1".
        """

        def letter(i, seed):
            n = len(seed)
            if i < n:
                return seed[i]
            else:
                step = ceil((sqrt(8 * (i - n + 1) + 1) - 1) / 2)
                L = int(step * (step + 1) / 2)
                return letter((step - 1) + (L - i) + (n - 1), seed)

        start = self.start + 100000000000000
        password = []
        for i in range(start - 1, start - 1 + self.length):
            password.append(letter(i, self.seed))
        return "".join(password)


if __name__ == "__main__":
    Today().solve()
