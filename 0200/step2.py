from typing import List


class Solution:
    WATER = "0"
    LAND = "1"

    def numIslands(self, grid: List[List[str]]) -> int:
        num_rows, num_cols = len(grid), len(grid[0])
        visited = [[False] * num_cols for _ in range(num_rows)]

        def explore_island(start_row: int, start_col: int) -> None:
            stack = [(start_row, start_col)]
            while stack:
                r, c = stack.pop()
                if not (0 <= r < num_rows and 0 <= c < num_cols):
                    continue
                if grid[r][c] == self.WATER or visited[r][c]:
                    continue
                visited[r][c] = True
                stack.extend([(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)])

        num_islands = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == self.WATER or visited[row][col]:
                    continue
                explore_island(row, col)
                num_islands += 1
        return num_islands
