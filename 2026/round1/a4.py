from_pos: str = input()
to_pos: str = input()

ROWS = "87654321"
COLUMNS = "abcdefgh"
checkboard = [[0 for _ in range(8)] for _ in range(8)]
legal_moves = [(-1, -2), (-1, 2), (1, -2), (1, 2), (2, 1), (2, -1), (-2, 1), (-2, -1)]

for i in range(8):
    for j in range(8):
        checkboard[j][i] = COLUMNS[i] + ROWS[j]

def main():
    previous_moves: list[str] = [from_pos]
    moves: int = 0
    new_pos: str = ""
    visited: set[str] = {from_pos}
    field_found = False

    while not field_found and from_pos != to_pos:
        next_moves: list[str] = []
        for i in range(len(previous_moves)):
            for j in range(len(legal_moves)):
                new_pos = position_by_distance(previous_moves[i], legal_moves[j])  
                if new_pos == "invalid": continue
                if new_pos in visited: continue
                if new_pos == to_pos: field_found = True; break
    
                visited.add(new_pos)
                next_moves.append(new_pos)
            if field_found: break

        moves += 1
        previous_moves = next_moves

    print(moves)

# Returns the new position based on a non-absolute move distance (x, y)
def position_by_distance(current_pos: str, distance: tuple[int, int]) -> str:
    idx_y = abs(int(current_pos[1])-8)
    idx_x = checkboard[idx_y].index(current_pos)

    if idx_x + distance[0] not in range(8) or idx_y + distance[1] not in range(8):  return "invalid"

    return checkboard[idx_y + distance[1]][idx_x + distance[0]]

main()