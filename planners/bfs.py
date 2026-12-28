from collections import deque

from map_module import neighbors
from result import path_cost


def bfs(cost_map, start, goal):

    if (start == goal):
        return 0        # we dont need to loop through if the start is the goal

    q = deque()         # Python queue with no max size
    parent = {}         # The dictionary of visited nodes storing their parent node
    visit_order = []    # The order in which cells are visited, to be imported into process_visited_order for animationß

    parent[start] = (None, None)    # Adding the start node to the list of visited nodes with parent (None, None)
    q.append(start)        # Adding the start node to the queue for checking neighbors

    while (len(q) != 0):
        curr = q.popleft()  # dequeue the next element in the queue
        visit_order.append(curr)
        n = neighbors(cost_map, curr)     # check the neighbors of the cell curr

        for neighbor in n:                      # for every (valid) neighbor of the current cell
            if neighbor == goal:                # if the neighbor is the goal we can return early
                parent[neighbor] = curr
                return path_cost(cost_map, parent, start, goal)
            if neighbor not in parent:         # only add neighbors that arent visited
                parent[neighbor] = curr
                q.append(neighbor)

    return -1         # if we break out of the loop that means goal was never reached, and we can return -1 because there is no path
