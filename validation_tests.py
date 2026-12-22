import grid_module
import maps

if __name__ == '__main__':
    grid, start, goal = maps.custom_grid()
    grid_module.validate_endpoints(grid, start, goal)
    print("test 1 passed")

    start = (1, 1)
    goal = (9, 3)
    grid_module.validate_endpoints(grid, start, goal)
    print("test 2 passed")

    # this test should not pass
    start = (0, 2)
    goal = (9, 0)
    grid_module.validate_endpoints(grid, start, goal)
    print("test 3 failed")
