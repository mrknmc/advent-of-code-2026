import argparse
import importlib


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an Advent of Code day.")
    parser.add_argument("day", type=int, help="day number, e.g. 1")
    args = parser.parse_args()

    try:
        module = importlib.import_module(f"advent_of_code_2026.day_{args.day}.main")
    except ModuleNotFoundError as e:
        if not (e.name or "").startswith(f"advent_of_code_2026.day_{args.day}"):
            raise
        parser.error(f"day {args.day} not found (expected day_{args.day}/main.py)")
    module.main()
