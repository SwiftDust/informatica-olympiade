# DISCLAIMER: THIS CODE IS BROKEN
from enum import Enum, auto

from utils import to_grid

class State(Enum):
    BROKEN = auto()
    SOLVED = auto()
    INCOMPLETE = auto()

with open("../data/b1.example.txt", encoding="utf-8") as file:
    input = to_grid(file.read().strip())

height, width = len(input), len(input[0])
solution_grid: list[list[bool]] = [[False for _ in range(width)] for _ in range(height)]
queue: list[tuple[int, int]] = [(x, y) for x in range(width) for y in range(height)]
positions_around: tuple = ((-1, -1), (-1, 0), (-1, 1), (0, 0), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))

def main() -> None:
    state = State.INCOMPLETE
    print(queue)

    while state == State.INCOMPLETE and queue:
        x, y = queue.pop()
        solution_grid[y][x] = True
        if check_grid(input, solution_grid) == State.BROKEN:
            solution_grid[y][x] = False

        state = check_grid(input, solution_grid)

    final_count = sum(row.count(True) for row in solution_grid)
    print(solution_grid)
    print(final_count)

def check_grid(grid: list[list[str]], solution_grid: list[list[bool]]) -> State:
    height, width = len(grid), len(grid[0])
    solved = True

    for y in range(height):
        for x in range(width):
            if grid[y][x] == ".": continue

            counter = 0
            for dx, dy in positions_around:
                nx, ny = x + dx, y + dy
                if not (0 <= nx < width and 0 <= ny < height): continue
                if solution_grid[ny][nx]: counter += 1

            target = int(grid[y][x])
            if counter > target: return State.BROKEN
            if counter != target: solved = False

    return State.SOLVED if solved else State.INCOMPLETE

main()
