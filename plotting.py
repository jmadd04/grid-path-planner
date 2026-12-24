import numpy as np
from matplotlib import cm, colors


def draw_map(ax, weights, start, goal):
    """draw_map takes as input a weighted map, the start location cell, and the goal location cell
    and then returns the image of the terrain as well as the start/goal markers image"""

    display = np.array(weights, dtype=float)

    terrain_cmap = cm.Oranges.copy()
    terrain_cmap.set_bad(color='black')
    terrain_img = ax.imshow(display, cmap=terrain_cmap, vmin=0, vmax=np.nanmax(display))
    # plt.colorbar(terrain_img) considering having a universal colorbar that I add in main.


    display_copy = np.full(np.shape(display), np.nan)
    display_copy[start[0]][start[1]] = 0     # set start color value to 0 "green"
    display_copy[goal[0]][goal[1]] = 1       # set goal color value to 1 "red"

    marker_array = np.ma.masked_invalid(display_copy)
    marker_cmap = colors.ListedColormap(['green', 'red'])
    marker_img = ax.imshow(marker_array, cmap=marker_cmap, vmin=0, vmax=1)

    return terrain_img, marker_img
