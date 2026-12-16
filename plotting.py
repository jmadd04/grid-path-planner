import matplotlib.pyplot as plt
import numpy as np
from matplotlib import colors

import grid as gr


def plot_grid(grid, start, goal):
    display = np.array(grid)

    display[start[0]][start[1]] = 2     # set start color value to 2 "red"
    display[goal[0]][goal[1]] = 3       # set goal color value to 3 "green"

    color_map = colors.ListedColormap(['white', 'black', 'red', 'green'])
    plt.imshow(display, cmap=color_map, vmin=0, vmax=3)
    plt.show()
