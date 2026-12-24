def custom_grid():
    r0 = [1, 1, None, 1, 1, None, None, None, None, None]
    r1 = [None, 1, 1, 1, None, None, None, None, None, None]
    r2 = [None, 1, None, None, 1, None, None, None, None, None]
    r3 = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    r4 = [None, None, None, None, None, None, 5, None, None, 1]
    r5 = [None, None, None, None, None, None, 5, None, None, 1]
    r6 = [None, None, None, 1, 1, 1, 1, 1, 1, 1]
    r7 = [None, None, None, 1, None, None, 1, None, None, None]
    r8 = [None, None, None, 1, None, None, 1, None, None, None]
    r9 = [None, None, None, 1, 1, 1, 1, None, None, None]

    start = (0, 0)      # y (row), x (col)
    goal = (9, 6)       # y (row), x (col)
    grid = [r0, r1, r2, r3, r4, r5, r6, r7, r8, r9]
    return grid, start, goal
