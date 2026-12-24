import grid_module
import maps
import matplotlib.pyplot as plt
import plotting
from planners.bfs import bfs

if __name__ == '__main__':
    grid, start, goal = maps.custom_grid()

    path_len = bfs(grid, start, goal)
    print(path_len)
    fig, (ax1, ax2) = plt.subplots(1, 2)

    terrain1, markers1 = plotting.draw_map(ax1, grid, start, goal)
    terrain2, markers2 = plotting.draw_map(ax2, grid, start, goal)
    fig.colorbar(terrain1, ax=[ax1, ax2])
    plt.show()
