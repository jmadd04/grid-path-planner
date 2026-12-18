DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]   # (change in row, change in column)
WALL = 1

def neighbors(grid, cell):
    '''This function takes as input the grid and a current cell location
    in (row, col) format and returns valid cells as a list that are walkable'''

    # check the four directions around a cell and test their values
    # if they have the value 0 then we need to store that (row, col) pair
    valid_cells = []

    for (d_row, d_col) in DIRECTIONS:
        new_row = cell[0] + d_row
        new_col = cell[1] + d_col
        if in_bounds(grid, (new_row, new_col)) and grid[new_row][new_col] != WALL:
            valid_cells.append((new_row, new_col))
    return valid_cells

def in_bounds(grid, cell):
    return (0 <= cell[0] < len(grid) and 0 <= cell[1] < len(grid[cell[0]]))

def is_walkable(grid, cell):
    pass

def validation():
    pass
