import math

from collections import Counter


def part_1():
    with open('input.txt', 'r') as f:
        nums = [int(line) for line in f.readlines()]
        c = Counter(nums)
        most_common = c.most_common(3)
        multiplied = math.prod(n for (n, _) in most_common)
        print(multiplied)

def part_2():
    with open('input.txt', 'r') as f:
        nums = [int(line) for line in f.readlines()]
        c = Counter(nums)
        most_common = c.most_common()[-3:]
        print(most_common)
        multiplied = math.prod(n for (n, _) in most_common)
        print(multiplied)


def main():
    part_1()
    part_2()


if __name__ == "__main__":
    main()
