from collections import Counter
from itertools import cycle, islice, takewhile
from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"


def part_1():
    with open(INPUT, 'r') as f:
        program = f.read().strip()
        cyc = cycle('roygbv')
        pos = 0
        sum = 0
        last_pos = 0
        for c in program:
            taken = list(takewhile(lambda x: x != c, cyc))
            pos += len(taken) + 1
            sum += pos - last_pos
            last_pos = pos

        print(sum - 1)


def part_2():
    with open(INPUT, 'r') as f:
        program = f.read().strip()
        counted = Counter(program)
        cyc = list(islice(cycle('roygbv'), 0, 10000))
        pos = 0
        total = 0
        while sum(counted.values()) > 0:
            next_6 = cyc[pos+1:pos+7]
            for i, x in enumerate(next_6[::-1]):
                if counted[x] > 0:
                    dist = 6 - i
                    pos += dist
                    total += dist
                    counted[x] -= 1
                    break

        print(total)


def main():
    part_1()
    part_2()


if __name__ == "__main__":
    main()
