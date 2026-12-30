# informed_search.py
# Created by Fauzan Azima on 30/12/2026

from maze_view import show_mazes

# "#" is a wall, "A" is the start and "B" is the goal.
# These symbols only describe the maze. The program draws it in color.
MAZE = [
    "##############",
    "# # # ###  #B#",
    "# # #   # ## #",
    "#   # #   ## #",
    "## ## # # ## #",
    "##    # #    #",
    "#### ## ######",
    "#A   ##      #",
    "##############",
]

# Change to True to see every step
SHOW_STEPS = False


def find(symbol):
    """Return the (row, col) of a symbol in the maze."""
    for row, line in enumerate(MAZE):
        if symbol in line:
            return (row, line.index(symbol))


START = find("A")
GOAL = find("B")


def h(state):
    """Heuristic: ESTIMATED steps to the goal, ignoring walls (Manhattan distance)."""
    return abs(state[0] - GOAL[0]) + abs(state[1] - GOAL[1])


def remove_greedy(frontier, g):
    """Greedy Best-First: remove the node with the lowest h(n)."""
    node = min(frontier, key=lambda state: h(state))
    frontier.remove(node)
    return node


def remove_a_star(frontier, g):
    """A*: remove the node with the lowest g(n) + h(n)."""
    node = min(frontier, key=lambda state: g[state] + h(state))
    frontier.remove(node)
    return node


def get_neighbors(state):
    """All positions next to this one that aren't walls."""
    row, col = state
    neighbors = [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
    return [(r, c) for r, c in neighbors if MAZE[r][c] != "#"]


def search(remove_node):
    # Start with a frontier that contains the initial state
    frontier = [START]

    # Start with an empty explored set
    explored = set()
    steps = []  # only for the picture: a record of every step

    g = {START: 0}  # g(n): REAL number of steps from the start
    came_from = {START: None}

    # Repeat until the frontier is empty
    while frontier:
        # Remove a node from the frontier
        waiting = list(frontier)
        node = remove_node(frontier, g)
        steps.append({"node": node, "frontier": waiting, "g": dict(g)})

        if SHOW_STEPS:
            print(f"  remove {node}: g = {g[node]}, h = {h(node)}, g + h = {g[node] + h(node)}")

        # If the node is the goal, return the solution
        if node == GOAL:
            return build_path(came_from), steps

        # Add the node to the explored set
        explored.add(node)

        # Expand the node
        for neighbor in get_neighbors(node):
            if neighbor in explored:
                continue

            new_g = g[node] + 1

            # Add it if it's new, or update it if we found a cheaper way to reach it
            if neighbor not in frontier or new_g < g[neighbor]:
                g[neighbor] = new_g
                came_from[neighbor] = node

                if neighbor not in frontier:
                    frontier.append(neighbor)

    # The frontier is empty: no solution
    return None, steps


def build_path(came_from):
    """Walk back from the goal to the start."""
    path = []
    state = GOAL
    while state is not None:
        path.append(state)
        state = came_from[state]
    path.reverse()
    return path


def run(name, remove_node, rule):
    """Run one search, print its result and return it for the picture."""
    print(name)
    path, steps = search(remove_node)

    if path is None:
        print("  No solution")
    else:
        print("  Path cost:      ", len(path) - 1)
        print("  States explored:", len(steps) - 1)  # the goal itself is not counted

    print()
    return {"title": name, "rule": rule, "path": path, "steps": steps}


results = [
    run("GREEDY BEST-FIRST SEARCH: lowest h(n)", remove_greedy, "greedy"),
    run("A* SEARCH: lowest g(n) + h(n)", remove_a_star, "a_star"),
]

show_mazes(MAZE, results, h)
