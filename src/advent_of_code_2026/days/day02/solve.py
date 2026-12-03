from enum import Enum, auto
from typing import Any, Counter

from advent_of_code_2026.days.abc import Day


class Waypoint(Enum):
    RED = auto()
    ORANGE = auto()
    YELLOW = auto()
    GREEN = auto()
    BLUE = auto()
    VIOLET = auto()

    @property
    def symbol(self):
        match self:
            case Waypoint.RED:
                return "r"
            case Waypoint.ORANGE:
                return "o"
            case Waypoint.YELLOW:
                return "y"
            case Waypoint.GREEN:
                return "g"
            case Waypoint.BLUE:
                return "b"
            case Waypoint.VIOLET:
                return "v"

    @classmethod
    def from_symbol(cls, symbol: str) -> Waypoint:
        match symbol:
            case "r":
                return cls.RED
            case "o":
                return cls.ORANGE
            case "y":
                return cls.YELLOW
            case "g":
                return cls.GREEN
            case "b":
                return cls.BLUE
            case "v":
                return cls.VIOLET

            case _:
                raise Exception(f"Unsupported symbol: {symbol}")


def max_distance_ordering(cur_pos: Waypoint) -> list[Waypoint]:

    return [
        Waypoint((cur_pos.value - i) % len(Waypoint) + 1)
        for i in range(1, len(Waypoint))
    ]


def distance(cur_pos: Waypoint, new_pos: Waypoint) -> int:
    if cur_pos.value == new_pos.value:
        return len(Waypoint)

    if cur_pos.value < new_pos.value:
        return new_pos.value - cur_pos.value

    if cur_pos.value > new_pos.value:
        return len(Waypoint) - cur_pos.value + new_pos.value


def get_total_distance(program: str) -> int:
    cur_waypoint = Waypoint.RED
    total_distance = 0
    for symbol in program:
        next_waypoint = Waypoint.from_symbol(symbol)
        distance_from_current = distance(cur_waypoint, next_waypoint)
        total_distance += distance_from_current
        cur_waypoint = next_waypoint

    return total_distance


class Day02(Day[str]):
    def parse_data(self, raw_data: str) -> str:
        return raw_data

    def part_1(self) -> Any:
        return get_total_distance(self.puzzle_input)

    def part_2(self) -> Any:
        cur_waypoint = Waypoint.RED

        optimal_script: list[Waypoint] = []
        waypoints_left = dict(
            Counter(Waypoint.from_symbol(symbol) for symbol in self.puzzle_input)
        )

        while waypoints_left:
            max_distance_order = max_distance_ordering(cur_waypoint)
            i = 0
            while i < len(max_distance_order):
                max_distance_waypoint = max_distance_order[i]
                if max_distance_waypoint in waypoints_left:
                    optimal_script += [max_distance_waypoint] * waypoints_left[
                        max_distance_waypoint
                    ]
                    del waypoints_left[max_distance_waypoint]
                else:
                    if i + 1 < len(max_distance_order):
                        cur_waypoint = max_distance_order[i + 1]
                    else:
                        break

                i += 1
        new_program = "".join([waypoint.symbol for waypoint in optimal_script])
        return get_total_distance(new_program)


if __name__ == "__main__":
    Day02(Day02.input_path()).solve_both_parts()
