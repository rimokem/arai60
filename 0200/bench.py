import timeit
from typing import List

DENSITY = 0.5
SIZES = [500, 1000, 1500, 2000]


def make_grid(size: int, density: float) -> List[List[str]]:
    import random

    return [
        ["1" if random.random() < density else "0" for _ in range(size)]
        for _ in range(size)
    ]


def with_set(grid: List[List[str]]) -> int:
    rows, cols = len(grid), len(grid[0])
    visited = set()

    def explore(start_row: int, start_col: int) -> None:
        stack = [(start_row, start_col)]
        while stack:
            r, c = stack.pop()
            if not (0 <= r < rows and 0 <= c < cols):
                continue
            if grid[r][c] != "1" or (r, c) in visited:
                continue
            visited.add((r, c))
            stack.extend([(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)])

    count = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != "1" or (row, col) in visited:
                continue
            explore(row, col)
            count += 1
    return count


def with_bool_grid(grid: List[List[str]]) -> int:
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]

    def explore(start_row: int, start_col: int) -> None:
        stack = [(start_row, start_col)]
        while stack:
            r, c = stack.pop()
            if not (0 <= r < rows and 0 <= c < cols):
                continue
            if grid[r][c] != "1" or visited[r][c]:
                continue
            visited[r][c] = True
            stack.extend([(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)])

    count = 0
    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != "1" or visited[row][col]:
                continue
            explore(row, col)
            count += 1
    return count


import random

random.seed(42)

for size in SIZES:
    grid = make_grid(size, DENSITY)
    N = max(1, 5 - size // 500)
    t_set = timeit.timeit(lambda g=grid: with_set([row[:] for row in g]), number=N)
    t_bool = timeit.timeit(
        lambda g=grid: with_bool_grid([row[:] for row in g]), number=N
    )
    print(f"Grid: {size}x{size}")
    print(f"  set:    {t_set / N:.4f}s per run")
    print(f"  bool:   {t_bool / N:.4f}s per run")
    print(f"  ratio:  set/bool = {t_set / t_bool:.2f}x")
