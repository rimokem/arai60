from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()

        def explore_island(start_row: int, start_col: int) -> None:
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
                explore_island(row, col)
                count += 1
        return count
