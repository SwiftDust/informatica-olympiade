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
    grid[int(x) - 1][int(y) - 1] = t

    while positions_to_check and t != starting_colour:
        r, c = positions_to_check.pop()
        for position in perpendicular:
            coord_x = r + position[0]
            coord_y = c + position[1]
            if 0 <= coord_x < int(rows) and 0 <= coord_y < int(columns):
                    check_colour = grid[coord_x][coord_y]
                    if check_colour == starting_colour:
                        grid[coord_x][coord_y] = t
                        positions_to_check.append((coord_x, coord_y))

    for row in grid:
        print("".join(row))

main()
