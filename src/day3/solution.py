
def get_input(path: str) -> list[str]:
    with open(path, 'r') as f:
        return f.read().splitlines()


def check_no_squares():
    grid = get_input('input.txt')

    rows, cols = len(grid), len(grid[0])
    square_count = 0

    # dont check last row and col
    for r in range(0, rows - 1):
        for c in range(0, cols - 1):
            if grid[r][c] == '#':

                #check all possible squares
                i = 1

                while i < min(cols - c, rows - r):
                    if (grid[r][c + i] == "#" and grid[r + i][c] == "#" and
                            grid[r + i][c + i] == "#" ):
                        square_count += 1
                    i += 1

    print(square_count)

if __name__ == '__main__':
    check_no_squares()
