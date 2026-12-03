(rows, columns) = input().split(" ")
grid: list[list[str]] = []
for i in range(int(rows)):
    grid_input = input()
    grid.append(list(grid_input))

(x, y, t) = input().split(" ")

perpendicular: list[tuple[int, int]] = [(0, 0), (0, -1), (0, 1), (1, 0), (-1, 0)]

def main():
    starting_position: tuple[int, int] = (int(x) - 1, int(y) - 1)
    positions_to_check: list[tuple[int, int]] = [starting_position]
    starting_colour: str = grid[int(x) - 1][int(y) - 1]
    visited: list[tuple] = []
    i = 0

    while i < len(positions_to_check):
        for position in perpendicular:
            r = positions_to_check[i][0] + position[0]
            c = positions_to_check[i][1] + position[1]
            check_colour = grid[r][c]
            is_coloured: list[bool] = []
            if check_colour == starting_colour:
                grid[r][c] = t
                is_coloured.append(True)
                new_position_to_check = (r, c)
                if new_position_to_check not in positions_to_check and new_position_to_check not in visited:
                    positions_to_check.append(new_position_to_check)
                    visited.append((r, c))
            else:
                is_coloured.append(False)

            positions_to_check.pop()

            if is_coloured == [False] * 4: break
        i += 1

    for row in grid:
        print("".join(row))

main()
