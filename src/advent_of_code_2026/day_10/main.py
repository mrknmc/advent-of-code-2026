from pathlib import Path

INPUT = Path(__file__).parent / "input.txt"


def part_1():
    with open(INPUT, 'r') as f:
        lines = f.read().splitlines()


def part_2():
    with open(INPUT, 'r') as f:
        lines = f.read().splitlines()


def main():
    part_1()
    part_2()


if __name__ == "__main__":
    main()
