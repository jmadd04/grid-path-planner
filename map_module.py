DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]   # (change in row, change in column)
WALL = None


def in_bounds(cost_map, cell):
    """in_bounds takes as input the 2D grid array and a cell location (row, col) and returns True if
    that row and col combination are within the bounds of the 2D grid array and False otherwise"""

    return (0 <= cell[0] < len(cost_map) and 0 <= cell[1] < len(cost_map[cell[0]]))

def is_walkable(cost_map, cell):
    """is_walkable takes as input the 2D grid array and a cell location (row, col) and returns True if
    the row and col combination are within the bounds and the cell location has value that isnt a wall and False otherwise"""

    return in_bounds(cost_map, cell) and cost_map[cell[0]][cell[1]] is not WALL

def validate_endpoints(cost_map, start, goal):
    """validate_endpoints takes as input the 2D grid array and the start and goal cell locations (row, col)
    and raises a value error if the start or goal is outside the boundaries of the grid or if the start or goal
    is not walkable (is a wall)"""

    if not in_bounds(cost_map, start):
        raise ValueError(f"start {start} is not within the bounds of the {len(cost_map)} rows x{len(cost_map[0])} cols grid.")
    if not is_walkable(cost_map, start):
        raise ValueError(f"start {start} is not walkable, i.e. located on a wall.")

    if not in_bounds(cost_map, goal):
        raise ValueError(f"goal {goal} is not within the bounds of the {len(cost_map)} rows x{len(cost_map[0])} cols grid.")
    if not is_walkable(cost_map, goal):
        raise ValueError(f"goal {goal} is not walkable, i.e. located on a wall.")


def neighbors(cost_map, cell):
    '''This function takes as input the grid and a current cell location
    in (row, col) format and returns valid cells as a list that are walkable'''

    # check the four directions around a cell and test their values
    # if they are not the value of WALL then we need to store that (row, col) pair
    valid_cells = []

    for (d_row, d_col) in DIRECTIONS:
        new_row = cell[0] + d_row
        new_col = cell[1] + d_col
        if is_walkable(cost_map, (new_row, new_col)):
            valid_cells.append((new_row, new_col))
    return valid_cells
