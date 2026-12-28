def path_cost(cost_map, parent_dict, start, goal):
    curr = goal
    path = cost_map[goal[0]][goal[1]]   # weight of entering goal
    while (parent_dict[curr] != start):
        curr = parent_dict[curr]
        path += cost_map[curr[0]][curr[1]]
    return path
