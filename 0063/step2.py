from typing import List
from functools import cache


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        num_rows = len(obstacleGrid)
        num_cols = len(obstacleGrid[0])

        @cache
        def helper(row: int, col: int) -> int:
            if row < 0 or col < 0:
                return 0
            if row == 0 and col == 0:
                return 1
            if obstacleGrid[row][col] == 1:
                return 0

            return helper(row - 1, col) + helper(row, col - 1)

        return helper(num_rows - 1, num_cols - 1)
