<!-- README.md | Created by Fauzan Azima on 30/12/2026 -->
# Informed Search: Greedy Best-First Search and A*

A simple Python program that solves a maze with two **informed search** algorithms and shows every step side by side.

Informed search uses knowledge about the problem to decide where to look next. Here, that knowledge is an estimate of how far each square is from the goal.

![Greedy and A* solving the maze step by step](images/steps.gif)

## How to run

You need Python 3 and matplotlib.

```bash
pip install -r requirements.txt
python3 informed_search.py
```

A window opens. Click it once, then use the keyboard:

| Key | What it does |
|---|---|
| → | Next step |
| ← | Previous step |
| Home | Back to the start |
| End | Jump to the solution |

## The algorithms

The **heuristic** `h(n)` estimates the distance to the goal. This program uses the Manhattan distance: rows apart plus columns apart, ignoring walls.

| Algorithm | Removes from the frontier | Idea |
|---|---|---|
| Greedy Best-First Search | Lowest `h(n)` | Which square *looks* closest to the goal? |
| A* Search | Lowest `g(n) + h(n)` | Real steps so far plus estimated steps left |

Both follow the same approach:

1. Start with a frontier that contains the initial state, and an empty explored set.
2. If the frontier is empty, there is no solution.
3. Remove a node from the frontier. **This is where the two algorithms differ.**
4. If the node is the goal, return the solution.
5. Add the node to the explored set.
6. Expand the node: add its neighbors to the frontier if they are new, or update them if a cheaper route was found.
7. Repeat from step 2.

## How to read the picture

![Step 18 of both searches](images/step.png)

| Color | Meaning |
|---|---|
| Dark blue | Wall |
| White | Not found yet |
| Light purple | In the frontier |
| Dark purple | Being removed from the frontier now |
| Light blue | Explored |
| Yellow | Final path |

The big number is the order of exploration. The small number is `h` for Greedy and `g+h` for A*. The panel below each maze lists the frontier, the removed node, the explored set and what happens to each neighbor.

## Result

![The final path found by both searches](images/result.png)

| Algorithm | Path cost | States explored |
|---|---|---|
| Greedy Best-First Search | 23 | 27 |
| A* Search | 23 | 39 |

This maze has only one route from A to B, so both find the same path. In a maze with several routes, A* always finds the shortest one with this heuristic, while Greedy may not.

## Use your own maze

Edit `MAZE` at the top of `informed_search.py`. Use `#` for walls and spaces for open squares, with one `A` and one `B`. Keep walls all around the edge.

## Files

| File | Purpose |
|---|---|
| `informed_search.py` | The maze and both algorithms |
| `maze_view.py` | Draws the maze and handles the keyboard |

## Related project

[uninformed-search](https://github.com/FauzanAzimaaa/uninformed-search) solves the same maze with DFS and BFS.
