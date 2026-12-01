from typing import Any, Counter

from advent_of_code_2026.days.abc import Day


class Day01(Day[str]):
    def parse_data(self, raw_data: str) -> str:
        return raw_data

    def part_1(self) -> Any:
        most_common = Counter(self.puzzle_input.splitlines()).most_common(3)
        prod = 1
        for id, _ in most_common:
            prod *= int(id)
        return prod


    def part_2(self) -> Any:
        most_common = Counter(self.puzzle_input.splitlines()).most_common()
        least_common = most_common[len(most_common)-3:]
        prod = 1
        for id, _ in least_common:
            prod *= int(id)
        return prod


if __name__ == "__main__":
    Day01(Day01.input_path()).solve_both_parts()
