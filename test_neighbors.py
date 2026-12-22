import grid
import neighbors

gr, start, goal = grid.custom_grid()

assert set(neighbors.neighbors(gr, (0, 0))) == {(0, 1)}
assert set(neighbors.neighbors(gr, (0, 3))) == {(1, 3), (0, 4)}
assert set(neighbors.neighbors(gr, (6, 6))) == {(6, 5), (6, 7), (5, 6), (7, 6)}
